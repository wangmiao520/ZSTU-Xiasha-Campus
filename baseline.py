"""Store and restore only the geometry edited in place. Everything else stays in the .blend.
The NPZ is numeric data with a UTF-8 manifest. Never unpickle downloaded data.
"""

import json
from pathlib import Path

import bpy
import campus_core as core
import numpy as np
from campus_core import D, S, here

VERSION = "校园建筑 1.0"
DORM_MESH = "学生公寓 | 6层 cityblue"
DORM_NEW = "生活一区 · 白墙开窗与赭色坡檐"
LIGHTS = ("廊下 · 顶面漫射", "连廊 · 入口光.001")


def arr(seq, prop, width=1, dtype="i"):
    data = np.empty(len(seq) * width, dtype)
    if len(seq):
        seq.foreach_get(prop, data)
    return data


def surface(mesh):
    arrays = {"co": arr(mesh.vertices, "co", 3, "f")}
    if len(mesh.polygons):
        arrays.update(
            index=arr(mesh.loops, "vertex_index"),
            start=arr(mesh.polygons, "loop_start"),
            mi=arr(mesh.polygons, "material_index"),
            smooth=arr(mesh.polygons, "use_smooth", dtype=bool),
        )
    for key in ("angles", "scales"):
        if key in mesh.attributes:
            arrays[key] = arr(mesh.attributes[key].data, "vector", 3, "f")
    if mesh.shape_keys:
        for n, block in enumerate(mesh.shape_keys.key_blocks):
            arrays["key%d" % n] = arr(block.data, "co", 3, "f")
    return arrays


def dormitories():
    return [
        o
        for o in S.objects
        if o.name.startswith("学生公寓 | 6层") and 382 < o.location.x < 565 and 547 < o.location.y < 692
    ]


class Snapshot:
    """Record an initial v1 build. A rebuild does not need to record again."""

    def __init__(self):
        self.before = set(D.materials.keys())
        self.objs = {}
        self.store = {}
        self.lights = {k: D.objects[k].location.z for k in LIGHTS}
        core.recorder = self.capture

    def capture(self, obj):
        if obj.name in self.objs or obj.get("版本") == VERSION:
            return
        mesh = obj.data
        prefix = "g%04d_" % len(self.objs)
        if obj.parent or mesh.users > 1:
            print(
                "SHARED",
                obj.name,
                mesh.name,
                mesh.users,
                mesh.use_fake_user,
                obj.parent.name if obj.parent else "-",
            )
        unknown = [
            a.name
            for a in mesh.attributes
            if not a.name.startswith(".")
            and a.name
            not in (
                "position",
                "material_index",
                "angles",
                "scales",
                "sharp_face",
                "sharp_edge",
                "id",
                "uv_map",
            )
        ]
        if unknown or len(mesh.uv_layers) or len(mesh.edges) and not len(mesh.polygons):
            print("EXTRA_ATTR", obj.name, unknown, len(mesh.uv_layers))
        for key, value in surface(mesh).items():
            self.store[prefix + key] = value
        # Store split shading per polygon loop. Edge indices are rebuilt by Blender and
        # need not keep their original order when the file is opened on another machine.
        if mesh.polygons:
            sharp = arr(mesh.edges, "use_edge_sharp", dtype=bool)
            if sharp.any():
                self.store[prefix + "hard"] = np.packbits(sharp[arr(mesh.loops, "edge_index")])
        self.objs[obj.name] = dict(
            key=prefix,
            mesh=mesh.name,
            mats=list(mesh.materials.keys()),
            hidden=obj.hide_render,
            pos=list(obj.location),
            groups=[g.name for g in obj.users_collection],
        )

    def save(self, path):
        core.recorder = None
        for name in self.before:
            if not D.materials[name].users:
                D.materials[name].use_fake_user = True
        manifest = dict(
            objects=self.objs,
            lights=self.lights,
            version=VERSION,
            added_materials=sorted(set(D.materials.keys()) - self.before),
        )
        self.store["manifest"] = np.frombuffer(
            json.dumps(manifest, ensure_ascii=False).encode("utf8"), dtype="u1"
        )
        with open(path, "xb") as stream:
            np.savez_compressed(stream, **self.store)
        print(
            "BASELINE",
            len(self.objs),
            len(manifest["added_materials"]),
            Path(path).stat().st_size,
            flush=True,
        )


def reset_mesh(obj, rec, raw):
    mesh = obj.data
    key = rec["key"]
    if mesh.shape_keys and len(mesh.polygons) == 0:
        mesh.vertices.foreach_set("co", raw[key + "co"])
        for n, block in enumerate(mesh.shape_keys.key_blocks):
            block.data.foreach_set("co", raw[key + "key%d" % n])
        mesh.update()
        return
    saved = None
    if mesh.shape_keys:
        keys = mesh.shape_keys
        saved = (
            keys.name,
            keys.animation_data.action,
            [(k.name, k.slider_min, k.slider_max, k.value, k.interpolation) for k in keys.key_blocks],
        )
        obj.shape_key_clear()
    mesh.clear_geometry()
    mesh.materials.clear()
    for name in rec["mats"]:
        mesh.materials.append(D.materials[name])
    coords = raw[key + "co"]
    mesh.vertices.add(len(coords) // 3)
    mesh.vertices.foreach_set("co", coords)
    if key + "start" in raw:
        indices = raw[key + "index"]
        starts = raw[key + "start"]
        mesh.loops.add(len(indices))
        mesh.loops.foreach_set("vertex_index", indices)
        mesh.polygons.add(len(starts))
        mesh.polygons.foreach_set("loop_start", starts)
        mesh.polygons.foreach_set("material_index", raw[key + "mi"])
    for attr in ("scales", "angles"):
        if key + attr in raw:
            a = mesh.attributes.get(attr) or mesh.attributes.new(attr, "FLOAT_VECTOR", "POINT")
            a.data.foreach_set("vector", raw[key + attr])
    mesh.update(calc_edges=True)
    if key + "smooth" in raw:
        mesh.polygons.foreach_set("use_smooth", raw[key + "smooth"])
        mesh.update()
    if key + "hard" in raw:
        # Associate each bit with its current edge through the stable polygon loop order.
        refs = arr(mesh.loops, "edge_index")
        flags = np.unpackbits(raw[key + "hard"], count=len(refs)).astype(bool)
        values = np.zeros(len(mesh.edges), dtype=bool)
        values[refs] = flags
        if not np.array_equal(values[refs], flags):
            raise ValueError("Conflicting edge flags in " + mesh.name)
        mesh.edges.foreach_set("use_edge_sharp", values)
        mesh.update()
    if saved:
        name, action, blocks = saved
        for n, (label, low, high, value, interpolation) in enumerate(blocks):
            keyblock = obj.shape_key_add(name=label, from_mix=False)
            keyblock.slider_min, keyblock.slider_max = low, high
            keyblock.interpolation, keyblock.value = interpolation, value
            keyblock.data.foreach_set("co", raw[key + "key%d" % n])
        mesh.shape_keys.name = name
        mesh.shape_keys.animation_data_create().action = action
        mesh.update()


def restore(path=here / "baseline.npz"):
    """Rewind the architectural edit layer on a fresh copy of the official release, in memory."""
    with np.load(path, allow_pickle=False) as raw:
        manifest = json.loads(raw["manifest"].tobytes().decode("utf8"))
        assert manifest["version"] == VERSION and S.get("校园版本") == VERSION
        assert len(dormitories()) == 6
        for obj in list(S.objects):
            if obj.get("版本") != VERSION:
                continue
            data = obj.data
            if obj.type not in {"MESH", "LIGHT"}:
                raise ValueError(obj.name)
            collection = D.meshes if obj.type == "MESH" else D.lights
            bpy.data.objects.remove(obj, do_unlink=True)
            if data.users == 0:
                collection.remove(data)
        for tree in list(D.node_groups):
            if tree.get("版本") == VERSION and not tree.users:
                D.node_groups.remove(tree)
        for name, rec in manifest["objects"].items():
            obj = D.objects.get(name)
            if obj is None:
                if not name.startswith("2号楼 | 架空连廊 "):
                    raise ValueError("Edited source is missing " + name)
                obj = D.objects.new(name, D.meshes.new(rec["mesh"]))
                for title in rec["groups"]:
                    D.collections[title].objects.link(obj)
                obj.location = rec["pos"]
            assert obj.data.name == rec["mesh"], name
            reset_mesh(obj, rec, raw)
            obj.hide_render = rec["hidden"]
            if name.startswith("东区 | 篮球场"):
                for k in rec["groups"]:
                    if obj.name not in D.collections[k].objects:
                        D.collections[k].objects.link(obj)
                for col in list(obj.users_collection):
                    if col.name not in rec["groups"]:
                        col.objects.unlink(obj)
        for obj in dormitories():
            obj.data = D.meshes[DORM_MESH]
        if DORM_NEW in D.meshes and not D.meshes[DORM_NEW].users:
            D.meshes.remove(D.meshes[DORM_NEW])
        for name, z in manifest["lights"].items():
            D.objects[name].location.z = z
        for name in manifest["added_materials"]:
            material = D.materials.get(name)
            if material is not None:
                if material.users > int(material.use_fake_user):
                    raise ValueError("New materials have extra users. Start from a clean copy: " + name)
                D.materials.remove(material)
    bpy.context.view_layer.update()
