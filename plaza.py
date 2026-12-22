"""Curved library façade, central paving, campus axis and lake garden."""

from math import atan2, ceil, cos, hypot, pi, sin, sqrt, tau

import numpy as np
from campus_core import (
    C,
    D,
    R,
    U,
    adjust_points,
    anglebox,
    arc,
    basecol,
    bike_row,
    box,
    clone,
    collect,
    cyl,
    face,
    get,
    glyph,
    group,
    new,
    override,
    patterned,
    person,
    plant,
    poly,
    prism,
    q,
    rail,
    ring,
    select_faces,
    steps,
    stripe,
    tint,
    tube,
)
from mathutils import Vector

CAT = "50 · 世纪广场"
LIB = "50 · 图书馆外立面"
LAKE = "50 · 睡莲池"
AXIS = "50 · 南门与中轴"
DK = "黑金 · 石材嵌条"
WH = "缟白 · 中轴石"
LIM = "浅色 · 花岗岩"
MAT = "广场 · 磨面芝麻灰"
PINK = "图书馆 · 蔷薇花岗岩"
RV = "舞台 · 红色花岗岩"
W = "广场 · 晴水"
SS = "锌灰 · 银边"
AL = "铝板 · 浅雾"
ICE = "骨白 · 金属"
INK = "深青 · 氟碳"


def make():
    patterned(DK, "granite", "241C20", "452D37", 1.63, 0.34, 0.953, 0.086, 0.00141)
    patterned(WH, "tread", "CDB598", "E6D4BD", 1.33, 0.56, 0.828, 0.008, 0.003)
    patterned(LIM, "tread", "A9A093", "B8B1A5", 1.392, 0.54, 0.82, 0.031, 0.0035)
    patterned(MAT, "tread", "AAA8A2", "B0B4B5", 0.415, 0.62, 0.896, 0.017, 0.0045)
    patterned(PINK, "librose", "CDADAB", "E8CDCA", 0.45, 0.556, 0.884, 0.009, 0.002)
    patterned(RV, "librose", "984F51", "BE7472", 1.09, 0.488, 0.93, 0.05, 0.00212)
    patterned("舞台 · 浅红", "librose", "B27068", "CA8780", 1.85, 0.408, 0.907, 0.046, 0.0023)
    patterned("舞台 · 深红", "granite", "682436", "7E3741", 0.91, 0.373, 0.974, 0.111, 0.002)
    patterned("中轴 · 烤漆红", "steel", "970127", "E5293B", 1.385, 0.291, 0.993, 0.251, 0.00033)
    patterned("中轴 · 砂岩片", "tread", "B56F62", "BF8175", 0.6, 0.608, 0.921, 0.003, 0.005)
    for i, cols in enumerate(
        [
            ("BFA08B", "D2BBAB"),
            ("C6AA93", "DCC5B2"),
            ("C8AE9B", "DFC5B2"),
            ("C4A78E", "D0B6A1"),
            ("ABA79B", "BAB8AE"),
        ]
    ):
        patterned("广场 · 拼石%d" % i, "tread", *cols, 0.75, 0.649, 0.85, 0.012, 0.0028)
    tint(W, "aqua", (0.25, 0.472, 0.616))
    patterned("图书馆 · 钛锌瓦", "silver", "60666C", "999B9C", 0.626, 0.444, 0.937, 0.481, 0.00091)
    for i, (a, b) in enumerate(
        [
            ("C9ACA6", "D7B9AE"),
            ("CEB7B1", "DBC1B7"),
            ("CBAFAA", "DEB7B1"),
            ("BDABA4", "D3B6B0"),
            ("BAA49F", "CFB1AB"),
        ]
    ):
        patterned("馆墙 · 石板%d" % i, "libstone", a, b, 1.676, 0.618, 0.715, 0.012, 0.0039)


def privet():
    # Separate material slots keep the darker hedge local to the plaza.
    ref = D.objects["原型 修剪绿篱 · 红花檵木"]
    data = ref.data.copy()
    data.name = "世纪广场 · 紫叶檵木"
    ob = D.objects.new(data.name, data)
    collect(CAT).objects.link(ob)
    ob.hide_viewport = True
    ob.hide_render = True
    ob["版本"] = "校园建筑 1.0"
    new.append(ob)
    for slot in ob.material_slots:
        if not slot.name.startswith("lf_red"):
            continue
        m = clone("冬青 · " + slot.name, slot.name)
        slot.material = m
        nt = m.node_tree
        for n in list(nt.nodes):
            if n.type not in {"DIFFUSE_BSDF", "BSDF_TRANSLUCENT"}:
                continue
            link = n.inputs[0]
            if link.is_linked:
                a = nt.nodes.new("ShaderNodeMixRGB")
                a.blend_type = "MULTIPLY"
                a.location = n.location + Vector((-96, 176))
                a.inputs[0].default_value = 1.0
                a.inputs[2].default_value = (0.264, 1.514, 0.878, 1.0)
                nt.links.new(link.links[0].from_socket, a.inputs[1])
                nt.links.new(a.outputs[0], link)
            else:
                r, g, b, _ = link.default_value
                link.default_value = (r * 0.264, g * 1.514, b * 0.878, 1.0)


def zstu_inlay(cy, stone_z, width=3.01, north=True):
    """Five dark stone inserts only. The spaces between strokes are the original pavement."""
    from campus_core import g
    from mathutils.geometry import tessellate_polygon

    # Local cubic outlines. The insignia faces viewers coming down the library steps.
    # The inner mark is part of the depicted building, see CREDITS.md for rights.
    outlines = [
        [
            (123.55, 108.65),
            (157.5, 82.8, 209.5, 75.35, 244.8, 94.15),
            (277.95, 111.0, 285.75, 146.75, 254.0, 180.35),
            (230.9, 204.19, 187.0, 220.65, 151.6, 220.1),
            (126.45, 220.0, 121.73, 216.5, 132.55, 204.15),
            (201.5, 124.15),
            (203.75, 121.7, 204.4, 121.4, 207.57, 121.4),
            (234.69, 121.4),
            (168.78, 197.15),
            (217.77, 193.06, 258.36, 163.86, 257.05, 135.15),
            (255.44, 95.35, 187.33, 82.94, 135.15, 112.33),
        ],
        [
            (104.25, 127.44),
            (104.96, 130.73, 106.23, 133.22, 107.95, 135.35),
            (92.72, 160.85, 104.79, 185.13, 133.35, 194.15),
            (132.92, 195.07),
            (100.31, 186.88, 85.94, 156.26, 104.25, 127.44),
        ],
        [
            (105.38, 103.54),
            (126.5, 116.47, 157.86, 122.36, 199.18, 121.96),
            (184.65, 137.97),
            (143.8, 136.11, 101.66, 123.55, 105.38, 103.54),
        ],
        [
            (107.16, 120.12),
            (121.69, 133.45, 152.5, 139.98, 180.64, 141.96),
            (167.94, 156.26),
            (134.39, 152.67, 104.91, 138.67, 107.16, 120.12),
        ],
        [
            (111.19, 139.97),
            (124.64, 151.78, 145.7, 156.83, 164.68, 159.43),
            (154.08, 171.73),
            (133.65, 167.37, 110.19, 155.31, 111.19, 139.97),
        ],
    ]
    scale = width / 177.65 * (-1 if north else 1)
    for segments in outlines:
        xy = [segments[0]]
        for cmd in segments[1:]:
            if len(cmd) == 2:
                xy.append(cmd)
                continue
            a, b, c, d = xy[-1], cmd[:2], cmd[2:4], cmd[4:6]
            steps_n = max(6, ceil((hypot(b[0]-a[0], b[1]-a[1]) +
                                   hypot(c[0]-b[0], c[1]-b[1]) +
                                   hypot(d[0]-c[0], d[1]-c[1])) / 2.3))
            for j in range(1, steps_n + 1):
                t = j / steps_n
                s = 1 - t
                xy.append(tuple(s**3*a[k] + 3*s*s*t*b[k] + 3*s*t*t*c[k] + t**3*d[k] for k in range(2)))
        if xy[-1] == xy[0]:
            xy.pop()
        pts = [Vector(((x-185)*scale, (152-y)*scale, 0.0)) for x, y in xy]
        if sum(pts[i-1].cross(p).z for i,p in enumerate(pts)) < 0:
            pts.reverse()
        n = len(pts)
        # Use connected faces and a narrow dressed arris instead of a decal or a white disc.
        inset = []
        for i, p in enumerate(pts):
            a = (p-pts[i-1]).normalized()
            b = (pts[(i+1)%n]-p).normalized()
            m = a + b
            inset.append(p + Vector((-m.y, m.x, 0.0)) * (0.0018/max(0.28, 1+a.dot(b))))
        verts = [(p.x, p.y+cy, z) for row,z in ((pts,stone_z-0.001), (pts,stone_z+0.0009),
                                                (inset,stone_z+0.0025)) for p in row]
        faces = []
        for k, row in ((0,pts),(2*n,inset)):
            tris = tessellate_polygon([row])
            assert len(tris) == n - 2
            for tri in tris:
                a,b,c = tri
                if ((row[b]-row[a]).cross(row[c]-row[a]).z > 0) != bool(k):
                    b,c = c,b
                faces.append((a+k,b+k,c+k))
        for k in (0,n):
            for i in range(n):
                a, b = k+i, k+(i+1)%n
                faces.append((a,b,b+n,a+n))
        g.add([v for p in verts for v in p], [i for f in faces for i in f], [len(f) for f in faces], DK)


def plaza():
    privet()
    old = get("世纪广场 | 同心")
    select_faces(
        old,
        lambda a, b, p, t: (
            ((np.hypot(p[:, 0], p[:, 1] - 269) < 29.983) & np.isin(t, ["slate", "pink", "granite"]))
            | ((t == "steel") & (abs(p[:, 0]) < 29.5) & (abs(p[:, 1] - 271) < 0.15))
        ),
    )
    override(old, {"aqua": W, "plinth": MAT, "porphyry": RV, "pavers": LIM})
    # Fan palms sit on the original grates. Vary trunk height independently of the crown.
    fronds = get("棕榈 · 图书馆扇叶")
    attr = fronds.data.attributes["scales"].data
    for i, a in enumerate(attr):
        x, y, z = a.vector[:]
        a.vector = (x * 1.095, y * 1.095, z * (1.278 + 0.078 * sin(i * 1.976)))
    fronds.data.update()
    # Relocate people who would be below the raised stage and props in the new basins.
    adjust_points(
        lambda k, x, y, z: (
            (np.hypot(x, y - 269) < 49.18) & (z < 0.58)
            if k.startswith(("ped", "seat", "sedan", "ride"))
            else (np.hypot(x, y - 269) < 39.88) & (np.hypot(x, y - 269) > 29.8)
            if k.startswith(("hedge_", "bbus", "bred", "bcam", "bpla"))
            else None
        )
    )
    with group("世纪广场 | 暖彩条石、南侧三角圆徽", CAT):
        rad = 30.249
        cyl(0, 269, 0.106, rad, 0.038, "花岗岩 · 湿面", 180)
        for j in range(-30, 30):
            x = j + 0.5
            xx = x - 0.495
            X = x + 0.495
            if abs(xx) >= rad or abs(X) >= rad:
                continue
            h = min(sqrt(rad**2 - xx**2), sqrt(rad**2 - X**2))
            for v in range(-ceil(h * 0.692), ceil(h * 0.692)):
                y = max(-h, v * 1.45 + 0.006)
                Y = min(h, (v + 1) * 1.45 - 0.006)
                if Y - y < 0.01:
                    continue
                grey = (
                    (j + 2) % 7 < 2
                    and (-9 + ((j + 2) // 7 % 4) * 2 <= v <= 15 + (j // 7 % 2) * 4)
                    and abs(x) > 4
                ) or (-2 <= j < 2 and v >= -3)
                k = 4 if grey else C([1, 1, 2, 1, 2, 3, 0, 2])
                box(x, 269 + (y + Y) / 2, 0.147, 0.99, Y - y, 0.0, "广场 · 拼石%d" % k)
        ring(0, 269, 0.151, 30.011, 0.423, 0.009, "广场 · 拼石1", n=192)
        ring(0, 269, 0.16, 29.831, 0.034, 0.0, "釉黑 · 嵌条", n=180)
        # The three vertices are registered to the front door. Each ring is split into stone courses.
        y0 = 258.415
        r = 13.881
        cyl(0, y0, 0.148, r, 0.006, WH, 160)
        for j in range(-13, 14):
            x = j + 0.5
            if abs(x) > r:
                continue
            half = sqrt(r * r - x * x)
            box(x, y0, 0.155, 0.011, 2 * half, 0.0, "浅色 · 花岗岩")
        for j in range(-10, 11):
            y = j * 1.32
            w = sqrt(r * r - y * y)
            box(0, y0 + y, 0.156, 2 * w, 0.013, 0, "浅色 · 花岗岩")
        ring(0, y0, 0.156, r, 0.332, 0.012, DK, n=180)
        pts = arc(0, y0, r - 0.139, pi / 2, pi / 2 + tau, 3)
        for a, b in zip(pts, pts[1:]):
            stripe(a, b, 0.156, 0.344, DK, 0.011)
        for j in range(6):
            a = pi / 2 + j * pi / 3
            ux, uy = cos(a), sin(a)
            v = arc(0, y0, r / 2 - 0.047, a, a + pi / 3, 28)
            poly([(0, y0)] + v, 0.156, 0.011, ("舞台 · 浅红", "玫红 · 米石2", "舞台 · 浅红")[j % 3])
            L = r - 0.107 if j % 2 == 0 else r * 0.493
            stripe((0, y0), (ux * L, y0 + uy * L), 0.169, 0.305 if j % 2 == 0 else 0.276, DK)
        ring(0, y0, 0.169, r / 2, 0.38, 0.004, DK, n=128)
        cyl(0, y0, 0.171, 3.347, 0.012, "玫红 · 米石2", 96)
        ring(0, y0, 0.181, 3.342, 0.362, 0.003, DK, n=96)
        cyl(0, y0, 0.18, 0.233, 0.006, DK, 24)
        for j in range(18):
            t = tau * j / 18
            if j % 3 == 0:
                continue
            stripe(
                (3.589 * cos(t), y0 + 3.589 * sin(t)),
                (6.756 * cos(t), y0 + 6.756 * sin(t)),
                0.168,
                0.015,
                "舞台 · 深红",
            )
        for s in [-1, 1]:
            a = -pi / 2 + s * 0.209
            p, b = anglebox(0, 269, a + pi / 2)
            b(0, -34.715, 0.105, 4.153, 7.58, 0.109, WH)
            b(0, -34.715, 0.212, 3.696, 7.067, 0.05, "lawn")
            for j in range(24):
                plant(
                    C(["hedge_cam", "hedge_bus"]),
                    *p(U(-1.63, 1.63), U(-37.45, -31.74)),
                    0.249,
                    (0.84, 0.89, 0.299),
                )
            for x in [2, 12.977]:
                X = x * s
                y = 233.449 + (x - 2) * 0.22
                cyl(X, y, 0.119, 0.382, 0.639, "pot", 18, 0.692)
                ring(X, y, 0.718, 0.659, 0.117, 0.124, "pot", n=22)
                cyl(X, y, 0.778, 0.568, 0.04, "soil", 18)
                plant("palms", X, y, 0.786, 0.509)
    with group("世纪广场 | 红石圆台与三向短阶", CAT):
        cy = 281.943
        for z, r, h, k in [
            (0.148, 8.643, 0.133, "舞台 · 深红"),
            (0.28, 8.468, 0.16, RV),
            (0.439, 8.173, 0.16, "舞台 · 浅红"),
            (0.599, 7.943, 0.144, RV),
        ]:
            cyl(0, cy, z, r, h, k, 128)
            ring(0, cy, z + h - 0.022, r - 0.057, 0.158, 0.033, "舞台 · 浅红", n=128)
        for j in range(45):
            a = tau * j / 45
            ring(
                0,
                cy,
                0.743,
                7.221,
                1.271,
                0,
                RV if j % 3 == 0 else "舞台 · 浅红",
                a + 0.001,
                a + tau / 45 - 0.001,
                4,
            )
            stripe(
                (2.313 * cos(a), cy + 2.313 * sin(a)),
                (7.871 * cos(a), cy + 7.871 * sin(a)),
                0.746,
                0.013,
                "舞台 · 深红",
            )
        ring(0, cy, 0.744, 6.67, 0.039, 0.001, "舞台 · 深红", n=96)
        cyl(0, cy, 0.744, 2.018, 0.005, "舞台 · 浅红", 72)
        for r, w in [(1.709, 0.094), (2.117, 0.056)]:
            ring(0, cy, 0.751, r, w, 0, "舞台 · 深红", n=72)
        zstu_inlay(cy, 0.749)
        for x, y in [
            (7.117, 287.3),
            (-9.357, 280.9),
            (2.32, 269.44),
            (-8.47, 269.01),
            (11.3, 259.8),
            (-6.66, 250.51),
            (16.33, 269.442),
            (-19.55, 265.32),
            (-4.02, 246.11),
            (20.81, 272.46),
            (-2.6, 290.858),
            (18.36, 253.161),
            (-18.7, 253.62),
        ]:
            a = U(0, tau)
            person(x, y, 0.157, a)
            if R() < 0.51:
                person(x + 0.888 * cos(a), y + 0.888 * sin(a), 0.154, a + 0.054)
        for s in [-1, 1]:
            for j in [0, 1]:
                x = s * (10.938 + 1.772 * j)
                box(x, 295.825, 0.143, 1.876, 5.11, 0.614, "soil")
                for n in range(13):
                    plant(
                        C(["hedge_bus", "hedge_pla", "hedge_cam"]),
                        x + U(-0.643, 0.643),
                        295.83 + U(-2.331, 2.331),
                        0.693,
                        U(0.523, 0.861),
                    )
                box(x, 293.211, 0.128, 1.883, 0.237, 0.671, RV)
            for j in range(2):
                bike_row(s * (14.161 + j * 7.649), 300.1 + j * 1.731, 9, -s * 0.233)
            bike_row(24.981 * s, 309.124, 16, -s * 0.39)
            for j in range(3):
                person(s * U(14.11, 20.69), U(295.34, 298.81), 0.123)
    with group("世纪广场 | 环形水池、叠水槽与小桥", CAT):
        for j in range(4):
            a, b = [
                (0.141, 0.91),
                (pi - 0.91, pi - 0.141),
                (pi + 0.168, 1.5 * pi - 0.161),
                (1.5 * pi + 0.168, tau - 0.161),
            ][j]
            # Fine raised troughs outside the reflection pool.
            for r, z in ((60.24, 0.861), (62.443, 1.198)):
                ring(0, 269, 0.535, r, 2.18, z - 0.535, "花岗岩 · 湿面", a, b, 58)
                ring(0, 269, z, r, 1.913, 0.022, W, a, b, 58)
                for sign in (-1, 1):
                    ring(0, 269, z - 0.053, r + sign * 1.021, 0.203, 0.194, WH, a, b, 58)
                for t in steps(a + 0.006, b - 0.006, 6):
                    p0 = (r * cos(t), 269 + r * sin(t))
                    box(*p0, z + 0.005, 2.274, 0.169, 0.14, WH, t)
            for t in steps(a + 0.021, b - 0.021, 4):
                x = 61.17 * cos(t)
                y = 269 + 61.17 * sin(t)
                box(x, y, 0.594, 2.962, 1.494, 0.871, LIM, t)
                box(x, y, 1.464, 2.746, 1.338, 0.052, "soil", t)
                for i in range(6):
                    plant(
                        C(["hedge_pla", "hedge_cam"]),
                        x + U(-0.8, 0.8) * cos(t),
                        y + U(-0.79, 0.79) * sin(t),
                        1.477,
                        U(0.48, 0.91),
                    )
            if j >= 2:
                t = (a + b) * 0.5
                p0, b0 = anglebox(0, 269, t)
                b0(59, 0, 0.532, 11.82, 3.21, 0.969, LIM)
                b0(59, 0, 1.488, 12.12, 3.59, 0.104, "libash")
                for n in range(9):
                    for s in [-1, 1]:
                        b0(
                            53.069 + (11.881 if s == 1 else 0) + n * s * 0.383,
                            0,
                            0.12,
                            0.387,
                            3.272,
                            1.357 - 0.149 * n,
                            WH,
                        )
                for v in [-1.44, 1.44]:
                    rail(p0(53.57, v), p0(64.388, v), 1.561, 0.604, SS, 7)
            aa = pi / 2 * j + 0.213
            bb = pi / 2 * (j + 1) - 0.213
            ring(0, 269, 0.638, 38.101, 2.218, 0.071, "soil", aa, bb, 36)
            ring(0, 269, 0.631, 35.922, 0.441, 0.079, "soil", aa, bb, 36)
            for i in range(8):
                rad = 30.946 + i * 1.074
                for k in range(38):
                    t = aa + 0.017 + (bb - aa - 0.034) * k / 37 + U(-0.006, 0.006)
                    r = rad + U(-0.166, 0.166)
                    key = C(["hedge_cam", "hedge_bus", "hedge_bus", "hedge_cam"]) if i < 5 else "plaza_hedge"
                    plant(
                        key,
                        r * cos(t),
                        269 + r * sin(t),
                        0.578,
                        (U(1.116, 1.356), U(1.239, 1.407), U(0.645, 0.871) if i < 5 else U(0.732, 1.014)),
                        t,
                    )
            # Oblique bays, short white corner marks and wheel stops on the ring road.
            for i in range(7):
                t = aa + 0.10 + 0.146 * i
                if sin(t) > 0.713:
                    continue
                r = 42.14
                p, bay = anglebox(r * cos(t), 269 + r * sin(t), t + 0.564)
                for sign in (-1, 1):
                    for tip in (-1, 1):
                        bay(tip * 2.288, sign * 1.53, 0.15, 0.577, 0.064, 0.0, "标线 · 白色")
                        bay(tip * 2.556, sign * 1.368, 0.15, 0.064, 0.355, 0.0, "标线 · 白色")
                bay(-1.82, 0, 0.145, 0.146, 1.606, 0.127, "花岗岩 · 湿面")
                if (i + j * 5) % 5 == 1 or i == 3:
                    continue
                key = C(
                    ["sedan0", "sedan1", "sedan2", "sedan0", "sedan3", "sedan6", "sedan7", "sedan0", "sedan1"]
                )
                plant(
                    key,
                    *p(U(-0.136, 0.136), U(-0.07, 0.07)),
                    0.146,
                    U(0.937, 0.999),
                    t + 0.56 + U(-0.059, 0.059) + (pi if R() < 0.52 else 0),
                )
            for i in range(8):
                t = aa + 0.017 + (bb - aa - 0.034) * i / 7
                if sin(t) > 0.645:
                    continue
                plant("seat", 50.812 * cos(t), 269 + 50.812 * sin(t), 0.122, 0.959, t + pi / 2)


def library():
    stone = "馆墙 · 石板"
    arch = get("图书馆 | 弧面主楼")
    porch = get("图书馆 | 门厅")
    for ob in (arch, porch):
        override(
            ob,
            {
                "librose": stone + "0",
                "libgrey": stone + "3",
                "liblight": stone + "1",
                "liblimestone": stone + "1",
                "libshade": stone + "2",
                "libsoot": stone + "3",
                "libtrim": stone + "3",
                "pink": PINK,
                "lime": stone + "2",
                "porticobronze": "日影 · 棕铜",
                "gold": SS,
                "silkbrass": AL,
                "copper": SS,
                **{"gl" + str(i): "窗格 · gl" + str(i) for i in range(6)},
            },
        )
    select_faces(porch, lambda a, b, p, t: t == "silkface")
    # Main curved volume. A two-bay curtain wall rises through the middle of the reading rooms.
    with group("图书馆 | 通高玻璃中脊、竖梃", LIB):
        for j in range(12):
            a = (j - 5.5) * 0.074
            p, b = anglebox(79 * sin(a), 265 + 79 * cos(a), -a)
            if j in (5, 6):
                b(0, -2.991, 18.65, 5.70, 0.168, 35.72, "玻璃 · 背衬")
                for ix in range(5):
                    x = (ix - 2) * 1.122
                    for iz in range(15):
                        z = 18.24 + 2.41 * iz
                        b(
                            x,
                            -3.092,
                            max(18.65, z),
                            1.116,
                            0.033,
                            min(54.42, z + 2.405) - max(18.65, z),
                            C(["gl2", "gl3", "gl3", "gl3", "gl4", "gl4", "gl6"]),
                        )
                        b(x, -3.119, z + 1.785, 1.118, 0.052, 0.549, "gl2" if iz % 2 == 0 else "gl3")
                for ix in range(6):
                    x = (ix - 2.5) * 1.122
                    b(x, -3.195, 18.65, 0.074, 0.163, 35.76, AL)
                    b(x + 0.028, -3.289, 18.65, 0.019, 0.028, 35.76, ICE)
                for iz in range(15):
                    z = 18.24 + 2.41 * iz
                    for zh in [z + 1.77, z + 2.369]:
                        b(0, -3.18, zh, 5.672, 0.137, 0.077, SS if iz % 2 == 0 else AL)
                for z in steps(20.52, 49.44, 6):
                    b(0, -3.19, z, 5.75, 0.168, 0.135, AL)
            else:
                for n in range(6):
                    z = 20.54 + 4.82 * n
                    b(0, -2.918, z - 0.224, 5.323, 0.316, 0.21, stone + "1")
                    b(0, -3.09, z - 0.021, 5.347, 0.083, 0.067, ICE)
                    b(0, -2.754, z - 0.481, 5.27, 0.478, 0.269, stone + "3")
                    if n < 5:
                        for k in [-1, 0, 1]:
                            x = k * 1.628
                            b(x, -2.246, z + 0.593, 0.068, 0.421, 2.731, SS)
                            b(x, -2.43, z + 0.593, 0.043, 0.069, 2.731, AL)
                for iz in range(27):
                    z = 44.683 + iz * 0.357
                    b(0, -2.672, z, 5.298, 0.584, 0.075, "日影 · 棕铜" if iz % 2 else INK)
                    b(0, -2.976, z + 0.031, 5.308, 0.036, 0.054, SS)
                for i in range(-3, 4):
                    b(i * 0.742, -2.997, 44.61, 0.044, 0.132, 9.674, SS)
            for x in (-1.888, 0.0, 1.888):
                b(x, -3.583, 54.124, 0.28, 1.742, 0.338, stone + "1")
                b(x, -4.381, 54.124, 0.179, 0.218, 0.329, ICE)
                tube(p(x, -2.781, 53.39), p(x, -4.097, 54.157), 0.058, ICE, 7)
            for i, z in enumerate(steps(54.93, 57.632, 5)):
                b(
                    0,
                    -2.975,
                    z,
                    5.667,
                    0.208,
                    0.219 if i < 5 else 0.291,
                    stone + "1" if i < 5 else stone + "2",
                )
            b(0, -3.115, 54.46, 5.686, 0.819, 0.372, stone + "2")
            b(0, -3.45, 54.416, 5.686, 0.158, 0.072, ICE)
        for j in range(13):
            a = (j - 6) * 0.074
            if j == 6:
                continue
            p, b = anglebox(76 * sin(a), 265 + 76 * cos(a), -a)
            z0 = 18.673 if abs(j - 6) < 5 else 0.461
            w = 0.432 if abs(j - 6) != 1 else 0.614
            b(0, 0.125, z0, w, 0.896, 54.388 - z0, stone + "1")
            b(0, -0.283, z0, w - 0.08, 0.176, 54.412 - z0, WH)
            for z in steps(20.52, 49.44, 6):
                b(0, -0.102, z - 0.078, w + 0.093, 0.713, 0.159, stone + "3")
                b(0, -0.274, z + 0.02, w + 0.113, 0.456, 0.083, ICE)
    with group("图书馆 | 门廊锌板屋面、采光窗", LIB):
        top = "图书馆 · 钛锌瓦"
        box(0, 329.424, 18.58, 52.754, 25.992, 0.132, top)
        for n in range(-45, 46):
            x = n * 0.58
            box(x, 329.433, 18.687, 0.039, 25.887, 0.069, AL)
            for y in (319.0, 325.042, 331.1, 337.17):
                box(x + 0.284, y + (n % 2) * 0.933, 18.711, 0.544, 0.021, 0.012, INK)
        for s in [-1, 1]:
            box(s * 26.507, 329.586, 18.499, 0.432, 26.318, 0.322, AL)
            box(s * 26.442, 329.586, 18.813, 0.566, 26.426, 0.078, ICE)
        for x in (-15.82, -11.273, -6.727, 6.727, 11.273, 15.82):
            box(x, 331.466, 18.704, 3.328, 3.417, 0.38, INK)
            box(x, 331.466, 19.082, 3.47, 3.669, 0.094, AL)
            for dx in (-0.816, 0.816):
                box(x + dx, 331.466, 19.173, 1.566, 3.393, 0.055, "gl6")
                box(x + dx, 331.466, 19.217, 1.569, 0.042, 0.064, AL)
        for y, z, d, h, k in [
            (316.51, 18.238, 0.478, 0.432, AL),
            (316.363, 18.284, 0.284, 0.061, SS),
            (316.313, 18.604, 0.473, 0.136, ICE),
            (316.381, 17.369, 0.409, 0.159, SS),
            (316.311, 17.536, 0.312, 0.627, INK),
        ]:
            box(0, y, z, 53.603, d, h, k)
        for x in steps(-26.662, 26.662, 36):
            box(x, 316.127, 17.54, 0.054, 0.14, 0.69, SS)
            box(x, 316.243, 18.316, 0.026, 0.133, 0.286, SS)
    with group("图书馆 | 立体馆名与支架", LIB):
        xs = [-3.794, -2.818, -1.052, 0, 1.052, 2.818, 3.794]
        for x in xs:
            box(x, 317.431, 18.76, 0.095, 0.118, 2.234, INK)
            tube((x, 317.435, 20.917), (x, 319.17, 18.736), 0.048, SS, 8)
            box(x, 317.424, 18.718, 0.28, 0.325, 0.084, SS)
            box(x, 319.154, 18.702, 0.278, 0.291, 0.087, SS)
        for z in (19.349, 20.757):
            box(0, 317.312, z, 7.741, 0.141, 0.114, SS)
        glyph(
            "图书馆", (0, 317.22, 20.033), (1, 0, 0), (0, 0, 1), 2.333, 0.213, "金霞 · 拉丝铜", "日影 · 棕铜"
        )
        for x in [-3.36, -2.08, -0.72, 0.72, 2.08, 3.36]:
            box(x, 316.682, 18.734, 0.4, 0.275, 0.179, INK)
            box(x, 316.675, 18.905, 0.331, 0.136, 0.02, "silklamp")
    # A pair of shady islands outside the covered entry.
    with group("图书馆 | 转角树岛与矮灌", LIB):
        for s in [-1, 1]:
            p, b = anglebox(39 * s, 315.134, 0.247 * s)
            b(0, 0, 0.113, 23.488, 6.131, 0.213, LIM)
            b(0, 0, 0.322, 23.112, 5.884, 0.06, "soil")
            for x in (-8.643, -2.318, 3.991, 8.336):
                plant(
                    C(["cam1", "hol0", "cam0", "pla0"]),
                    *p(x, U(-0.776, 0.881)),
                    0.36,
                    U(0.786, 1.213),
                    cat=LIB,
                )
            for x in steps(-10.46, 10.46, 14):
                for y in (-1.984, 0.0, 1.962):
                    plant(
                        C(["bbus", "bred", "bpla", "bbus", "bcam"]),
                        *p(x + U(-0.26, 0.26), y + U(-0.14, 0.14)),
                        0.36,
                        U(0.721, 1.212),
                        cat=LIB,
                    )


FROTH = "泉水 · 透亮"
H2 = "泉水 · 雾化"
PAD = "睡莲 · 叶"


def watermaterials():
    for k, alpha in ((FROTH, 0.52), (H2, 0.239)):
        m = clone(k, "foam", "D3EBEE", 1, 0.148, 0.066)
        p = m.node_tree.nodes["Principled BSDF"]
        p.inputs["IOR"].default_value = 1.333
        p.inputs["Alpha"].default_value = alpha
        p.inputs["Transmission Weight"].default_value = 0.169
        p.inputs["Emission Color"].default_value = basecol("C5D7EE")
        p.inputs["Emission Strength"].default_value = 0.108
    for i, col in enumerate(["4D6438", "60823E", "386637", "7B8F44", "365A3B", "93984B"]):
        clone(PAD + str(i), "lily", col, 0.746, 0.41, 0.032)
    clone("睡莲 · 粉尖", "bloom", "FADFEB", 0.913, 0.533, 0.0)
    clone("睡莲 · 蕊", "petal", "DEB050", 0.919, 0.593, 0.0)


def jet(x, y, z, h, r, plume=False):
    # Irregular spray filaments with a continuous core and separate droplets on ballistic arcs.
    cyl(x, y, z - 0.022, r * 1.85, 0.085, SS, 12)
    cyl(x, y, z + 0.049, r * 1.284, 0.059, INK, 10)
    dxy = U(0.013, 0.043) * h
    dy = U(-0.012, 0.012) * h

    def pt(f):
        return (x + dxy * f * f, y + dy * f * f, z + h * f)

    for j in range(9):
        t = j / 9
        tube(pt(t), pt(t + 1 / 9), r * (0.72 + t * 0.91), FROTH, 8, r * (0.81 + t * 1.18), False)
    for j in range(17 if plume else 4):
        a = U(0, tau)
        b = U(0.13, 0.362 if plume else 0.207) * h
        dx = b * cos(a)
        ddy = b * sin(a)
        top = h * U(0.752, 1.06)

        def pos(f):
            return (
                x + dxy * (2 * f) + dx * f**1.4,
                y + dy * (2 * f) + ddy * f**1.4,
                z + 4 * top * f * (1 - f),
            )

        for i in range(10 if plume else 5):
            f = i * 0.057
            if R() < 0.92:
                tube(pos(f), pos(f + U(0.046, 0.063)), U(0.19, 0.46) * r, H2, 5, r * 0.268, False)
        for i in range(52 if plume else 16):
            f = U(0.261, 0.998)
            ux, uy, uz = pos(f)
            ux += U(-0.026, 0.026)
            uy += U(-0.026, 0.026)
            uz += U(-0.023, 0.023)
            rad = r * U(0.102, 0.377)
            tube(
                (ux, uy, uz),
                (ux + U(-0.004, 0.004), uy + U(0.0, 0.004), uz + rad * U(1.69, 4.778)),
                rad,
                C([FROTH, H2]),
                4,
                rad * 0.5,
                False,
            )
    for q1 in (0.12, 0.267, 0.412, 0.588):
        ring(
            x,
            y,
            z + 0.011 + r * 0.08,
            q1 * h * 0.44 + 0.052,
            r * 0.463,
            0,
            H2,
            U(0, 0.6),
            U(5.766, 6.323),
            24,
        )


def winterpause():
    o = new[-1]
    for f, b in ((1, False), (2172, False), (2173, True), (2720, True), (2721, False)):
        o.hide_render = b
        o.keyframe_insert(data_path="hide_render", frame=f)
        o.hide_viewport = b
        o.keyframe_insert(data_path="hide_viewport", frame=f)


def lotus(x, y, r, fl):
    z = U(-0.304, -0.293)
    k = PAD + str(C([0, 1, 2, 2, 3, 4, 4, 5]))
    ang = U(0, tau)
    pts = []
    for j in range(23):
        t = ang + j * (tau - 0.335) / 22
        rr = r * U(0.899, 1.063)
        pts.append((x + rr * cos(t), y + rr * 0.876 * sin(t), z + U(-0.006, 0.026) + r * 0.075 * sin(3 * t)))
    for j in range(22):
        face([(x, y, z), pts[j], pts[j + 1]], k)
        if j % 3 == 0:
            end = tuple(a * 0.76 + b * 0.24 for a, b in zip(pts[j], (x, y, z)))
            tube((x, y, z + 0.001), (end[0], end[1], end[2] + 0.001), 0.00116, PAD + "4", 3, 0.00054, False)
    if fl:
        x += r * 0.821
        y -= r * 0.323
        tube((x, y, -0.442), (x, y, z + 0.132), 0.007, "seaweed", 5)
        for j in range(15):
            a = j * 2.4
            p, b = anglebox(x, y, a)
            rr = 0.114 - 0.0032 * j
            zz = z + 0.154 + j * 0.0053
            h0 = z + 0.102
            for sign in (1, -1):
                face(
                    [
                        p(0.006, 0, h0),
                        p(0.623 * rr, 0.029 * sign, zz - 0.038),
                        p(rr, 0, zz),
                        p(0.576 * rr, 0, zz - 0.052),
                    ],
                    "bloom" if j < 6 else "睡莲 · 粉尖",
                )
        cyl(x, y, z + 0.076, 0.033, 0.113, "睡莲 · 蕊", 8, 0.014)


def lake():
    x = -63
    y = 188
    # Recess the old polygonal retaining wall behind the curved steps.
    ground = get("地貌 | 下沙平原与水岸").data
    pts = np.empty(len(ground.vertices) * 3, "f")
    ground.vertices.foreach_get("co", pts)
    vx, vy, vz = pts.reshape(-1, 3).T
    recess = (vx > -72.18) & (vx < -56.9) & (vy > 177.1) & (vy < 184.61) & (vz > -0.21)
    vz[recess] -= 0.59
    ground.vertices.foreach_set("co", pts)
    ground.update()
    adjust_points(
        lambda k, xx, yy, z: np.hypot(xx - x, yy - y) < 7.031 if k in ("bbus", "bcam", "bpla") else None
    )
    override(get("校园湖 | 岸线"), {"plinth": LIM, "lime": WH, "lily": PAD + "1", "seaweed": PAD + "2"})
    with group("睡莲池 | 亲水石阶、圆池和弧形花池", LAKE):
        cyl(x, y, -0.46, 6.19, 0.839, MAT, 104)
        patterned("睡莲池 · 汀步", "tread", "9B9382", "D0C9B4", 1.01, 0.545, 0.676, 0.041, 0.004)
        patterned("睡莲池 · 湿痕", "tread", "5E5744", "998E78", 1.314, 0.339, 0.714, 0.075, 0.004)
        cyl(x, y, -0.638, 9.748, 0.529, "睡莲池 · 湿痕", 124)
        ring(x, y, -0.477, 9.656, 0.29, 0.36, "睡莲池 · 湿痕", n=124)
        for i in range(19):
            plant(
                C(["ROCK_A", "ROCK_B", "ROCK_D"]),
                U(-75.93, -72.08),
                U(179.475, 183.993),
                U(-0.691, -0.334),
                U(0.31, 1.04),
                cat=LAKE,
            )
        ring(x, y, 0.361, 5.074, 2.263, 0.102, LIM, n=124)
        for j in range(46):
            a = tau * j / 46
            ring(x, y, 0.463, 5.058, 2.219, 0.027, C([LIM, MAT, LIM, WH]), a + 0.001, a + tau / 46 - 0.001, 3)
        ring(x, y, 0.428, 3.827, 0.356, 0.221, LIM, n=108)
        ring(x, y, 0.645, 3.814, 0.413, 0.079, WH, n=108)
        ring(x, y, 0.436, 3.611, 0.059, 0.228, "花岗岩 · 湿面", n=108)
        cyl(x, y, 0.382, 3.607, 0.147, INK, 104)
        cyl(x, y, 0.528, 3.609, 0.063, W, 104)
        for i in range(5):
            r = 9.42 - 0.74 * i
            z = -0.1 + 0.132 * i
            ring(x, y, z - 0.01, r, 0.813, 0.046, "睡莲池 · 汀步", pi * 0.831, 2.059 * pi, 65)
            ring(
                x,
                y,
                z - 0.114,
                r + 0.389,
                0.053,
                0.152,
                "睡莲池 · 汀步" if i > 1 else "睡莲池 · 湿痕",
                pi * 0.831,
                2.059 * pi,
                65,
            )
            ring(x, y, z + 0.034, r + 0.345, 0.119, 0.009, LIM, 0.831 * pi, 2.059 * pi, 65)
            for j in range(29):
                a = pi * (0.83 + 1.23 * j / 28)
                stripe(
                    (x + (r - 0.398) * cos(a), y + (r - 0.398) * sin(a)),
                    (x + (r + 0.39) * cos(a), y + (r + 0.39) * sin(a)),
                    z + 0.039,
                    0.014,
                    "花岗岩 · 湿面",
                )
        for a, b in [(pi * 1.799, 1.955 * pi), (0.864 * pi, 1.231 * pi)]:
            ring(x, y, -0.418, 7.78, 3.742, 1.396, "睡莲池 · 汀步", a, b, 19)
            for j in range(15):
                ang0 = a + j * (b - a) / 15
                ang1 = a + (j + 1) * (b - a) / 15
                ring(
                    x,
                    y,
                    0.022,
                    9.669,
                    0.076,
                    1.161,
                    C(["睡莲池 · 汀步", MAT, LIM]),
                    ang0 + 0.0006,
                    ang1 - 0.0006,
                    2,
                )
            ring(x, y, -0.211, 9.684, 0.052, 0.328, "睡莲池 · 湿痕", a, b, 20)
            for r in (6.043, 9.531):
                ring(x, y, 0.964, r, 0.207, 0.251, LIM, a, b, 21)
                ring(x, y, 1.213, r, 0.256, 0.051, WH, a, b, 21)
            ring(x, y, 0.967, 7.77, 3.262, 0.231, "soil", a, b, 21)
            for aa in (a, b):
                stripe(
                    (x + 5.958 * cos(aa), y + 5.958 * sin(aa)),
                    (x + 9.657 * cos(aa), y + 9.657 * sin(aa)),
                    0.392,
                    0.21,
                    LIM,
                    0.878,
                )
            for i in range(27):
                a0 = U(a + 0.038, b - 0.038)
                r = U(6.56, 9.07)
                plant(
                    C(["hedge_cam", "hedge_bus", "hedge_cam"]),
                    x + r * cos(a0),
                    y + r * sin(a0),
                    1.198,
                    U(0.726, 1.111),
                    cat=LAKE,
                )
        for j in range(4):
            box(-63, 194.288 + 0.36 * j, 0.006, 3.866, 0.387, 0.456 - j * 0.115, LIM)
        for i in range(3):
            for s in [-1, 1]:
                plant(
                    "bbus",
                    x + s * (3.261 + i * 0.939),
                    y + 4.091 - (i + 0.111) ** 2 * 0.39,
                    0.178,
                    U(0.697, 0.966),
                    cat=LAKE,
                )
    with group("睡莲池 | 短桥与水面步道", LAKE):

        def center(i):
            t = i / 36
            return (-57.4 + 24.62 * t, 189.4 - 6.3 * t - 5.722 * sin(t * pi))

        def sample(i, h, z):
            a, b = center(i - 0.228)
            A, B = center(i + 0.228)
            theta = atan2(B - b, A - a)
            xi, yi = center(i)
            return (xi - h * sin(theta), yi + h * cos(theta), z)

        for i in range(36):
            z = 0.461 - i * 0.00221
            for u0, v0, l, bh, k in [
                (-1.529, 1.529, z - 0.35, 0.311, LIM),
                (-1.606, -1.428, z - 0.224, 0.327, WH),
                (1.428, 1.606, z - 0.224, 0.327, WH),
                (-1.428, 1.428, z - 0.037, 0.069, C([LIM, MAT, LIM])),
            ]:
                corners = [(i, u0), (i + 1, u0), (i + 1, v0), (i, v0)]
                prism([sample(j, h, l) for j, h in corners], [sample(j, h, l + bh) for j, h in corners], k)
            if i % 4 == 2:
                for h in [-1, 1]:
                    cyl(*sample(i, h, -0.85), 0.132, z + 0.531, "花岗岩 · 湿面", 12)
            q(
                sample(i, -1.438, z + 0.033),
                sample(i + 0.023, -1.438, z + 0.033),
                sample(i + 0.023, 1.438, z + 0.033),
                sample(i, 1.438, z + 0.033),
                "花岗岩 · 湿面",
            )
        for j in range(4):
            box(-32.9 + 0.42 * j, 183.29 + 0.315 * j, 0.023, 3.096, 0.586, 0.381 - 0.096 * j, LIM, -0.899)
        for i in (22, 24):
            person(*sample(i, U(-0.43, 0.43), 0.445), 0.86)
    with group("睡莲池 | 湖心喷泉与水花", LAKE):
        jet(x, y, 0.592, 3.104, 0.074, True)
        for a in [pi * 0.147, pi * 0.766, pi * 1.552]:
            jet(x + 0.965 * cos(a), y + 0.965 * sin(a), 0.592, U(2.09, 2.57), 0.047, True)
    winterpause()
    with group("睡莲池 | 分瓣睡莲与浮叶", LAKE):
        used = []
        for cx, cy, n, dx, dy in [
            (-72.34, 175.68, 144, 5.759, 3.09),
            (-59, 175.28, 71, 4.331, 2.741),
            (-79.87, 181.03, 89, 4.45, 3.229),
            (-51.18, 180, 92, 2.873, 2.151),
            (-62.4, 167, 119, 4.317, 4.885),
            (-79, 161.393, 53, 7.601, 2.785),
            (-38.1, 172.41, 102, 4.951, 2.833),
        ]:
            for _ in range(n):
                a = U(0, tau)
                t = sqrt(R())
                r = U(0.083, 0.232)
                xx = cx + t * dx * cos(a)
                yy = cy + t * dy * sin(a)
                if hypot(xx + 63, yy - 188) < 10.12 or (xx > -54 and yy > 179.1 and xx < -43):
                    continue
                if any((xx - X) ** 2 + (yy - Y) ** 2 < (0.82 * (r + rv)) ** 2 for X, Y, rv in used):
                    continue
                used.append((xx, yy, r))
                lotus(xx, yy, r, R() < 0.115)
        for i in range(7):
            x0 = -74.8 - i * 0.38
            y0 = 188 + sin(i) * 0.5
            plant(C(["ROCK_A", "ROCK_B", "ROCK_D"]), x0, y0, -0.397, U(0.37, 1.08), cat=LAKE)
        for i in range(19):
            x0 = -55.129 + i * 1.108
            y0 = 185.337 + sin(i * 0.436)
            plant(C(["bcam", "bbus", "FERN_0"]), x0, y0, 0.064, U(0.589, 1.136), cat=LAKE)
        for x0, y0, s in ((-42.118, 186.089, 0.777), (-80.741, 192.877, 0.751)):
            plant("willow", x0, y0, 0.067, s, cat=LAKE)


def south():
    RED = "中轴 · 烤漆红"
    clone("中轴 · 字背", "steel", "9C8D80", 0.927, 0.369, 0.389)
    clone("中轴 · 花箱", "wood", "AC5444", 0.527, 0.544, 0.12)
    with group("南门 | 立体 I ♥ 浙理与基座", AXIS):
        y = 24.006
        for w, d, z, h, k in [
            (9.89, 1.125, 0.114, 0.084, SS),
            (9.806, 1.098, 0.195, 0.19, RED),
            (9.714, 0.98, 0.385, 0.256, RED),
            (9.528, 0.941, 0.641, 0.089, RED),
        ]:
            box(0, y, z, w, d, h, k)
        for x in (-3.896, -1.367, 1.328, 3.378):
            box(x, y, 0.722, 0.175 if x < 0 else 1.132, 0.417, 0.175, SS)
            box(x, y, 0.872, 0.259 if x < 0 else 1.214, 0.445, 0.059, WH)
        for x, k in [(-3.889, "I"), (1.294, "浙"), (3.409, "理")]:
            glyph(k, (x, y + 0.148, 1.844), (1, 0, 0), (0, 0, 1), 1.871, 0.336, ICE, "中轴 · 字背")
        for z in (0.907, 2.582):
            box(-3.88, y - 0.046, z, 1.223, 0.371, 0.188, ICE)

        # Twin-lobed mark. The enamel insert sits in a folded white edge.
        def curve(t):
            return (
                1.344 * sin(t) ** 3,
                0.0777 * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)),
            )

        outline = [curve(t) for t in steps(tau, 0, 100)[:-1]]
        for scl, ya, yb, k in [(1.05, 0.184, -0.189, ICE), (0.986, -0.187, -0.226, RED)]:
            pts = [(-1.429 + px * scl, 2.159 + pz * scl) for px, pz in outline]
            p0 = [(x, y + ya, z) for x, z in pts]
            p1 = [(x, y + yb, z) for x, z in pts]
            face(p0[::-1], k)
            face(p1, k)
            for i in range(len(pts)):
                q(p0[i - 1], p0[i], p1[i], p1[i - 1], k)
        for x in steps(-4.446, 4.446, 8):
            box(x, y - 0.375, 0.715, 0.212, 0.168, 0.036, INK)
            box(x, y - 0.375, 0.749, 0.186, 0.139, 0.011, "silklamp")
    with group("南门 | 叠水喷泉与水花", AXIS):
        for i in range(33):
            xx = (i - 16) * 0.452
            jet(xx, 30.1, 0.763, 1.233 + 0.814 * sin((i + 2) * pi / 36) + 0.254 * sin(i * 0.813), 0.0167)
        for s in [-1, 1]:
            for i in range(5):
                jet(s * (5.39 + i * 0.469), 27.51, 0.518, U(0.69, 1.187), 0.021)
    winterpause()
    with group("南门 | 中轴礼仪铺地与花箱", AXIS):
        pathmat = "中轴 · 校园支路"
        patterned(pathmat, "road", "292721", "625C5A", 0.486, 0.749, 0.47, 0.003, 0.0113)

        def yaxis(x):
            return 13.663 + max(0, x - 16) * 0.071 + max(-26, x) * 0.034 - min(0, x + 26) * 0.048

        for x, X in [(-33.41, -26), (-26, 16), (16, 33.4)]:
            for v, w, z, k in [
                (0, 8.473, 0.124, pathmat),
                (0.08, 0.08, 0.129, "yellow"),
                (-4.044, 0.094, 0.126, "paint"),
                (4.059, 0.093, 0.126, "paint"),
                (4.285, 0.293, 0.145, WH),
                (-4.285, 0.293, 0.145, WH),
            ]:
                q(
                    (x, yaxis(x) + v - w / 2, z),
                    (X, yaxis(X) + v - w / 2, z),
                    (X, yaxis(X) + v + w / 2, z),
                    (x, yaxis(x) + v + w / 2, z),
                    k,
                )
        # Interlocking bands of rose stone in the entry plaza
        for xi in range(-16, 16):
            x = xi + 0.5
            for i in range(30):
                yy = -16.811 + 0.804 * i
                rose = (abs(x) < 3.07 and abs(x) > 0.687 and abs(yy + 2.8) < 10.18) or (
                    abs(x) < 9.18 and (abs(yy - 4.0) < 1.11 or abs(yy) < 1.09 or abs(yy + 10.412) < 1.07)
                )
                checker = abs(x) < 10 and (i % 5 == 1 and abs(x) % 3 < 0.711)
                k = (
                    C(["中轴 · 砂岩片", RV, "舞台 · 浅红"])
                    if rose and not checker
                    else C([LIM, LIM, MAT, LIM, MAT, LIM, LIM, LIM])
                )
                box(x, yy, 0.108, 0.988, 0.796, 0.009, k)
        for side in [-1, 1]:
            for i in range(8):
                x = side * (1.882 + 3.61 * i if i < 5 else 16.47)
                y = yaxis(x) - 5.267 if i < 5 else yaxis(x) - 5.267 - 3.855 * (i - 4)
                p, b = anglebox(x, y, 0 if i < 5 else pi / 2)
                for s in [-1, 1]:
                    for d in [-1, 1]:
                        b(0.534 * s, 0.275 * d, 0.118, 0.076, 0.077, 0.65, INK)
                b(0, 0, 0.15, 1.166, 0.616, 0.451, "soil")
                for z in steps(0.22, 0.597, 4):
                    b(0, 0, z, 1.235, 0.674, 0.081, "中轴 · 花箱")
                b(0, 0, 0.635, 1.277, 0.69, 0.046, "日影 · 棕铜")
                b(0, 0, 0.679, 1.168, 0.576, 0.019, "soil")
                plant(
                    C(["bed0", "bed1", "bed2"]),
                    *p(0.0, 0.0),
                    0.689,
                    (0.951, 0.462, 0.767),
                    0 if i < 5 else pi / 2,
                    cat=AXIS,
                )
        for s in [-1, 1]:
            for j in range(4):
                box(s * (4.973 + 5.97 * j), 22.343, 0.116, 5.599, 0.029, 0.008, SS)
                box(s * (4.973 + 5.97 * j), 21.22, 0.112, 5.599, 0.021, 0.007, "花岗岩 · 湿面")
            for i in range(15):
                xx = s * (i + 0.5)
                box(xx, 23.889, 0.106, 0.992, 6.51, 0, LIM)
        for x, y in [(17.01, 24.1), (17.98, 24.34), (-15.21, 22.884), (-19.66, 25.331)]:
            person(x, y, 0.123)


def build():
    make()
    plaza()
    library()
    watermaterials()
    lake()
    south()
