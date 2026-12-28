"""Build the Xiasha waterside and west entrance update, Blender 4.4.
Code MIT. Geometry in waterside.npz is CC BY 4.0, see CREDITS.md.
Run on a clean 1.1.0 release only. This module is not run by the .blend.
"""

import sys, argparse, hashlib
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from campus_core import *
from mathutils import Matrix
import plaza
import reshoot

PACK = "37172a4029575339bd1a65114ff54bce0a1afdeaf712027b3f9ad604fa8fd510"
PARENT = {
    "0eb9c5b32ecc1be1874ef31dc2d103ba2fdf43ee12a4d890945433ef8f797aa6",
    "1b9f4bec2a86d01fc1fe176041f0e8db6843b6d0a678e81bcb4a8946378ac115",
}
POND = "62 · 睡莲池与曲桥"
RILL = "63 · 中轴与世纪广场"
GYM = "64 · 健盛体育馆西入口"
GARDEN = "65 · 园路与北庭"
STACK = "66 · 图书馆窗内"
SOURCE = "《浙理下沙漫游》1.4.0 · 经许可改编 · CC BY 4.0"
TURF = "庭草 · 低剪草坪与林下青草"
COVER = "缟白 · 中轴石"
STEP = "睡莲池 · 汀步"
IRON = "深青 · 氟碳"
ZINC = "锌灰 · 银边"
LIGHT = "骨白 · 金属"
POOL = "玉泉 · 池水"
SHADE = "水岸 · 水线花岗岩"
LIP = "水岸 · 浅色压顶"
SHADOW = "水岸 · 毛面分缝"
PAVING = "水岸 · 烧毛花岗石"
ROSE = "水岸 · 暖灰石阶"
WALK = "水岸 · 湿石板"
LIM = "浅色 · 花岗岩"
DECK = "水岸 · 银灰桥面"
ASH = "水岸 · 灰白混凝土"
BARK = "水岸 · 深色槽底"
panel = {}
loaded = []


def materials():
    for key, ref, lo, hi, scale, rough, bump in [
        (SHADE, "tread", "393633", "726B5D", 2.06, 0.379, 0.0042),
        (LIP, "tread", "BCB3A6", "E2DBCE", 1.71, 0.47, 0.0019),
        (SHADOW, "granite", "373737", "565651", 3.36, 0.555, 0.0021),
        (PAVING, "tread", "948979", "B9AC99", 2.7, 0.63, 0.0038),
        (ROSE, "tread", "98816D", "C5A38C", 1.1, 0.667, 0.0036),
        (WALK, "tread", "646154", "9E907B", 2.61, 0.49, 0.004),
        (DECK, "tread", "9F9F97", "D4CEC2", 1.8, 0.62, 0.0039),
        (ASH, "libash", "928E87", "C0B9A9", 0.94, 0.625, 0.0031),
        (BARK, "granite", "2B2A28", "5D5142", 4.16, 0.67, 0.0035),
        ("球馆 · 陶砖阴面", "libash", "7D4B35", "A37460", 1.94, 0.62, 0.0033),
        ("球馆 · 陶砖亮面", "libash", "A96F55", "C7936E", 1.181, 0.59, 0.0022),
        ("球馆 · 陶砖本色", "libash", "965C40", "BB805F", 1.392, 0.66, 0.0037),
        ("球馆 · 铝合金格栅", "silver", "847E73", "B2AAA0", 0.9, 0.399, 0.0009),
        ("球馆 · 蓝棚", "ivory", "293962", "3D5C8A", 0.861, 0.57, 0.0013),
        ("球馆 · 藏青瓦", "ivory", "1C2841", "304F73", 1.5, 0.639, 0.0011),
    ]:
        patterned(key, ref, lo, hi, scale, rough, 0.972, 0.015, bump)
    clone("水岸 · 反光红", "ivory", "B53723", 0.98, 0.356, 0.068)
    clone("水岸 · 暗铜", "steel", "7C6142", 0.95, 0.375, 0.59)
    clone("球馆 · 铝窗衬", "steel", "506470", 0.96, 0.392, 0.5)
    clone("球馆 · 黄线", "ivory", "E6B363", 0.99, 0.69, 0)
    clone("水岸 · 跳沫", "泉水 · 雾化", "D4EFEE", 0.80, 0.21, 0.01)
    panel.update(
        {
            2: "alum",
            3: "aquadark",
            4: "baffle",
            57: "gl0",
            58: "gl1",
            59: "gl2",
            60: "gl3",
            61: "gl4",
            63: "gl6",
            64: "gl7",
            66: "glassroof",
            69: TURF,
            73: "gymamber",
            74: "gymclear",
            75: "gymlite",
            76: "gymopal",
            77: "gymsand",
            78: "gymstone",
            82: "ivory",
            89: "lamp",
            141: "libgrey",
            142: "liblight",
            147: "libstone",
            148: "libtrim",
            151: "lime",
            162: "pewter",
            163: "pink",
            168: "plaza",
            169: "plinth",
            172: "porticobronze",
            180: "riser",
            213: "silkframe",
            215: "silklamp",
            222: "silver",
            224: "slate",
            225: "soil",
            226: "solar",
            229: "steel",
            233: "stonemortar",
            241: "tint",
            252: "warmjoint",
            259: "球馆 · 黄线",
            375: "教学楼 · 浅石带",
            406: POOL,
            410: "玻璃 · 浅青",
            411: "玻璃 · 灰蓝",
            437: "窗格 · gl0",
            438: "窗格 · gl1",
            439: "窗格 · gl2",
            440: "窗格 · gl3",
            479: "银杏白 · 立柱",
            480: ZINC,
            506: "馆前 · 暖灰花岗岩",
            508: "馆前 · 浅蔷薇石",
            511: LIGHT,
            687: "泉水 · 透亮",
            688: "水岸 · 跳沫",
            689: "泉水 · 雾化",
            721: COVER,
            722: ASH,
            723: PAVING,
            724: SHADE,
            725: LIGHT,
            726: ZINC,
            727: LIM,
            729: "charcoal",
            730: IRON,
            731: "steel",
            732: "charcoal",
            735: "水岸 · 反光红",
            738: SHADOW,
            739: "广场 · 磨面芝麻灰",
            740: "soil",
            749: "球馆 · 陶砖本色",
            750: "球馆 · 陶砖亮面",
            751: "铝板 · 浅雾",
            752: "球馆 · 蓝棚",
            753: "球馆 · 藏青瓦",
            754: "球馆 · 铝窗衬",
            755: "球馆 · 铝合金格栅",
            756: "球馆 · 陶砖亮面",
            757: "球馆 · 陶砖阴面",
            803: "玻璃 · 浅青",
            804: SHADE,
            805: WALK,
            806: IRON,
            808: PAVING,
            809: LIP,
            810: DECK,
            811: SHADOW,
            812: BARK,
            813: STEP,
            814: SHADE,
            815: PAVING,
            816: LIP,
            817: "水岸 · 暗铜",
            832: "标线 · 白色",
        }
    )
    for j in range(9):
        name = "园路 · 自然面 %02d" % (j + 1)
        u = [0, 2, 3, 1, 6, 4, 8, 7, 5][j]
        cols = ["%02X%02X%02X" % (b + u * 4, b + u * 4 - 5, b + u * 4 - 16) for b in (114, 156)]
        patterned(name, "tread", *cols, 3.17, 0.66, 0.955, 0.01, 0.0057)
        panel[833 + j] = name


def trim_ob(ob, mask):
    """Edit in the working copy. BMesh keeps the animated flag and shape keys."""
    me = ob.data
    if not mask.any():
        return
    b = bmesh.new()
    b.from_mesh(me)
    b.faces.ensure_lookup_table()
    bmesh.ops.delete(b, geom=[b.faces[i] for i in np.flatnonzero(mask)], context="FACES")
    b.to_mesh(me)
    b.free()
    me.update()
    ob["局部改造"] = "校园建筑 1.2"
    print("TRIM", ob.name, mask.sum(), flush=True)


def trim(key, prefix):
    ob = get(prefix)
    size = payload["n%d" % key]
    assert tuple(size) == (len(ob.data.vertices), len(ob.data.polygons)), prefix
    m = np.zeros(size[1], bool)
    m[payload["d%d" % key]] = True
    trim_ob(ob, m)


def retire(name):
    ob = get(name)
    ob.hide_render = True
    ob.hide_viewport = True
    ob["保留原因"] = "1.1 对照件，正式画面由 1.2 集合接替"
    # Only superseded accessories with their own visibility animation are muted.
    if ob.animation_data and ob.animation_data.action:
        for f in ob.animation_data.action.fcurves:
            if f.data_path in ("hide_render", "hide_viewport"):
                f.mute = True
    return ob


def part(j, name, cat, selection=None, fix=False):
    xyz = payload["v%d" % j]
    f = payload["f%d" % j]
    mi = payload["m%d" % j]
    if selection is not None:
        pick = selection(xyz[f].mean(1), mi)
        f = f[pick]
        mi = mi[pick]
    assert len(f) > 0
    used, inv = np.unique(f.ravel(), return_inverse=True)
    pts = np.ascontiguousarray(xyz[used])
    idx = inv.astype("i").ravel()
    me = D.meshes.new(name)
    me.vertices.add(len(pts))
    me.vertices.foreach_set("co", pts.ravel())
    me.loops.add(len(idx))
    me.loops.foreach_set("vertex_index", idx)
    me.polygons.add(len(f))
    me.polygons.foreach_set("loop_start", np.arange(0, len(idx), 3, dtype="i"))
    keys, mi0 = np.unique(mi, return_inverse=True)
    for key in keys:
        nm = panel[key]
        mat0 = D.materials.get(nm) if j in (52, 160) else None
        me.materials.append(mat0 or mat(nm))
    me.polygons.foreach_set("material_index", mi0.astype("i").ravel())
    me.update(calc_edges=True)
    me.polygons.foreach_set("use_smooth", np.zeros(len(me.polygons), bool))
    me.validate()
    if fix:
        # Merge split export seams. Orient closed blocks and exposed pool caps separately.
        b = bmesh.new()
        b.from_mesh(me)
        bmesh.ops.remove_doubles(b, verts=list(b.verts), dist=0.00006)
        bmesh.ops.recalc_face_normals(b, faces=list(b.faces))
        b.normal_update()
        for fc in b.faces:
            if keys[fc.material_index] in [406, 740] and fc.normal.z < -0.99:
                fc.normal_flip()
        b.to_mesh(me)
        b.free()
        me.update()
    me.polygons.foreach_set("use_smooth", np.full(len(me.polygons), j == 619, bool))
    me.update()
    ob = D.objects.new(name, me)
    collect(cat).objects.link(ob)
    ob["模型来源"] = SOURCE
    ob["版本"] = "校园建筑 1.2"
    ob["分区编号"] = j
    loaded.append(ob)
    if "x%d" % j in payload:
        for i, matrix in enumerate(payload["x%d" % j]):
            inst = ob if i == 0 else ob.copy()
            if i:
                collect(cat).objects.link(inst)
                loaded.append(inst)
            inst.matrix_world = Matrix([*matrix.tolist(), [0.0, 0.0, 0.0, 1.0]])
    return ob


def clean_plantings():
    """Resolve the footprints of old beds, rows, temporary stops and the short bridge."""
    for ob in list(S.objects):
        if ob.type != "MESH" or not ob.modifiers or not len(ob.data.vertices):
            continue
        me = ob.data
        if "scales" not in me.attributes:
            continue
        tag = ob.get("instance_key") or ob.get("来源") or ""
        if tag.startswith("C"):
            continue
        n = len(me.vertices)
        p = np.empty((n, 3), "f")
        me.vertices.foreach_get("co", p.ravel())
        x, y, z = p.T
        rr = np.hypot(x, y - 269)
        close = (abs(x) < 9.9) & (y > 109) & (y < 211)
        clear = close.copy()
        clear |= (x > 306.7) & (x < 335.15) & (y > 417.5) & (y < 497.7)
        clear |= (x > 336.5) & (x < 430) & (y > 403.62) & (y < 409.6)
        clear |= (y > 276.6) & (y < 315) & (rr > 54.1) & (rr < 62.5) & (z > 1.35)
        clear |= (rr > 53.45) & (rr < 65.5) & (y < 261) & (abs(x) > 9.3)
        clear |= (abs(x) > 31.1) & (abs(x) < 53.5) & (y > 401.39) & (y < 414.1)
        clear |= (x > -60.1) & (x < -32.39) & (y > 177.41) & (y < 190.73) & (z > 0.32)
        clear |= (np.hypot(x + 63, y - 188) < 7.01) & (z > 0.0)
        if ob.name.startswith("睡莲池 · hedge_"):
            clear[:] = True
        clear |= (x > -47.8) & (x < -39.13) & (y > 133.9) & (y < 148.46) & (z > -0.19)
        if not clear.any():
            continue
        if me.shape_keys:
            # Move all populated poses together. The original carrier indices stay stable.
            for block in me.shape_keys.key_blocks:
                a = np.empty_like(p)
                block.data.foreach_get("co", a.ravel())
                a[clear, 2] = -200
                block.data.foreach_set("co", a.ravel())
            p[clear, 2] = -200
            me.vertices.foreach_set("co", p.ravel())
        else:
            b = bmesh.new()
            b.from_mesh(me)
            b.verts.ensure_lookup_table()
            bmesh.ops.delete(b, geom=[b.verts[i] for i in np.flatnonzero(clear)], context="VERTS")
            b.to_mesh(me)
            b.free()
            if not me.vertices:
                ob.hide_render = True
        me.update()


def bridge_opening():
    v = payload["v423"][payload["f423"]]
    c = v.mean(1)
    r = np.hypot(c[:, 0], 269 - c[:, 1])
    theta = np.arctan2(269 - v[:, :, 1], np.abs(v[:, :, 0]))
    # The raised planter originally continued over the top of both footbridges.
    edge = (abs(theta - 0.768898) < 0.03684).any(1)
    cut = (
        edge & (r > 53.42) & (r < 55.56) & (v[:, :, 2].max(1) > 0.60) & np.isin(payload["m423"], [740, 810])
    )
    assert 56 < sum(cut) < 94
    with group("广场 | 跨池步道两侧收口", RILL):
        for s in [-1, 1]:
            for t in [0.732002, 0.805795]:
                a = (s * cos(t), -sin(t))
                box(54.657 * a[0], 269 + 54.657 * a[1], 0.353, 1.716, 0.091, 0.319, ASH, atan2(*a[::-1]))
            for s1 in [-1, 1]:
                t = 0.768898 + s1 * 0.0572
                plant(
                    "hedge_bus",
                    s * 54.576 * cos(t),
                    269 - 54.576 * sin(t),
                    0.631,
                    (1.034, 1.184, 0.681),
                    -s * t,
                    RILL,
                )
                t = 0.768898 + s1 * 0.0767
                plant(
                    "hedge_bus",
                    s * 54.576 * cos(t),
                    269 - 54.576 * sin(t),
                    0.63,
                    (1.031, 1.18, 0.679),
                    -s * t,
                    RILL,
                )
    return ~cut


def water_lilies():
    """Rebuild the early nine-sided leaf proxies in place. Leave the fine floating leaves in 1.1."""
    ob = retire("校园湖 | 岸线")
    me = ob.data
    assert {m.name for m in me.materials} == {LIM, COVER, "睡莲 · 叶1", "睡莲 · 叶2", "lf_pal1", "bloom"}
    state = rng.getstate()
    rng.seed(61263)
    with group("睡莲 | 湖上分瓣叶与浅粉花", POND):
        for f in me.polygons:
            if len(f.vertices) != 9:
                continue
            x, y, z = f.center
            if -67 < x < -56 and 182 < y < 193:
                continue
            r = U(0.133, 0.26)
            if hypot(x + 63, y - 188) < 9.39:
                continue
            plaza.lotus(x, y, r, R() < 0.157)
            if R() > 0.47:
                a = U(0, tau)
                plaza.lotus(x + r * 1.74 * cos(a), y + r * 1.77 * sin(a), r * U(0.52, 0.868), R() < 0.1)
    plaza.winterpause()
    rng.setstate(state)


def structures():
    for k, prefix in [
        (1, "中轴 | 草坪"),
        (2, "世纪广场 | 同心"),
        (177, "世纪广场 | 环形"),
        (46, "学生活动中心 | 斜挑"),
        (233, "北庭 | 菱形"),
        (92, "校内外道路 |"),
    ]:
        trim(k, prefix)
    for name in [
        "体育馆 | 双翼",
        "体育馆 | 南侧",
        "睡莲池 | 亲水石阶",
        "睡莲池 | 短桥",
        "睡莲池 | 湖心喷泉",
        "湖岸 · 五阶积雪",
    ]:
        retire(name)
    water_lilies()
    new.append(get("睡莲池 | 分瓣睡莲"))
    plaza.winterpause()
    passage = bridge_opening()
    clean_plantings()
    part(52, "健盛 | 双翼屋面与后退的西墙", GYM)
    part(160, "健盛 | 南窗、折角和穿孔板", GYM)
    part(401, "健盛 | 西侧陶砖、铺地与门洞", GYM)
    part(619, "健盛 | 八根铝包圆柱", GYM)
    part(402, "健盛 | 遮阳格栅与桁架", GYM)
    part(403, "健盛 | 外楼梯与上层步廊", GYM)
    part(404, "健盛 | 西侧蓝篷", GYM)
    part(433, "健盛 | 停车分隔与南缘树池", GYM)
    for j, side in [(421, "西"), (422, "东")]:
        part(j, "北庭 | " + side + "侧灯架与临水石台", GARDEN)
    for j, side in [(438, "东"), (439, "西")]:
        part(j, "广场 | " + side + "北侧微地形", RILL)
    part(435, "教学草坪 | 片石小径", GARDEN)
    for s, label in [(-1, "西"), (1, "东")]:
        part(
            423,
            "广场 | " + label + "池石岸与阶式花槽",
            RILL,
            lambda c, m: (s * c[:, 0] > 0) & (m != 406) & passage,
            True,
        )
    part(423, "广场 | 两翼浅水面", RILL, lambda c, m: m == 406)
    part(424, "中轴 | 双端圆池与跨渠石板", RILL, lambda c, m: m != 406, True)
    part(424, "中轴 | 长渠水面", RILL, lambda c, m: m == 406)
    part(425, "睡莲 | 池口、花池与台地", POND, lambda c, m: (c[:, 1] >= 181.0) & (m != 406), True)
    part(425, "睡莲 | 五折石桥、桥墩与南岸", POND, lambda c, m: (c[:, 1] < 181.0) & (m != 406), True)
    part(425, "睡莲 | 出水口与圆池水面", POND, lambda c, m: m == 406)
    ob = part(623, "睡莲 | 喷嘴与涌泉", POND)
    new.append(ob)
    plaza.winterpause()


def pond_stairs():
    """Retain the terraced edge visible in the earlier reference, west of the outlet."""
    rng.seed(55139)
    a, b = pi * 1.133, pi * 1.4307
    cut = 6.631
    with group("睡莲 | 五阶弧形亲水石岸", POND):
        for i in range(5):
            w = 0.431
            outer = cut + w * (i + 1)
            z = 0.196 - i * 0.113
            ring(-63, 188, -0.667, outer - w * 0.5 - 0.032, w + 0.021, z + 0.617, SHADE, a, b, 48)
            ring(-63, 188, z - 0.0665, outer - 0.015, 0.096, 0.029, SHADOW, a, b, 48)
            ring(-63, 188, z - 0.054, outer - w * 0.5 - 0.003, w + 0.014, 0.046, WALK, a, b, 48)
            # Four sub-facets to a slab. Offset the cross joints on alternate courses.
            n = 12 + i
            for j in range(n):
                lo = a + (b - a) * j / n + 0.00032
                hi = a + (b - a) * (j + 1) / n - 0.00032
                m = C([LIP, PAVING, STEP, STEP]) if i < 3 else C([WALK, PAVING, STEP])
                ring(-63, 188, z - 0.039, outer - w * 0.5 + 0.013, w + 0.004, 0.039, m, lo, hi, 4)
                ring(-63, 188, z - 0.038, outer + 0.018, 0.012, 0.033, m, lo, hi, 4)
        for i in range(3):
            r = 8.93 + 0.125 * i
            ring(
                -63, 188, -0.306, r, 0.016, 0.002, plaza.H2, a + 0.071 + i * 0.031, b - 0.17 + i * 0.033, 62
            )
    for j in range(19):
        t = U(2.996, 3.495)
        r = U(6.81, 8.447)
        x, y = -63 + r * cos(t), 188 + r * sin(t)
        plant(C(["ROCK_A", "ROCK_B", "ROCK_C"]), x, y, -0.47, U(0.269, 0.572), U(0, tau), POND)
        plant("tuft" + str(rng.randrange(3)), x + 0.1, y, -0.206, U(1.04, 2.17), U(0, tau), POND)


def pond_margin():
    """Extend the lake to the smaller basin, sharing the actual former shore coordinates."""
    terrain = get("地貌 | 下沙平原").data
    coord = np.empty((len(terrain.vertices), 3), "f")
    terrain.vertices.foreach_get("co", coord.ravel())
    p = []
    for x, y in [
        (-70.385, 180.273),
        (-65.018, 178.887),
        (-65.355, 181.282),
        (-61.123, 180.894),
        (-64.518, 184.441),
        (-66.317, 187.179),
        (-76.473, 190.184),
    ]:
        delta = np.linalg.norm(coord - (x, y, -0.310), axis=1)
        assert delta.min() < 0.002
        p.append(tuple(coord[delta.argmin()]))
    with group("睡莲 | 回水岸线", POND):
        for a, b, c in [(0, 1, 2), (0, 2, 5), (2, 3, 4), (2, 4, 5), (0, 5, 6)]:
            face([p[a], p[b], p[c]], "lake")
    # Add the free-falling water between the two horizontal surfaces, including the impact.
    with group("睡莲 | 出水薄帘与落水涟漪", POND):

        def curtain(i, f):
            return (
                -64.176 + i * 2.352 / 63 + 0.004 * f * sin(2 * i),
                181.601 - 0.281 * f + 0.009 * f * sin(i * 3.8),
                0.192 - 0.515 * f * f + 0.009 * f * sin(i + f * 3),
            )

        for i in range(63):
            for j in range(9):
                u, v = j / 9, (j + 1) / 9
                q(
                    curtain(i, u),
                    curtain(i, v),
                    curtain(i + 1, v),
                    curtain(i + 1, u),
                    plaza.H2 if R() < 0.75 else plaza.FROTH,
                )
                if R() < 0.4:
                    a = curtain(i, u)
                    b = curtain(i, v)
                    tube(a, b, U(0.003, 0.012), plaza.FROTH, 5, 0.004, False)
            x, y, z = curtain(i, 1)
            for j in range(10):
                xx = x + U(-0.051, 0.056)
                yy = y + U(-0.088, 0.127)
                zz = -0.301 + U(0.008, 0.339) ** 2
                tube((xx, yy, zz), (xx, yy - 0.003, zz + 0.026), U(0.008, 0.023), plaza.FROTH, 6, 0.007)
            if i % 6 == 0:
                for j in range(3):
                    ring(
                        x,
                        y,
                        -0.304 + 0.0001 * i,
                        0.137 + j * 0.155 + U(-0.031, 0.041),
                        U(0.008, 0.021),
                        0.001,
                        plaza.H2,
                        pi + U(0.07, 0.87),
                        tau - U(0.15, 0.64),
                        24,
                    )
    plaza.winterpause()
    for j in range(52):
        x = U(-74.4, -70.69)
        y = 182.71 + 0.345 * (x + 73) + U(-1.6, 2.1)
        plant(C(["ROCK_A", "ROCK_B", "ROCK_C"]), x, y, -0.595, U(0.311, 0.824), U(0, tau), POND)
        if R() > 0.4:
            plant("tuft" + str(rng.randrange(3)), x, y, -0.254, U(0.937, 1.887), U(0, tau), POND)
    with group("睡莲 | 水口外的睡莲和浮叶", POND):
        for x, y in [(-68.1, 179.65), (-71.3, 178.61), (-64.8, 177.56), (-67.3, 176.63), (-62.9, 177.31)]:
            for j in range(12):
                a = U(0, tau)
                d = U(0.141, 1.23)
                if hypot(x + d * cos(a) + 63, y + d * sin(a) - 188) < 9.19:
                    continue
                plaza.lotus(x + d * cos(a), y + d * sin(a), U(0.125, 0.276), R() < 0.171)
    plaza.winterpause()
    for i, x, y, a in [(2, -54.84, 165.41, 1.334), (7, -54.147, 165.91, 1.27), (5, -56, 174, -0.814)]:
        plant("ped" + str(i), x, y, 0.303, U(0.941, 1.013), a, POND)


def stone_verge():
    """Recover a fine grass edge; sample on turf only, leaving the stones clear."""
    from mathutils.bvhtree import BVHTree

    stone = get("教学草坪 | 片石小径").data
    tree = BVHTree.FromPolygons(
        [v.co for v in stone.vertices], [tuple(p.vertices) for p in stone.polygons], all_triangles=True
    )
    rng.seed(12985)
    collected = [[] for _ in range(6)]
    # The range of the offset, in metres, follows the edge of the irregular paved surface.
    for _ in range(47000):
        pt = stone.vertices[rng.randrange(len(stone.vertices))].co
        phi = U(0, tau)
        r = U(0.26, 3.68)
        x, y = pt.x + r * cos(phi), pt.y + r * sin(phi)
        if not (40.52 < x < 137.84 and 135.17 < y < 214.71):
            continue
        if tree.ray_cast((x, y, 0.53), (0, 0, -1), 1)[0] is not None:
            continue
        near = tree.find_nearest((x, y, 0.046), 3.55)
        if not near[0] or near[3] < 0.056:
            continue
        f = near[3]
        if f > 1.7 and R() < 0.42:
            continue
        j = C((0, 1, 2, 0, 1, 2, 0, 1, 2, 3, 4, 5))
        s = U(0.777, 1.36) * (0.825 + 0.185 * sin(y * 1.31 + x * 0.46))
        collected[j].append(((x, y, 0.003), (0, 0, U(0, tau)), (s, s, s * U(0.71, 0.996))))
    for j, pts in enumerate(collected):
        key = "grass_" + str(j) if j < 5 else "bristle"
        prototype = get("中轴草坪 | " + key + " ×")
        name = "片石路边 | " + key + " × " + str(len(pts))
        me = D.meshes.new(name)
        coords, angles, scales = zip(*pts)
        me.vertices.add(len(pts))
        me.vertices.foreach_set("co", np.array(coords, "f").ravel())
        for key2, val in [("angles", angles), ("scales", scales)]:
            attr = me.attributes.new(key2, "FLOAT_VECTOR", "POINT")
            attr.data.foreach_set("vector", np.array(val, "f").ravel())
        me.update()
        ob = D.objects.new(name, me)
        collect(GARDEN).objects.link(ob)
        ob.modifiers.new("分布", "NODES").node_group = prototype.modifiers[0].node_group
        ob["来源"] = "分蘖草株 · " + key
        new.append(ob)
    print("VERGE", sum(map(len, collected)), flush=True)


def pond_parterre():
    # The two banks have different elevations. The crescent is on the west only.
    for t in steps(-0.349, 0.476, 6):
        for r in [5.551, 6.039]:
            x = -63 - r * cos(t)
            y = 188 + r * sin(t)
            plant(C(["hedge_bus", "hedge_cam"]), x, y, 0.76, (0.71, 0.786, U(0.525, 0.732)), -t, POND)
            if R() < 0.711:
                plant("BLOOM_" + str(rng.randrange(8)), x + 0.214, y, 0.892, U(0.52, 0.804), t, POND)
    for x, y in [
        (-55.46, 185.169),
        (-54.83, 185.247),
        (-54.17, 185.266),
        (-53.39, 185.53),
        (-54.4, 185.918),
        (-53.72, 186.279),
        (-53.12, 186.082),
        (-53.18, 186.71),
        (-54.094, 186.542),
        (-53.88, 187.46),
        (-53.43, 187.854),
    ]:
        plant(C(["FERN_0", "FERN_1", "FERN_3", "bcam"]), x, y, 0.158, U(0.653, 0.86), U(0, tau), POND)
        plant("BLOOM_" + str(rng.randrange(8)), x - 0.017, y + 0.16, 0.173, U(0.49, 0.878), U(0, tau), POND)


def greens():
    for s in (-1, 1):
        # Long channel has five separate parterres. Leave each crosswalk open.
        for r in range(5):
            cy = 126.075 + r * 17.022
            for a in range(5):
                for k in range(12):
                    x = s * (3.01 + a * 1.163 + U(-0.05, 0.05))
                    y = cy + (k - 5.5) * 1.196 + U(-0.068, 0.068)
                    tag = "hedge_cam" if a < 1 else "hedge_pla"
                    sc = U(0.54, 0.636) if a < 2 else U(0.72, 0.848)
                    plant(tag, x, y, 0.341, (1.282, 1.232, sc), U(-0.04, 0.04), RILL)
            for k in range(3):
                x = s * (6.12 + U(-0.14, 0.14))
                y = cy + (k - 1) * 4.08
                plant(
                    C(("bpla", "bpla", "hedge_pla")),
                    x,
                    y,
                    0.462,
                    (1.48, 1.58, U(0.565, 0.69)),
                    U(0, tau),
                    RILL,
                )
            for k in range(27):
                t = U(0, tau)
                plant(
                    "BLOOM_" + str(C([0, 1, 3, 4, 6])),
                    s * U(2.681, 2.93),
                    cy + U(-6.89, 6.89),
                    0.68,
                    U(0.36, 0.63),
                    t,
                    RILL,
                )
        # Section heights follow the supplied stone terraces.
        for a, b in [(0.201, 0.678), (0.858, 1.313)]:
            for r, z, sp, tg in [
                (54.56, 0.639, 1.0, "hedge_bus"),
                (59.41, 0.78, 1.04, "hedge_pla"),
                (60.91, 1.32, 0.97, "hedge_cam"),
                (62.36, 2.35, 1.04, "hedge_red"),
            ]:
                for t in steps(a + 0.009, b - 0.009, round(r * (b - a) / sp)):
                    th = t + U(-0.001, 0.001)
                    rr = r + U(-0.059, 0.059)
                    x = s * rr * cos(th)
                    y = 269 - rr * sin(th)
                    plant(tg, x, y, z - 0.04, (1.047, 1.18, U(0.558, 0.714)), s * (-th), RILL)
                    if tg == "hedge_pla" and R() > 0.14:
                        plant(
                            "bed2",
                            x - 0.361 * s * cos(th),
                            y + 0.361 * sin(th),
                            z + 0.19,
                            U(0.63, 0.91),
                            U(0, tau),
                            RILL,
                        )
                    if tg == "hedge_red":
                        plant(
                            "bbus",
                            s * 63.6 * cos(th),
                            269 - 63.6 * sin(th),
                            0.35,
                            (1.14, 1.268, 1.14),
                            U(0, tau),
                            RILL,
                        )
        for t in steps(0.187, 0.786, 14):
            r = U(56.87, 59.5)
            x = s * r * cos(t)
            y = 269 + r * sin(t)
            for i in range(3):
                plant(
                    C(["bcam", "bpla", "bbus"]),
                    x + U(-1, 1),
                    y + U(-1, 1),
                    0.407,
                    U(0.45, 1.1),
                    U(0, tau),
                    RILL,
                )
        for t in steps(0.164, 0.753, 5):
            r = 57.981
            plant(
                C(["hol0", "pla0", "cam0"]),
                s * r * cos(t),
                269 + r * sin(t),
                0.361,
                U(0.63, 0.832),
                U(0, tau),
                RILL,
            )
    # West side of the gym: planters, vehicles at marked bays and a pedestrian entrance.
    for i, x in enumerate(
        [338.22, 346.4, 354.08, 362, 370.12, 377.97, 386.11, 394.16, 401.86, 410.19, 418.47, 426.2]
    ):
        plant("pine", x, 404.9, 0.098, U(0.659, 0.88), U(0, tau), GYM)
        for k in range(19):
            plant(
                C(["tuft0", "tuft1", "tuft2"]),
                x + U(-1.21, 1.21),
                404.87 + U(-0.943, 0.943),
                0.11,
                U(0.53, 1.04),
                U(0, tau),
                GYM,
            )
    for x in [338.94, 346.67, 354.36, 365.15, 390.79, 398.155, 405.9, 424.762]:
        plant(
            "sedan" + str(rng.randrange(8)), x, 408.38, 0.145, U(0.883, 0.952), pi + U(-0.016, 0.016), GYM
        )
    for j in range(7):
        if j not in [3, 5]:
            plant(
                "sedan" + str(C([0, 3, 6, 7])),
                316.597,
                427.468 + j * 3.042,
                0.15,
                U(0.862, 0.917),
                pi + U(-0.036, 0.036),
                GYM,
            )
    for x, y in [
        (312.6, 427.9),
        (313.8, 430.2),
        (313.9, 446.2),
        (313.1, 447.45),
        (317, 458.1),
        (316.73, 459.2),
        (318, 477.3),
        (325.69, 447.65),
        (324.76, 449.26),
    ]:
        plant(
            "ped" + str(rng.randrange(10)),
            x,
            y,
            0.159 if x < 319 else 7.298,
            U(0.938, 1.081),
            U(0, tau),
            GYM,
        )
    for j in range(7):
        x = 310.75 + j * 0.786
        plant("ride" + str(rng.randrange(8)), x, 489.38, 0.152, U(0.89, 1.037), U(-0.14, 0.14), GYM)
    state = rng.getstate()
    pond_parterre()
    rng.setstate(state)
    for x, y in [
        (-70.219, 185.956),
        (-71.61, 182.607),
        (-72.216, 182.11),
        (-50.649, 183.231),
        (-51.8, 184.3),
    ]:
        plant(C(["ROCK_A", "ROCK_B", "ROCK_C"]), x, y, -0.574, U(0.317, 0.68), U(0, tau), POND)
    # Flowing arcs just above the lower basin, secondary impact rings and aeration.
    with group("睡莲 | 吐水口与弧形飞珠", POND):
        for i in range(12):
            a = tau * i / 12 + 0.087
            ex, ey = cos(a), sin(a)
            h = U(0.71, 1.11)
            radius = U(1.837, 2.36)

            def jet(f):
                r = 0.517 + (radius - 0.517) * f
                return (-63 + r * ex + 0.033 * f * f, 188 + r * ey, 0.207 + 4 * h * f * (1 - f))

            cyl(*jet(0), 0.035, 0.074, ZINC, 10)
            for j in range(21):
                u = j / 21
                if j <= 11 or R() > 0.27:
                    tube(jet(u), jet(u + U(0.039, 0.053)), U(0.011, 0.023), plaza.FROTH, 7, 0.015, False)
            for j in range(65):
                u = U(0.24, 0.999)
                x, y, z = jet(u)
                xyz = (x + U(-0.078, 0.078) * u, y + U(-0.06, 0.06) * u, z + U(-0.05, 0.054))
                tube(
                    xyz,
                    (xyz[0] + 0.001, xyz[1], xyz[2] + U(0.008, 0.038)),
                    U(0.004, 0.018),
                    plaza.H2,
                    5,
                    0.004,
                    True,
                )
            for j in range(3):
                x, y, z = jet(1)
                ring(
                    x,
                    y,
                    0.194 + 0.0007 * j,
                    0.103 + j * 0.121,
                    0.011,
                    0.002,
                    plaza.H2,
                    a + 0.32 * j,
                    a + 5.83 - 0.33 * j,
                    28,
                )
    plaza.winterpause()
    pond_margin()
    state = rng.getstate()
    pond_stairs()
    rng.setstate(state)
    scatter_all()


def bounce_colour(name, reference, colour, emit, amount, rough=0.61, metal=0):
    material = clone(name, reference, colour, 0.982, rough, metal)
    tree = material.node_tree
    p = tree.nodes.get("Principled BSDF")
    for key, value in [("Emission Color", basecol(emit)), ("Emission Strength", amount)]:
        port = p.inputs[key]
        for old in list(port.links):
            tree.links.remove(old)
        port.default_value = value
    return name


def cycads():
    """Backlit, arching leaflets on the water side of each hedge, as seen from the south."""
    rng.seed(51377)
    prototypes = []
    for variant in range(3):
        with group("中轴 | 羽状叶灌木 %02d" % (variant + 1), RILL):
            cyl(0, 0, -0.075, 0.186, 0.801, "bark", 13, 0.163)
            for i in range(46):
                a = i * 2.39996 + U(-0.158, 0.158)
                p, _ = anglebox(0, 0, a)
                height = 0.521 + i * 0.009 + U(-0.043, 0.036)
                wide = 1.39 - 0.0173 * i + U(-0.137, 0.119)
                rise = U(1.281, 1.577)
                droop = rise + 0.17 - i * 0.027 + U(-0.135, 0.125)

                def mid(f):
                    return p(
                        0.105 + wide * f, 0.054 * sin(f * pi * 1.38), height + rise * f - droop * f * f
                    )

                matkey = "lf_pal" + str(C([0, 0, 1, 2, 2, 3, 4]))
                for k in range(8):
                    tube(
                        mid(k / 8), mid((k + 1) / 8), 0.011 - 0.001 * k, matkey, 5, 0.01 - 0.001 * k, False
                    )
                for k in range(29):
                    for sign in (-1, 1):
                        u = 0.109 + k * 0.03 + U(-0.003, 0.003)
                        w = U(0.127, 0.201) * sin(u * pi) ** 0.43
                        v = sign * w
                        f1 = u + U(0.043, 0.099)
                        f2 = u + U(0.13, 0.161)
                        b = Vector(mid(u))
                        n = Vector(mid(u + 0.0165))
                        delta = Vector((cos(a), sin(a), 0))
                        normal = Vector((-sin(a), cos(a), 0))
                        center = (
                            b.lerp(Vector(mid(f1)), 0.73) + normal * v * 0.57 + Vector((0, 0, w * 0.277))
                        )
                        tip = Vector(mid(f2)) + normal * v + Vector((0, 0, w * U(-0.187, 0.11)))
                        l = center + delta * 0.0125
                        r = center - delta * 0.0125
                        face((b, r, l, n), matkey)
                        face((r, tip, l), matkey)
        prototypes.append(new[-1])
    for i in range(30):
        s = 1 if i < 15 else -1
        r = i % 15 // 3
        ob = prototypes[i % 3]
        if i >= 3:
            ob = ob.copy()
            collect(RILL).objects.link(ob)
            new.append(ob)
        ob.location = (s * 3.67, 126.075 + r * 17.022 + (i % 3 - 1) * 4.54, 0.363)
        ob.rotation_euler.z = U(0, tau)
        sc = U(0.914, 1.153)
        ob.scale = (sc, sc, U(1.026, 1.24))


def gym_details():
    """Stone steps, rail fixings and recessed light bars. No image-based entrance signs."""
    lit = bounce_colour("球馆 · 嵌入灯", "ivory", "F2E6CB", "FFE5BC", 5.88, 0.33)
    panelmat = bounce_colour("球馆 · 顶灯背板", "steel", "4E4944", "ABAA98", 0.07, 0.48, 0.52)
    with group("健盛 | 三跑扶手与支托", GYM):
        for s in (-1, 1):
            x = 326.415 + s * 2.169
            last = None
            for y, z in [(422.064, 0.128), (429.66, 2.51733), (437.26, 4.90667)]:
                first = (x, y - 0.048, z + 1.082)
                end = (x, y + 5.782, z + 3.339)
                start = (x, y - 0.45, z + 1.082)
                if last is not None:
                    tube(last, start, 0.036, ZINC, 12)
                path((start, first, end), 0.036, ZINC, 12)
                for k in range(0, 18, 3):
                    cy = y + 0.145 + 0.34 * k
                    foot = z + 0.13274 * (k + 1)
                    cyl(x, cy, foot - 0.011, 0.066, 0.036, SHADOW, 10)
                    cyl(x, cy, foot + 0.015, 0.0235, 0.978, ZINC, 10)
                    tube((x, cy, foot + 0.978), (x, cy, foot + 1.014), 0.033, ZINC, 8)
                last = end
            tube(last, (x, 443.71, 8.246), 0.036, ZINC, 12)
            cyl(x, 443.71, 7.282, 0.028, 0.963, ZINC, 12)
            cyl(x, 443.71, 7.295, 0.074, 0.034, SHADOW, 12)
    with group("健盛 | 台阶灯槽与平台灯", GYM):
        for s in (-1, 1):
            x = 326.415 + s * 2.363
            for y, z in [(422.064, 0.128), (429.66, 2.51733), (437.26, 4.90667)]:
                for k in (1, 7, 13):
                    cy = y + 0.163 + 0.34 * k
                    foot = z + 0.13274 * (k + 1)
                    box(x, cy, foot + 0.316, 0.106, 0.372, 0.172, panelmat)
                    box(x - 0.053 * s, cy, foot + 0.332, 0.006, 0.314, 0.047, lit)
        for y in [447.14, 453.42, 462.58, 468.86, 476.42, 483.03]:
            for x in [324.75, 332.41]:
                box(x, y, 7.287, 0.26, 0.32, 0.023, panelmat)
                box(x, y, 7.308, 0.194, 0.27, 0.006, lit)
        for y, z in [(419.045, 3.565), (419.045, 3.732)]:
            box(326.416, y - 0.134, z, 0.272, 0.012, 0.034, lit)
        # Small geometric arrow at the centre of the entrance canopy.
        for s in (-1, 1):
            for z in [3.539, 3.706]:
                tube((326.416 + 0.134 * s, 418.901, z), (326.416, 418.902, z + 0.098), 0.016, LIP, 7)


def reading_bays():
    """Shallow display bays behind the existing glazing. Interior placement is illustrative."""
    wood = bounce_colour("阅览 · 橡木", "libash", "946B46", "E4BD94", 0.09)
    wall = bounce_colour("阅览 · 库内背墙", "libash", "92836D", "B4997B", 0.119)
    rear = bounce_colour("阅览 · 柜内阴影", "libash", "292425", "6C4A37", 0.094)
    paper = bounce_colour("阅览 · 纸页", "libash", "D6CEB9", "FFEFD2", 0.148)
    linen = bounce_colour("阅览 · 亚麻", "libash", "BCB7A3", "FBE8D1", 0.199)
    light = bounce_colour("阅览 · 暖白灯带", "ivory", "EBDBC3", "FFE7C4", 5.92, 0.366)
    grey = bounce_colour("阅览 · 磨砂铝", "steel", "534E47", "B8AC9D", 0.06, 0.376, 0.218)
    books = [
        bounce_colour("阅览 · 书脊%02d" % i, "libash", c, c, 0.257)
        for i, c in enumerate(
            [
                "774537",
                "A7ABA2",
                "2B414A",
                "615E57",
                "A56D43",
                "DFC6A0",
                "5D3830",
                "8D967A",
                "473F36",
                "9D906E",
                "3B4C45",
                "384765",
                "C6B8A6",
                "868F91",
                "48352B",
                "AFBBB6",
            ]
        )
    ]
    # Remove only the original blind backing and blocking volume of these bays.
    ob = get("阅览室 | 落地窗")
    me = ob.data
    k = np.empty(len(me.polygons), "i")
    me.polygons.foreach_get("material_index", k)
    names = np.array([a.name for a in me.materials])[k]
    vertices = np.empty((len(me.vertices), 3), "f")
    me.vertices.foreach_get("co", vertices.ravel())
    indices = np.empty(len(me.loops), "i")
    me.loops.foreach_get("vertex_index", indices)
    st = np.empty(len(k), "i")
    me.polygons.foreach_get("loop_start", st)
    x, y, z = vertices[indices].T
    erase = np.zeros(len(k), bool)
    for j in [4, 5, 6, 7]:
        a = (j - 5.5) * 0.074
        u = x * cos(a) - (y - 265) * sin(a)
        v = x * sin(a) + (y - 265) * cos(a) - 79
        mid = j in (5, 6)
        cy = (-3.215 if mid else -3.153) + 0.209
        for key, w, yy, d in [
            ("libash", 2.91, -2.265, 0.5895),
            ("帘后", 2.88 if mid else 2.775, cy, 0.0235),
        ]:
            fit = (abs(u) < w + 0.001) & (abs(v - yy) < d + 0.001)
            select = np.char.startswith(names, key) & np.minimum.reduceat(fit, st)
            assert sum(select) == 30
            erase |= select
    trim_ob(ob, erase)
    for j in [4, 5, 6, 7]:
        a = (j - 5.5) * 0.074
        p, b = anglebox(79 * sin(a), 265 + 79 * cos(a), -a)
        with group("馆内 | 弧面阅览窗 %02d" % (j + 1), STACK):
            for row in range(5):
                z = 20.54 + row * 4.82
                b(0, -2.012, z - 0.006, 5.812, 0.054, 4.762, wall)
                b(0, -2.48, z + 3.948, 5.733, 1.006, 0.158, linen)
                b(0, -2.46, z + 0.042, 5.799, 0.958, 0.13, wood)
                for side in (-1, 1):
                    b(side * 2.65, -2.449, z + 0.133, 0.205, 0.843, 3.923, wall)
                for p0 in [-1.601, 0.01, 1.623]:
                    b(p0, -2.45, z + 3.906, 1.22, 0.204, 0.041, grey)
                    b(p0, -2.451, z + 3.871, 1.155, 0.162, 0.036, light)
                # Changing the spacing breaks the visual repetition across the curved facade.
                side = 1 if (j + row) % 2 else -1
                centers = [-1.925, -0.965, -0.005, 0.955, 1.915]
                if row % 3 == 0:
                    centers = centers[1:] if side == 1 else centers[:-1]
                for i, u in enumerate(centers):
                    h = 0.332 if (i + j + row) % 4 else 0.358
                    n = 6 if (i + j + row) % 5 else 7
                    zz = z + 0.297
                    b(u, -2.067, zz - 0.034, 0.96, 0.047, h * n + 0.093, rear)
                    for sx in [-0.471, 0.471]:
                        b(u + sx, -2.208, zz - 0.046, 0.018, 0.328, h * n + 0.097, wood)
                    for l in range(n + 1):
                        b(u, -2.218, zz + l * h - 0.01, 0.946, 0.344, 0.023, wood)
                    for l in range(n):
                        # Individual book spines are real geometry with a shelf lip and small labels.
                        u0 = u - 0.448 + U(0.004, 0.034)
                        colour = C(books)
                        while u0 < u + 0.39:
                            if R() < 0.05:
                                u0 += U(0.043, 0.122)
                            w = U(0.028, 0.075)
                            ht = U(0.19, h - 0.047)
                            if u0 + w > u + 0.456:
                                break
                            if R() < 0.688:
                                colour = C(books)
                            depth = U(0.161, 0.257)
                            b(
                                u0 + w * 0.5,
                                -2.108 - depth * 0.5,
                                zz + l * h + 0.002,
                                w - 0.002,
                                depth,
                                ht,
                                colour,
                            )
                            if R() < 0.45 and w > 0.034:
                                b(
                                    u0 + w * 0.5,
                                    -2.109 - depth,
                                    zz + l * h + 0.053,
                                    w - 0.008,
                                    0.002,
                                    0.019,
                                    paper,
                                )
                            u0 += w
                    b(u, -2.224, zz + n * h + 0.006, 0.97, 0.36, 0.048, wood)
                # Desk at the window, with lamps, open folios and returned books.
                for t in [-1.268, 1.268]:
                    b(t, -2.748, z + 0.869, 2.49, 0.544, 0.063, wood)
                    for sx in [-1.115, 1.115]:
                        b(t + sx, -2.719, z + 0.165, 0.052, 0.407, 0.704, grey)
                    b(t, -2.66, z + 0.927, 0.28, 0.118, 0.033, grey)
                    b(t, -2.669, z + 0.947, 0.028, 0.032, 0.466, grey)
                    b(t, -2.703, z + 1.381, 0.842, 0.113, 0.038, grey)
                    b(t, -2.701, z + 1.37, 0.815, 0.103, 0.012, light)
                    for sx in [-0.695, 0.617]:
                        if R() < 0.34:
                            continue
                        n = rng.randrange(1, 6)
                        for layer in range(n):
                            u = t + sx + U(-0.031, 0.031)
                            m = C(books)
                            r = U(-0.162, 0.182)
                            b(u, -2.81, z + 0.934 + layer * 0.046, 0.23, 0.288, 0.046, m, r)
                            b(u, -2.814, z + 0.939 + layer * 0.046, 0.235, 0.285, 0.036, paper, r)


def cameras():
    ids = []
    for k, (fr, eye, aim, mm, shift) in reshoot.shots.items():
        name = "定帧 " + reshoot.labels[k] + " F" + str(fr)
        data = D.cameras.new(name)
        ob = D.objects.new(name, data)
        collect("57 · 建筑摄影机位").objects.link(ob)
        data.sensor_width = 36
        data.clip_start = 0.055
        data.clip_end = 12000
        data.display_size = 0.65
        data.lens = mm
        data.shift_y = shift
        ob.location = eye
        ob.rotation_euler = (Vector(aim) - Vector(eye)).to_track_quat("-Z", "Y").to_euler()
        ob["view_id"] = k
        ob["推荐帧"] = fr
        ob["摄影目标"] = list(aim)
        ids.append(reshoot.labels[k] + "    F" + str(fr) + "    " + k)
    note = D.texts["01_单帧机位索引"]
    note.from_string(note.as_string() + "\n\n" + "1.2 追加机位 · reshoot.py\n" + "\n".join(ids) + "\n")
    note.cursor_set(0)


def build(args):
    global payload
    path = Path(D.filepath)
    dest = Path(args.out).resolve() if args.out else None
    if dest and (dest.exists() or dest.suffix.lower() != ".blend"):
        raise ValueError("Choose an unused .blend destination")
    assert S.get("field_revision") == "1.1" and S.frame_end == 5280 and S.render.fps == 60
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() not in PARENT:
            raise ValueError("Use the unmodified v1.1.0 model.")
    data = Path(__file__).with_name("waterside.npz")
    if hashlib.sha256(data.read_bytes()).hexdigest() != PACK:
        raise ValueError("waterside.npz checksum mismatch")
    payload = np.load(data, allow_pickle=False)
    rng.seed(122812)
    materials()
    structures()
    greens()
    reading_bays()
    gym_details()
    cycads()
    stone_verge()
    cameras()
    for o in new:
        o["版本"] = "校园建筑 1.2"
    S["field_revision"] = "1.2"
    S["设定"] = "下沙 · 睡莲池与曲桥、中轴、体育馆、园景和弧窗"
    S["改编来源"] = SOURCE
    doc = D.texts["使用说明"]
    doc.from_string(
        doc.as_string().replace("校园建筑 1.1", "校园建筑 1.2")
        + "\n1.2.0 · 在 1.1.0 原工程上改编《浙理下沙漫游》1.4.0 的选定场景网格。\n"
        "62 睡莲池与曲桥，63 中轴与世纪广场，64 健盛体育馆，65 园路与北庭。\n"
        "66 图书馆弧面部分窗后新建陈设，仅供外景取景，室内布局为示意。\n"
        "材质、植被与灯光在 Blender 中重新配置。学校建筑与绿化按影像近似还原，非实测。\n"
        "原场景作者 wangmiao520，部分新增网格改编自《浙理下沙漫游》1.4.0，均按 CC BY 4.0 署名。\n"
        "https://creativecommons.org/licenses/by/4.0/ · 详见 CREDITS.md。\n"
    )
    doc.cursor_set(0)
    S.frame_set(S.frame_current)
    bpy.context.view_layer.update()
    S.render.filepath = "//renders/campus_"
    print("READY", len(D.objects), len(D.materials), len(D.cameras), len(loaded), len(new), flush=True)
    if dest:
        dest.parent.mkdir(parents=True, exist_ok=True)
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=str(dest), compress=True, relative_remap=False)
    if args.preview:
        reshoot.render(args)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out")
    parser.add_argument("--target")
    parser.add_argument("--preview")
    parser.add_argument("--samples", type=int, default=8)
    parser.add_argument("--width", type=int, default=960)
    parser.add_argument("--final", action="store_true")
    build(parser.parse_args(sys.argv[sys.argv.index("--") + 1 :]))
