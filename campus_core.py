"""Metric geometry and material tools for the editable Xiasha campus. Blender 4.4."""

import json
import random
from array import array
from collections import defaultdict
from contextlib import contextmanager
from math import atan2, ceil, cos, dist, hypot, pi, sin, tau
from pathlib import Path

import bmesh
import bpy
import mathutils
import numpy as np
from mathutils import Vector

D = bpy.data
S = bpy.context.scene
here = Path(__file__).resolve().parent
rng = random.Random(20261222)
R = rng.random
U = rng.uniform
C = rng.choice


def steps(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def arc(x, y, r, a=0, b=tau, n=72, ry=None):
    return [(x + r * cos(t), y + (r if ry is None else ry) * sin(t)) for t in steps(a, b, n)]


def remember(ob):
    if recorder is not None:
        recorder(ob)


recorder = None


def get(prefix):
    q = [o for o in D.objects if o.name.startswith(prefix)]
    if len(q) != 1:
        raise ValueError((prefix, [t.name for t in q]))
    remember(q[0])
    return q[0]


def mat(k):
    return D.materials["窗格 · " + k if "窗格 · " + k in D.materials else k]


def basecol(c):
    if not isinstance(c, str):
        return (*c[:3], 1.0)

    def lin(t):
        return t / 12.92 if t < 0.04045 else ((t + 0.055) / 1.055) ** 2.4

    return tuple(lin(int(c[i : i + 2], 16) / 255) for i in (0, 2, 4)) + (1.0,)


def mixbase(m, col, factor=0.6, blend="MIX", rough=None, metal=None):
    nt = m.node_tree
    p = nt.nodes.get("Principled BSDF")
    if not p:
        raise ValueError(m.name)
    cr = p.inputs["Base Color"]
    target = basecol(col)
    m.diffuse_color = target
    if cr.is_linked:
        n = nt.nodes.new("ShaderNodeMixRGB")
        n.blend_type = blend
        n.location = (p.location.x - 224, p.location.y + 275)
        n.name = "表面色调"
        n.inputs[0].default_value = factor
        n.inputs[2].default_value = target
        nt.links.new(cr.links[0].from_socket, n.inputs[1])
        nt.links.new(n.outputs[0], cr)
    else:
        cr.default_value = target
    for name, value in [("Roughness", rough), ("Metallic", metal)]:
        if value is None:
            continue
        dst = p.inputs[name]
        if dst.is_linked:
            nt.links.remove(dst.links[0])
        dst.default_value = value
    return m


def clone(name, ref, col=None, factor=0.5, rough=None, metal=None, blend="MIX"):
    if name in D.materials:
        return D.materials[name]
    m = mat(ref).copy()
    m.name = name
    if col is not None:
        mixbase(m, col, factor, blend, rough, metal)
    return m


def tint(name, ref, factors):
    return clone(name, ref, factors, 1.0, blend="MULTIPLY")


def patterned(name, ref, low, high, scale=0.45, rough=0.56, mix=0.88, metal=0.0, bump=0.003):
    m = clone(name, ref)
    nt = m.node_tree
    p = nt.nodes.get("Principled BSDF")
    cr = p.inputs["Base Color"]
    m.diffuse_color = basecol(high)

    def node(t, x, y):
        n = nt.nodes.new("ShaderNode" + t)
        n.location = (p.location.x + x, p.location.y + y)
        return n

    tc = node("TexCoord", -1200, -740)
    noise = node("TexNoise", -950, -740)
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 5.0
    noise.inputs["Roughness"].default_value = 0.67
    link = nt.links.new
    link(tc.outputs["Object"], noise.inputs["Vector"])
    pal = node("MixRGB", -640, -732)
    pal.inputs[1].default_value = basecol(low)
    pal.inputs[2].default_value = basecol(high)
    link(noise.outputs["Fac"], pal.inputs[0])
    if cr.is_linked and mix < 0.999:
        mul = node("MixRGB", -390, -725)
        mul.inputs[0].default_value = mix
        link(cr.links[0].from_socket, mul.inputs[1])
        link(pal.outputs[0], mul.inputs[2])
        link(mul.outputs[0], cr)
    else:
        link(pal.outputs[0], cr)
    for k, v in [("Roughness", rough), ("Metallic", metal)]:
        if p.inputs[k].is_linked:
            nt.links.remove(p.inputs[k].links[0])
        p.inputs[k].default_value = v
    if bump:
        micro = node("TexNoise", -920, -1110)
        micro.inputs["Scale"].default_value = 56.0
        micro.inputs["Detail"].default_value = 3.1
        link(tc.outputs["Object"], micro.inputs["Vector"])
        bn = node("Bump", -360, -1120)
        bn.inputs["Distance"].default_value = bump
        bn.inputs["Strength"].default_value = 0.35
        link(micro.outputs["Fac"], bn.inputs["Height"])
        if p.inputs["Normal"].is_linked:
            link(p.inputs["Normal"].links[0].from_socket, bn.inputs["Normal"])
        link(bn.outputs[0], p.inputs["Normal"])
    return m


def colorbrick(name="陶红 · 细缝面砖", c1="AC7057", c2="8A5446", grout="8B7269", wide=0.205, height=0.067):
    m = clone(name, "宝铎 · 细缝陶土面砖")
    nt = m.node_tree
    q = next(k for k in nt.nodes if k.type == "TEX_BRICK")
    for k, v in [
        ("Color1", basecol(c1)),
        ("Color2", basecol(c2)),
        ("Mortar", basecol(grout)),
        ("Scale", 1.0),
        ("Mortar Size", 0.0025),
        ("Mortar Smooth", 0.006),
        ("Brick Width", wide),
        ("Row Height", height),
    ]:
        if q.inputs[k].is_linked:
            nt.links.remove(q.inputs[k].links[0])
        q.inputs[k].default_value = v
    m.diffuse_color = basecol(c1)
    return m


def glass_set():
    for src, code in [
        ("gl0", "132937"),
        ("gl1", "203243"),
        ("gl2", "324859"),
        ("gl3", "41576B"),
        ("gl4", "4D616E"),
        ("gl5", "687C86"),
        ("gl6", "547087"),
        ("gl7", "466C7B"),
        ("gl9", "557383"),
    ]:
        m = clone("窗格 · " + src, src, code, 0.47, 0.202, 0.32)
        for n in m.node_tree.nodes:
            if n.type == "BUMP":
                n.inputs["Strength"].default_value = 0.13
                n.inputs["Distance"].default_value = 0.005
        p = m.node_tree.nodes["Principled BSDF"]
        for k, v in [("Coat Weight", 0.27), ("Coat Roughness", 0.146)]:
            if p.inputs[k].is_linked:
                m.node_tree.links.remove(p.inputs[k].links[0])
            p.inputs[k].default_value = v


def setup():
    glass_set()
    colorbrick()
    colorbrick("陶红 · 转角阴面", "925843", "784031", "7B5B53")
    colorbrick("陶红 · 单元板", "BA775B", "A16853", "6E5247", 1.2, 0.6)
    colorbrick("浅砖 · 教学立面", "B98670", "A06B58", "AF887A", 0.232, 0.072)
    tint("玫瑰 · 磨砂花岗岩", "librose", (1.38, 0.99, 1.06))
    tint("浅玫 · 勒脚石", "tread", (1.23, 0.99, 0.95))
    tint("教学楼 · 浅石带", "liblight", (1.03, 0.984, 0.92))
    tint("银杏白 · 立柱", "libgrey", (1.57, 1.58, 1.55))
    tint("花岗岩 · 湿面", "libash", (0.39, 0.44, 0.51))
    tint("日影 · 棕铜", "porticobronze", (0.76, 0.82, 0.83))
    tint("标线 · 白色", "ivory", (1.25, 1.25, 1.25))
    tint("弹性 · 深蓝", "万人体育场 · 蓝色弹性面层", (0.77, 1.08, 0.84))
    tint("玻璃 · 灰蓝", "窗格 · gl2", (0.8, 1.0, 1.2))
    tint("玻璃 · 浅青", "窗格 · gl3", (0.89, 1.08, 1.16))
    tint("玻璃 · 天光", "窗格 · gl6", (1.15, 1.31, 1.4))
    patterned("铝板 · 浅雾", "silver", "AAB0B7", "E2E4E1", 2.6, 0.39, 0.92, 0.48, 0.001)
    patterned("骨白 · 金属", "silver", "DFE2DF", "F5F3E5", 2.6, 0.43, 0.94, 0.36, 0.001)
    patterned("锌灰 · 银边", "steel", "657181", "A6B0AC", 1.2, 0.285, 0.93, 0.69, 0.0008)
    patterned("深青 · 氟碳", "steel", "233137", "465059", 0.89, 0.245, 0.93, 0.51, 0.001)
    patterned("釉黑 · 嵌条", "granite", "281F23", "45313A", 2.8, 0.35, 0.93, 0.08, 0.0008)
    patterned("玻璃 · 背衬", "slate", "14242E", "2D4149", 0.7, 0.23, 0.91, 0.28, 0.0005)
    patterned("入口 · 磨光水磨石", "silver", "B4AC9E", "D4D1CB", 4.0, 0.19, 0.96, 0.16, 0.0004)
    patterned("金霞 · 拉丝铜", "silver", "BB8931", "FFD777", 3.1, 0.32, 0.98, 0.57, 0.0006)
    for i in range(4):
        tint(
            "广场 · 暖石%d" % i,
            "tread",
            [(1.23, 1.04, 0.91), (1.06, 0.95, 0.89), (0.95, 0.93, 0.91), (1.1, 0.955, 0.91)][i],
        )
    for i in range(4):
        tint(
            "玫红 · 米石%d" % i,
            "librose",
            [(1.37, 0.74, 0.64), (1.27, 0.67, 0.61), (1.26, 0.85, 0.83), (1.33, 0.77, 0.77)][i],
        )


def override(obj, change):
    for slot in obj.material_slots:
        if slot.name in change:
            slot.material = mat(change[slot.name])


def select_faces(obj, fn, replace=None):
    """Work on isolated mesh surfaces. Input is min, max and center per polygon and its material key."""
    m = obj.data

    def data(a, k, t, w=1):
        ar = np.empty(len(a) * w, t)
        a.foreach_get(k, ar)
        return ar.reshape(-1, w) if w != 1 else ar

    co = data(m.vertices, "co", "f", 3)
    inds = data(m.loops, "vertex_index", "i")
    p = data(m.polygons, "loop_start", "i")
    mi = data(m.polygons, "material_index", "i")
    mn = np.minimum.reduceat(co[inds], p, axis=0)
    mx = np.maximum.reduceat(co[inds], p, axis=0)
    c = (mn + mx) / 2
    tags = np.array([n.name for n in m.materials])[mi]
    sel = fn(mn, mx, c, tags)
    if type(sel) is dict:
        for key, mask in sel.items():
            if key not in m.materials:
                m.materials.append(mat(key))
            mi[mask] = m.materials.find(key)
        m.polygons.foreach_set("material_index", mi)
        m.update()
        return
    sel = np.asarray(sel, bool)
    if not sel.any():
        return
    print("REWORK", obj.name, int(sel.sum()), flush=True)
    if replace:
        if replace not in m.materials:
            m.materials.append(mat(replace))
        mi[sel] = m.materials.find(replace)
        m.polygons.foreach_set("material_index", mi)
        m.update()
        return
    bm = bmesh.new()
    bm.from_mesh(m)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.flatnonzero(sel)], context="FACES")
    bm.to_mesh(m)
    bm.free()
    m.update()


def removeone(name):
    ob = get(name)
    m = ob.data
    bpy.data.objects.remove(ob, do_unlink=True)
    if m and m.users == 0:
        D.meshes.remove(m)


def adjust_points(test):
    # Edit instance carriers, preserving scales and the existing seasonal node networks.
    for o in list(S.objects):
        key = o.get("instance_key")
        if (
            not key
            or o.type != "MESH"
            or not o.modifiers
            or "scales" not in o.data.attributes
            or key.startswith("C")
        ):
            continue
        m = o.data
        n = len(m.vertices)
        if not n:
            continue
        a = np.empty(n * 3, "f")
        m.vertices.foreach_get("co", a)
        a = a.reshape(-1, 3)
        mask = test(key, *a.T)
        if mask is None:
            continue
        ids = np.flatnonzero(mask)
        if not len(ids):
            continue
        remember(o)
        if m.shape_keys:
            # Animated carriers share a fixed vertex order. Park the replaced instances below grade.
            a[ids, 2] = -200.0
            m.vertices.foreach_set("co", a.ravel())
            for block in m.shape_keys.key_blocks:
                co = np.empty(n * 3, "f")
                block.data.foreach_get("co", co)
                co.reshape(-1, 3)[ids, 2] = -200.0
                block.data.foreach_set("co", co)
            m.update()
            continue
        bm = bmesh.new()
        bm.from_mesh(m)
        bm.verts.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.verts[i] for i in ids], context="VERTS")
        bm.to_mesh(m)
        bm.free()
        m.update()
        if not m.vertices:
            o.hide_render = True
        if m.vertices:
            assert len(m.attributes["scales"].data) == len(m.vertices)


class G:
    def __init__(self, title, cat):
        self.title = title
        self.cat = cat
        self.v = array("f")
        self.i = array("i")
        self.l = array("i")
        self.a = array("i")
        self.names = {}

    def add(self, vs, idx, ln, k):
        n = len(self.v) // 3
        self.v.extend(vs)
        self.i.extend(n + i for i in idx)
        self.l.extend(ln)
        self.a.extend([self.names.setdefault(k, len(self.names))] * len(ln))

    def flush(self):
        if not self.a:
            return
        m = D.meshes.new(self.title)
        m.vertices.add(len(self.v) // 3)
        m.vertices.foreach_set("co", self.v)
        m.loops.add(len(self.i))
        m.loops.foreach_set("vertex_index", self.i)
        m.polygons.add(len(self.a))
        m.polygons.foreach_set(
            "loop_start", np.cumsum(np.array([0] + list(self.l[:-1]), "i"), dtype=np.int32)
        )
        for k in self.names:
            m.materials.append(mat(k))
        m.polygons.foreach_set("material_index", self.a)
        m.update(calc_edges=True)
        m.polygons.foreach_set("use_smooth", np.zeros(len(m.polygons), bool))
        m.update()
        if m.validate(verbose=False):
            print("mesh normalized", m.name)
        ob = D.objects.new(self.title, m)
        collect(self.cat).objects.link(ob)
        ob["版本"] = "校园建筑 1.0"
        return ob


def collect(name):
    if name not in D.collections:
        coll = D.collections.new(name)
        S.collection.children.link(coll)
    return D.collections[name]


new = []
g = None


@contextmanager
def group(title, cat):
    global g
    old = g
    g = G(title, cat)
    yield g
    obj = g.flush()
    if obj:
        new.append(obj)
    g = old


def face(v, k):
    g.add([a for p in v for a in p], range(len(v)), [len(v)], k)


def q(a, b, c, d, k):
    face((a, b, c, d), k)


idx = (0, 3, 2, 1, 4, 5, 6, 7, 0, 1, 5, 4, 1, 2, 6, 5, 2, 3, 7, 6, 3, 0, 4, 7)


def prism(bottom, top, k):
    g.add([z for v in (*bottom, *top) for z in v], idx, [4] * 6, k)


def box(x, y, z, w, d, h, k, angle=0):
    # x,y centre. z bottom.
    ca = cos(angle) * 0.5
    sa = sin(angle) * 0.5
    dx = ca * w
    dy = sa * w
    ex = -sa * d
    ey = ca * d
    lo = [
        (x - dx - ex, y - dy - ey),
        (x + dx - ex, y + dy - ey),
        (x + dx + ex, y + dy + ey),
        (x - dx + ex, y - dy + ey),
    ]
    if h > 0:
        g.add([v for height in [z, z + h] for a, b in lo for v in (a, b, height)], idx, [4] * 6, k)
    else:
        face([(*p, z) for p in lo], k)


def stripe(p0, p1, z, w, k, h=0.0):
    (x, y), (X, Y) = p0, p1
    box((x + X) / 2, (y + Y) / 2, z, hypot(X - x, Y - y), w, h, k, atan2(Y - y, X - x))


def tube(p0, p1, r, k, n=8, tip=None, cap=True):
    a = Vector(p0)
    b = Vector(p1)
    d = (b - a).normalized()
    if d.length < 0.5:
        return
    U = d.orthogonal().normalized()
    V = d.cross(U)
    vs = []
    for j in range(n):
        t = tau * j / n
        vs.append(U * cos(t) + V * sin(t))
    coords = [p + v * rad for p, rad in [(a, r), (b, tip if tip else r)] for v in vs]
    link = [t for j in range(n) for t in (j, (j + 1) % n, (j + 1) % n + n, j + n)]
    fs = [4] * n
    if cap:
        link.extend([*range(n - 1, -1, -1), *range(n, n * 2)])
        fs.extend([n, n])
    g.add([v for p in coords for v in p], link, fs, k)


def cyl(x, y, z, r, h, k, n=16, tip=None):
    tube((x, y, z), (x, y, z + h), r, k, n, tip)


def path(pts, r, k, n=6):
    for a, b in zip(pts, pts[1:]):
        tube(a, b, r, k, n, cap=False)


def poly(xy, z, h, k):
    a = [(*p, z) for p in xy]
    b = [(*p, z + h) for p in xy]
    if h > 0:
        face(a[::-1], k)
        for j in range(len(a)):
            q(a[j - 1], a[j], b[j], b[j - 1], k)
    face(b, k)


def ring(x, y, z, r, w, h, k, a=0, b=tau, n=96):
    v = arc(x, y, r + w / 2, a, b, n)
    u = arc(x, y, r - w / 2, a, b, n)
    for j in range(n):
        p = [v[j], v[j + 1], u[j + 1], u[j]]
        if h > 0:
            prism([(*t, z) for t in p], [(*t, z + h) for t in p], k)
        else:
            face([(*t, z) for t in p], k)


def anglebox(x0, y0, a):
    ca = cos(a)
    sa = sin(a)

    def p(u, v, z=None):
        xy = x0 + u * ca - v * sa, y0 + u * sa + v * ca
        return xy if z is None else (*xy, z)

    def b(u, v, z, w, d, h, k, rot=0):
        box(*p(u, v), z, w, d, h, k, a + rot)

    return p, b


def decal(points, plane, k):
    # Fill a vector polygon with triangles using Blender's native tessellator.
    v = [Vector(p) for p in points]
    for tri in mathutils.geometry.tessellate_polygon([v]):
        face([plane(*points[j]) for j in tri], k)


def mesh_text(outlines, origin, right, up, size, depth, k, edge=None):
    org = Vector(origin)
    x = Vector(right)
    y = Vector(up)
    z = x.cross(y).normalized()
    for vs, tri, rings in outlines:

        def ph(i, d):
            return org + (x * vs[i][0] + y * vs[i][1]) * size + z * d

        for a, b, c in tri:
            face([ph(a, depth), ph(b, depth), ph(c, depth)], k)
            face([ph(c, 0), ph(b, 0), ph(a, 0)], edge or k)
        for r in rings:
            for a, b in zip(r, r[1:] + r[:1]):
                q(ph(a, 0), ph(b, 0), ph(b, depth), ph(a, depth), edge or k)


def glyph(name, *args):
    mesh_text(json.loads((here / "lettering.json").read_text("utf8"))[name], *args)


scatterers = defaultdict(list)


def plant(key, x, y, z=0.12, scale=1, angle=None, cat="55 · 街景和园艺"):
    if isinstance(scale, (float, int)):
        scale = (scale,) * 3
    scatterers[(key, cat)].append(((x, y, z), angle if angle is not None else U(0, tau), scale))


def scatter_all():
    for (key, cat), items in scatterers.items():
        prototype = "hedge_red" if key == "plaza_hedge" else key
        src = next(
            (
                o
                for o in S.objects
                if o.get("instance_key") == prototype and o.modifiers and "scales" in o.data.attributes
            ),
            None,
        )
        if not src:
            raise RuntimeError(key)
        name = cat.split("·")[-1].strip() + " · " + key + " × " + str(len(items))
        m = D.meshes.new(name)
        m.vertices.add(len(items))
        m.vertices.foreach_set("co", np.array([v[0] for v in items], "f").ravel())
        for k, seq in [("scales", [v[2] for v in items]), ("angles", [(0, 0, v[1]) for v in items])]:
            attr = m.attributes.new(k, "FLOAT_VECTOR", "POINT")
            attr.data.foreach_set("vector", np.array(seq, "f").ravel())
        m.update()
        ob = D.objects.new(name, m)
        collect(cat).objects.link(ob)
        tree = src.modifiers[0].node_group
        if key == "plaza_hedge":
            tree = tree.copy()
            tree.name = "广场 · 低篱点位"
            tree["版本"] = "校园建筑 1.0"
            tree.nodes["source"].inputs["Object"].default_value = D.objects["世纪广场 · 紫叶檵木"]
        ob.modifiers.new("分布", "NODES").node_group = tree
        ob["版本"] = "校园建筑 1.0"
        ob["来源"] = key
        new.append(ob)


def bike_row(x, y, count, along=0, scale=1):
    for j in range(count):
        offset = (j - (count - 1) / 2) * 0.76 * scale
        if R() < 0.105:
            continue
        dx = x + cos(along) * offset + U(-0.14, 0.14)
        dy = y + sin(along) * offset + U(-0.17, 0.17)
        plant("ride" + str(rng.randrange(8)), dx, dy, 0.144, scale, along + pi * 0.5 + U(-0.21, 0.21))


def person(x, y, z=0.15, ang=None):
    plant("ped" + str(rng.randrange(10)), x, y, z, U(0.95, 1.07), ang)


def rail(a, b, z, h=1.04, mat="锌灰 · 银边", n=None):
    n = n or ceil(dist(a, b) / 1.5)
    for i in range(n + 1):
        x = a[0] + (b[0] - a[0]) * i / n
        y = a[1] + (b[1] - a[1]) * i / n
        cyl(x, y, z, 0.029, h, mat, 6)
    for f in (0.28, 0.57, 1.0):
        tube((*a, z + f * h), (*b, z + f * h), 0.036 if f == 1 else 0.017, mat, 7)


def grille(x, y, z, w, d, h, axis=0):
    p, b = anglebox(x, y, axis)
    b(0, 0, z, w, d, h, "unit")
    b(0, -d / 2 - 0.015, z + 0.08, w - 0.15, 0.025, h - 0.16, "vent")
    for i in range(1, 9):
        b(0, -d / 2 - 0.041, z + 0.08 + (h - 0.16) * i / 9, w - 0.11, 0.046, 0.019, "alum")
    b(0, 0, z + h, w + 0.08, d + 0.085, 0.049, "silver")
    cyl(x, y, z + h + 0.052, min(w, d) * 0.4, 0.048, "charcoal", 18)
    ring(x, y, z + h + 0.09, min(w, d) * 0.39, 0.033, 0.04, "alum", n=18)
    for j in range(-2, 3):
        b(j * d * 0.11, 0, z + h + 0.106, 0.024, d * 0.58, 0.021, "steel")
