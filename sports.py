"""East stands, running tracks, weather shelters, playable courts and equipment."""

import json
from math import atan2, ceil, cos, dist, pi, sin, tau

import numpy as np
from campus_core import (
    C,
    R,
    U,
    adjust_points,
    anglebox,
    arc,
    bike_row,
    box,
    cyl,
    face,
    get,
    glyph,
    grille,
    group,
    here,
    mat,
    override,
    patterned,
    person,
    plant,
    prism,
    q,
    rail,
    ring,
    select_faces,
    steps,
    tint,
    tube,
)
from mathutils import Vector

BOWL = "51 · 万人体育场"
FIELD = "52 · 风雨球场与露天球场"
SIL = "锌灰 · 银边"
ICE = "骨白 · 金属"
COAT = "深青 · 氟碳"
GRN = "场地 · 丙烯酸绿"
BLU = "场地 · 群青"
ORG = "场地 · 栗红"
MINT = "球架 · 海绿"
L = "标线 · 白色"
BRK = "陶红 · 细缝面砖"


def paints():
    for name, a, b in [
        ("东座 · 霁蓝", "153051", "225B81"),
        ("东座 · 蓝灰", "214763", "326485"),
        ("东座 · 乳白", "DBD1BD", "FEF8DF"),
        ("东座 · 旧白", "CCBFA9", "F4EACD"),
        ("弯道 · 松青", "215162", "447387"),
        ("弯道 · 旧青", "1E475A", "335E73"),
    ]:
        patterned(name, "万人体育场 · seatblue", a, b, 0.72, 0.42, 0.988, 0, 0.0009)
    for name, a, b in [
        (GRN, "2E6F59", "53A36D"),
        (BLU, "203469", "4265A3"),
        (ORG, "914135", "B55642"),
        (MINT, "148061", "59BD92"),
        ("球场 · 膜顶", "C7C9D1", "F3F3EE"),
        ("球场 · 收口", "A8B2B4", "CFD4D2"),
    ]:
        if name.startswith("场地"):
            patterned(name, "court", a, b, 0.55, 0.72, 0.97, 0.0, 0.002)
        elif name.startswith("球架"):
            patterned(name, "steel", a, b, 0.53, 0.42, 0.97, 0.16, 0.001)
        else:
            patterned(name, "silver", a, b, 0.12, 0.58, 0.993, 0.015, 0.001)
    tint("田径 · 顺茬", "field", (0.58, 0.994, 0.72))
    tint("田径 · 逆茬", "fieldA", (0.556, 1.06, 0.796))
    tint("田径 · 北场", "field", (0.44, 0.731, 0.66))
    tint("田径 · 北场浅", "fieldA", (0.699, 1.342, 0.888))


def seating():
    bank = get("万人体育场 | 彩色环形看台")

    def take(a, b, p, t):
        x, y, z = p.T
        return (x > 445.4) & (abs(y - 154) < 42.183) & ((a[:, 2] >= 3.63) | ((x > 452.96) & (z > 0.0)))

    select_faces(bank, take)
    override(bank, {"terra": BRK, "warmbrick": "浅砖 · 教学立面"})

    def arcs(a, b, p, t):
        x, y, z = p.T
        sel = (
            (x > 370)
            & (np.char.startswith(t, "万人体育场 · seat"))
            & ((x > 408) | (np.char.find(t, "red") >= 0))
        )
        return {
            "弯道 · 松青": sel & (~np.char.endswith(t, "f")),
            "弯道 · 旧青": sel & np.char.endswith(t, "f"),
        }

    select_faces(bank, arcs)
    # The east light racks belong behind the last row.
    poles = get("万人体育场 | 东西高杆灯组").data
    vs = np.empty(3 * len(poles.vertices), "f")
    poles.vertices.foreach_get("co", vs)
    vs = vs.reshape(-1, 3)
    vs[vs[:, 0] > 400, 0] += 5.55
    poles.vertices.foreach_set("co", vs.ravel())
    poles.update()
    adjust_points(lambda key, x, y, z: (x > 445.5) & (x < 460.5) & (abs(y - 154) < 43.4))
    letters = json.loads((here / "seats.json").read_text("utf8"))
    # The first character is at the north end. Each dot is an independent chair.
    rows = 17
    pitch = 0.674
    start = 446.71
    height = 3.95
    rise = 0.355
    dy = 28.13

    def chair(x, y, z, col):
        box(x + 0.035, y, z + 0.002, 0.183, 0.218, 0.244, "charcoal")
        p = [
            (x - 0.21, y + 0.145),
            (x - 0.21, y - 0.145),
            (x - 0.157, y - 0.223),
            (x + 0.165, y - 0.223),
            (x + 0.22, y - 0.16),
            (x + 0.22, y + 0.16),
            (x + 0.165, y + 0.223),
            (x - 0.157, y + 0.223),
        ]
        a = [(xx, yy, z + 0.213) for xx, yy in p]
        b = [(xx, yy, z + 0.285 + 0.03 * abs(yy - y) / 0.223) for xx, yy in p]
        face(b, col)
        for i in range(8):
            q(a[i - 1], a[i], b[i], b[i - 1], col)
        prism(
            [
                (x + 0.13, y - 0.212, z + 0.255),
                (x + 0.212, y - 0.212, z + 0.255),
                (x + 0.212, y + 0.212, z + 0.255),
                (x + 0.13, y + 0.212, z + 0.255),
            ],
            [
                (x + 0.201, y - 0.203, z + 0.58),
                (x + 0.273, y - 0.203, z + 0.58),
                (x + 0.273, y + 0.203, z + 0.58),
                (x + 0.201, y + 0.203, z + 0.58),
            ],
            col,
        )

    def f(k):
        return start + k * pitch, height + k * rise

    back = start + rows * pitch
    top = height + (rows - 1) * rise
    with group("东看台 | 后场、分缝、楼梯与栏杆", BOWL):
        box(455.3, 154, 0.065, 5.69, 84.38, 3.785, "陶红 · 转角阴面")
        box((back + 452) / 2, 154, 3.62, back - 451.97, 84.37, 0.24, "plinth")
        box(446.155, 154, 3.809, 1.21, 84.39, 0.141, "教学楼 · 浅石带")
        for k in range(rows):
            x, z = f(k)
            box(x + pitch / 2, 154, 3.82, pitch, 84.36, z - 3.82, "plinth")
            box(x + 0.033, 154, z - 0.04, 0.077, 84.37, 0.041, "教学楼 · 浅石带")
        for i in range(4):
            yc = 154 + (i - 1.5) * dy
            cen = yc if i in (1, 2) else yc + (1.03 if i == 0 else -1.03)
            wid = 4.19 if i in (1, 2) else 2.06
            for k in range(1, rows):
                x, z = f(k)
                box(x - pitch * 0.25, cen, z - rise, pitch * 0.5, wid, rise * 0.5, "libash")
                for a in [0, 1]:
                    box(
                        x + 0.015 - a * 0.5 * pitch,
                        cen,
                        z + 0.008 - a * 0.5 * rise,
                        0.038,
                        wid - 0.11,
                        0.0,
                        "ivory",
                    )
            for side in [-1, 1]:
                y = cen + side * (wid / 2 - 0.084)
                for n in range(0, rows, 2):
                    x, z = f(n)
                    cyl(x + 0.21, y, z, 0.041, 1.0, SIL, 7)
                for h in (0.54, 0.99):
                    tube(
                        (start + 0.21, y, height + h),
                        (back - 0.46, y, top + h),
                        0.038 if h > 0.8 else 0.022,
                        ICE,
                        7,
                    )
                if i in (1, 2):
                    box(back - 0.873, y - side * 0.86, top, 2.14, 1.82, 0.32, "liblight")
                x = start + 0.3
            if i in (1, 2):
                box(back + 0.03, cen, top, 1.23, 3.84, 2.11, "浅砖 · 教学立面")
                box(back - 0.619, cen, top + 0.02, 0.11, 3.28, 1.95, "deep")
                box(back, cen, top + 2.1, 1.78, 4.28, 0.18, "liblight")
                box(back - 0.711, cen, top + 1.65, 0.12, 0.68, 0.29, "green")
                glyph("出口", (back - 0.78, cen, top + 1.796), (0, -1, 0), (0, 0, 1), 0.189, 0.012, "ivory")
        box(back + 0.353, 154, 0.15, 0.718, 84.37, top + 0.73, BRK)
        box(back + 0.34, 154, top + 0.88, 0.879, 84.38, 0.144, "liblight")
        for yy in steps(112.1, 195.9, 16):
            box(back + 0.784, yy, 0, 0.37, 0.49, top + 0.87, BRK)
        for y in [111.856, 196.144]:
            for k in range(rows):
                x, z = f(k)
                box(x + pitch / 2, y, 3.815, pitch, 0.2, z - 3.25, "浅砖 · 教学立面")
                box(x + pitch / 2, y, z + 0.56, pitch, 0.32, 0.12, "教学楼 · 浅石带")
        for i in range(3):
            yy = 154 + dy * (i - 1)
            rail((445.645, yy - 13.83), (445.645, yy + 13.83), 3.92, 0.87, ICE, 14)
            for j in range(12):
                y = yy + (j - 5.5) * 2.32
                box(445.59, y, 3.605, 0.11, 2.30, 0.105, "libsoot")
                box(back + 0.743, y, 1.16, 0.08, 1.62, 1.57, C(["gl0", "gl1", "gl2"]))
                box(back + 0.84, y, 1.16, 0.079, 0.056, 1.57, "steel")
                box(back + 0.83, y, 2.74, 0.41, 1.94, 0.095, "liblight")
        rail((back + 0.4, 112), (back + 0.4, 196), top + 0.99, 0.42, ICE, 38)
    count = 0
    for i, pair in enumerate(("浙江", "理工", "大学")):
        yc = 154 + (1 - i) * dy
        with group("东看台 | " + pair + " · 蓝白单椅", BOWL):
            for row in range(rows):
                x, z = f(rows - 1 - row)
                dots = ".." + letters[pair[0]][row] + ".." + letters[pair[1]][row] + ".."
                for j, dot in enumerate(dots):
                    key = (
                        ("东座 · 霁蓝" if R() > 0.21 else "东座 · 蓝灰")
                        if dot == "#"
                        else ("东座 · 乳白" if R() > 0.26 else "东座 · 旧白")
                    )
                    chair(x + 0.317, yc - (j - 23.5) * 0.491, z, key)
                    count += 1
    print("East seats:", count)
    with group("西看台 | 斜腹杆与天沟", BOWL):
        for j, y in enumerate(steps(106.38, 201.62, 12)):
            a = (328.08, y, 24.47)
            b = (344.18, y, 19.49)
            d = (328.08, y, 19.48)
            for p1, p2, h in [(a, b, 0.095), (a, d, 0.116), (b, d, 0.096), (a, (323.11, y, 19.6), 0.077)]:
                tube(p1, p2, h, ICE, 9)
            for k in range(8):
                lo = (328.07 + k * 1.955, y, 19.56)
                mn = (329.05 + k * 1.955, y, 24.1 - 0.601 * k)
                hi = (330.02 + k * 1.955, y, 19.56)
                tube(lo, mn, 0.063, ICE, 6)
                tube(mn, hi, 0.063, ICE, 6)
        box(344.354, 154, 19.15, 0.28, 97.43, 0.41, ICE)
        for j in range(12):
            y = 109.9 + j * 7.96
            box(344.51, y, 19.22, 0.053, 7.93, 0.21, "锌灰 · 银边")
    for pre in ["万人体育场 | 八道", "北田径场 | 八道"]:
        override(
            get(pre),
            {"field": "田径 · 顺茬", "fieldA": "田径 · 逆茬"}
            if pre.startswith("万")
            else {"field": "田径 · 北场", "fieldA": "田径 · 北场浅"},
        )


def fence(p0, p1, z=0.29, H=4.3, mesh=0.24, mat="green", poles=True):
    w = dist(p0, p1)
    p, b = anglebox(*p0, atan2(p1[1] - p0[1], p1[0] - p0[0]))
    if poles:
        for t in steps(0, w, ceil(w / 2.91)):
            cyl(*p(t, 0), z, 0.055, H, mat, 7)
        for s in [0, 0.49, 1]:
            b(0.5 * w, 0, z + s * H, w, 0.052, 0.041, mat)
    for i in steps(0, w, ceil(w / mesh)):
        b(i, 0, z, 0.012, 0.012, H, mat)
    for i in steps(z, z + H, ceil(H / mesh)):
        b(w / 2, 0, i, w, 0.011, 0.011, mat)


def goal(x, y, angle, w=3, h=1.72, z=0.213):
    p, b = anglebox(x, y, angle)
    for a in (-w / 2, w / 2):
        cyl(*p(a, 0), z, 0.046, h, ICE, 8)
        tube(p(a, 0, z + h), p(a, 1.03, z + 0.05), 0.035, ICE, 7)
        tube(p(a, 0, z + 0.04), p(a, 1.03, z + 0.04), 0.035, ICE, 7)
    for v, H in [(0, z + h), (1.03, z + 0.042)]:
        tube(p(-w / 2, v, H), p(w / 2, v, H), 0.047, ICE, 8)
    for a in steps(-w / 2, w / 2, 22):
        tube(p(a, 0, z + h), p(a, 1.03, z + 0.042), 0.007, ICE, 4)
    for i in range(1, 11):
        t = i / 11
        tube(p(-w / 2, 1.03 * t, z + h * (1 - t)), p(w / 2, 1.03 * t, z + h * (1 - t)), 0.007, ICE, 4)


def athletics():
    with group("北田径场 | 训练门与小场划线", FIELD):
        for s in [-1, 1]:
            for t in [-1, 1]:
                goal(491.5 + t * 21.8, 406 + s * 3.18, 0 if s < 0 else pi)
                goal(491.5 + t * 21.8, 406 + s * 53.36, pi if s < 0 else 0)
                y = 406 + t * 27.25
                goal(491.5 + s * 34.62, y, -s * pi / 2, 5.1, 2.11)
                for k in [-1, 1]:
                    box(491.5 + s * 28.44, y + 10.15 * k, 0.222, 11.05, 0.077, 0, "sand")
                box(491.5 + s * 22.93, y, 0.223, 0.08, 20.39, 0, "sand")
                ring(
                    491.5 + s * 26.35,
                    y,
                    0.224,
                    6.8,
                    0.078,
                    0,
                    "sand",
                    (0 if s < 0 else pi) - 1.03,
                    (0 if s < 0 else pi) + 1.03,
                    22,
                )
            y = 406 + s * 52.5
            for j in range(39):
                x = 491.5 + (j - 19) * 0.19
                tube((x, y, 2.678), (x, y + s * 2.38, 0.211), 0.0095, ICE, 4)
            for j in range(13):
                t = (j + 1) / 14
                tube(
                    (487.84, y + s * 2.38 * t, 2.67 - t * 2.48),
                    (495.16, y + s * 2.38 * t, 2.67 - t * 2.48),
                    0.0095,
                    ICE,
                    4,
                )
        for s in [-1, 1]:
            fence((491.5 + s * 47.64, 355), (491.5 + s * 47.64, 458), 0.16, 4.15, 0.35)
        for y in [355, 373, 392, 411, 430, 449]:
            for s in (-1, 1):
                x = 491.5 + s * 47.82
                box(x, y, 0.12, 0.45, 0.53, 1.55, "slate")
                box(x, y, 1.67, 0.68, 0.72, 0.22, "plinth")
                cyl(x, y, 1.85, 0.121, 8.3, "steel", 9, 0.077)
                box(x, y, 9.94, 0.32, 2.1, 0.55, "steel")
                box(x - s * 0.19, y, 10, 0.06, 2.01, 0.41, "lamp")
    with group("万人体育场 | 投掷防护网与起跳垫", BOWL):
        pts = arc(411, 210, 6.008, 0, 1.6 * pi, 7)
        for i in range(7):
            fence(pts[i], pts[i + 1], 0.431, 7.485, 0.181, "cap", False)
        cyl(411, 210, 0.41, 1.31, 0.024, "plinth", 40)
        for j in range(4):
            box(370.42 + j * 1.71, 210.3, 0.389, 1.685, 2.03, 0.57, BLU)
        box(373, 210.3, 0.957, 6.87, 2.08, 0.123, "lineblue")
        for s in (-1, 1):
            cyl(373 + s * 3.52, 209.26, 0.39, 0.036, 2.21, "steel")
        box(373, 209.26, 2.58, 7.06, 0.03, 0.037, "vermilion")


def court(x, y, sport="basket", inside=False):
    z = 0.265
    dx, dy = {"basket": (7.5, 14), "tennis": (5.49, 11.885), "volley": (4.5, 9)}[sport]
    box(x, y, z, dx * 2, dy * 2, 0.0, BLU if not inside or sport == "basket" else GRN)
    if sport == "basket":
        cyl(x, y, z + 0.002, 1.807, 0.003, GRN, 40)
        ring(x, y, z + 0.007, 1.82, 0.075, 0.0, L, n=40)
    for s in (-1, 1):
        box(x, y + dy * s, z + 0.009, dx * 2 + 0.07, 0.072, 0, L)
        box(x + s * dx, y, z + 0.009, 0.072, dy * 2, 0, L)
    if sport != "tennis":
        box(x, y, z + 0.01, dx * 2, 0.071, 0, L)
    for s in (-1, 1):
        if sport == "basket":
            h = dy - 5.72
            box(x, y + (dy - 2.86) * s, z + 0.001, 4.92, 5.72, 0, GRN)
            box(x, y + h * s, z + 0.008, 4.93, 0.065, 0, L)
            ring(x, y + s * h, z + 0.01, 1.79, 0.065, 0, L, n=42)
            ring(
                x,
                y + s * (dy - 1.6),
                z + 0.009,
                6.72,
                0.071,
                0,
                L,
                pi + (s - 1) * pi * 0.5,
                2 * pi + (s - 1) * pi * 0.5,
                n=49,
            )
            for k in [-1, 1]:
                box(x + k * 2.46, y + (dy - 2.86) * s, z + 0.007, 0.071, 5.71, 0, L)
                box(x + k * 6.72, y + (dy - 0.8) * s, z + 0.009, 0.071, 1.6, 0, L)
            # Stanchion, padding, braces, glass, markings, net.
            box(x, y + s * 15.4, z, 1.19, 1.82, 0.62, MINT)
            for k in (-1, 1):
                box(x + 0.43 * k, y + s * 15.45, z - 0.013, 0.13, 1.97, 0.176, "green")
                tube(
                    (x + 0.37 * k, y + s * 15.62, z + 0.33),
                    (x + 0.19 * k, y + s * 14.87, 4.13),
                    0.122,
                    MINT,
                    7,
                )
                tube((x + 0.19 * k, y + s * 14.88, 4.04), (x + 0.38 * k, y + s * 12.88, 3.81), 0.088, MINT, 7)
                tube((x + 0.27 * k, y + s * 15.09, 3.12), (x + 0.35 * k, y + s * 12.88, 3.82), 0.06, MINT, 7)
                box(x + 0.897 * k, y + s * 12.77, 3.18, 0.065, 0.117, 1.09, ICE)
                box(x + 0.274 * k, y + s * 12.69, 3.34, 0.052, 0.043, 0.43, ICE)
                for off in [0, 1]:
                    box(
                        x,
                        y + s * (12.778 - 0.079 * off),
                        3.716 + (1 - 0.61 * off) * 0.523 * k,
                        1.84 - off * 1.27,
                        0.117 - 0.07 * off,
                        0.065,
                        ICE,
                    )
            box(x, y + s * 15.02, 0.35, 0.59, 0.46, 1.75, MINT)
            box(x, y + s * 12.77, 3.205, 1.79, 0.064, 1.033, "carglass")
            box(x, y + s * 12.617, 3.31, 0.204, 0.27, 0.067, "vermilion")
            ring(x, y + s * 12.411, 3.32, 0.231, 0.037, 0.031, "vermilion", n=21)
            for t in steps(0, tau, 11)[:-1]:
                for a in [-1, 1]:
                    tube(
                        (x + 0.224 * cos(t), y + s * 12.411 + 0.224 * sin(t), 3.32),
                        (x + 0.153 * cos(t + a * 0.7), y + s * 12.411 + 0.153 * sin(t + a * 0.7), 2.98),
                        0.0058,
                        L,
                        4,
                    )
        elif sport == "tennis":
            box(x + 4.122 * s, y, z + 0.01, 0.069, 2 * dy, 0, L)
            box(x, y + s * 6.4, z + 0.009, 8.267, 0.069, 0, L)
            box(x, y + s * (dy - 0.14), z + 0.01, 0.07, 0.27, 0, L)
        else:
            box(x, y + s * 3, z + 0.01, 9, 0.07, 0, L)
    if sport != "basket":
        if sport == "tennis":
            box(x, y, z + 0.01, 0.068, 12.8, 0, L)
        h = 1.018 if sport == "tennis" else 2.38
        r = 6.298 if sport == "tennis" else 5.32
        for s in [-1, 1]:
            cyl(x + r * s, y, z, 0.055, h + 0.145, MINT, 8)
        fence((x - r, y), (x + r, y), z + h - 0.944, 0.94, 0.124, "slate", False)
        box(x, y, z + h - 0.038, r * 2, 0.048, 0.072, ICE)


def covered(title, x0, x1, y0, y1, n=4, sport="basket"):
    # Welded recurrent arches. Slight sag between fabric restraint lines.
    w = (x1 - x0) / n
    d = y1 - y0
    yc = (y0 + y1) * 0.5
    h = 11.36 if sport == "basket" else 10.3
    ni = round(d / 2.46)
    du = w / 32
    dv = d / (ni * 5)
    MR = "球场 · 膜顶"
    MS = "球场 · 收口"
    X = (x0 + x1) * 0.5
    with group(title + " | 地面与器械", FIELD):
        box(X, yc, 0.182, x1 - x0 + 0.26, d + 0.26, 0.074, ORG)
        for i in range(n):
            x = x0 + (i + 0.5) * w
            court(x, yc, sport, True)
            for s in [-1, 1]:
                for j in (-3, 0, 3):
                    box(x + w * 0.426 * s, yc + j, 0.261, 0.57, 2.8, 0.13, "slate")
                    box(x + w * 0.426 * s, yc + j, 0.38, 0.58, 2.87, 0.223, ICE)
                    for dy in [-0.89, 0.87]:
                        box(x + w * 0.431 * s, yc + j + dy, 0.31, 0.226, 0.126, 0.49, SIL)
                for y in [y0 + 0.42, y1 - 0.42]:
                    box(x + w * 0.331 * s, y, 0.254, 0.14, 0.14, 4.82, COAT)
            for j in range(4 if i % 2 == 0 else 7):
                person(x + U(-4.6, 4.6), yc + U(-6, 6), 0.271)
    with group(title + " | 四跨膜顶与收边", FIELD):
        for i in range(n):
            x = x0 + w * i

            def crown(u, v, t=0):
                return (
                    x + u,
                    y0 + v,
                    h
                    + 1.57 * (1 - ((u / w - 0.5) * 2) ** 2)
                    - 0.093 * sin(pi * ni * v / d) ** 2 * sin(pi * u / w) ** 0.52
                    + t,
                )

            for j in range(32):
                u0 = j * du
                u1 = u0 + du
                for k in range(ni * 5):
                    v = k * dv
                    q(crown(u0, v), crown(u1, v), crown(u1, v + dv), crown(u0, v + dv), MR)
                for v in (0, d):
                    a, b = crown(u0, v), crown(u1, v)
                    q((a[0], a[1], h - 2.18), (b[0], b[1], h - 2.18), b, a, MS)
                    tube(a, b, 0.063, ICE, 7, cap=False)
                    if j % 4 == 0:
                        cyl(a[0], a[1], h - 2.24, 0.037, a[2] - h + 2.25, SIL, 6)
                if j % 8 == 0 and j:
                    tube(crown(u0, 0, 0.014), crown(u0, d, 0.014), 0.017, ICE, 6)
            for k in range(ni + 1):
                v = d * k / ni
                for j in range(16):
                    a = crown(2 * j * du, v, -0.091)
                    b = crown((2 * j + 2) * du, v, -0.091)
                    c = crown(2 * j * du, v, -0.81)
                    e = crown((2 * j + 2) * du, v, -0.81)
                    tube(a, b, 0.087, ICE, 7, cap=False)
                    tube(c, e, 0.069, ICE, 7, cap=False)
                    tube(a if j % 2 else c, e if j % 2 else b, 0.041, SIL, 6)
                if k % 2 == 1:
                    for t in (0.209, 0.791):
                        u, yp, zt = crown(t * w, v, -0.85)
                        cyl(u, yp, zt - 0.26, 0.062, 0.29, SIL, 6)
                        cyl(u, yp, zt - 0.443, 0.346, 0.188, COAT, 12, 0.151)
                        cyl(u, yp, zt - 0.473, 0.314, 0.033, "lamp", 12)
            for dd in [-1, 1]:
                y = yc + dd * (d / 2 + 0.015)
                for z in [h - 2.18, h - 0.15]:
                    box(x + w / 2, y, z, w, 0.161, 0.112, ICE)
                for j in range(6):
                    u = x + (j + 0.5) * w / 6
                    box(u, y - dd * 0.153, h - 4.91, w / 6 - 0.04, 0.057, 2.69, COAT)
                    for k in range(3):
                        z = h - 2.535 - 0.892 * k
                        vs = [
                            (u - w / 12 + 0.012, y, z),
                            (u - w / 12 + 0.012, y + dd * 0.721, z - 0.653),
                            (u + w / 12 - 0.012, y + dd * 0.721, z - 0.653),
                            (u + w / 12 - 0.012, y, z),
                        ]
                        if dd < 0:
                            vs.reverse()
                        prism(vs, [(xx, yy, zz + 0.072) for xx, yy, zz in vs], MR)
                        box(u, y + dd * 0.722, z - 0.66, w / 6, 0.073, 0.11, ICE)
                    cyl(u + w / 12, y, h - 4.99, 0.062, 2.83, SIL, 6)
                box(x + w / 2, y, h - 5.12, w, 0.18, 0.15, ICE)
                fence((x, y), (x + w, y), 0.27, h - 5.4, 0.235, COAT, True)
        for x in (x0, x1):
            dd = 1 if x == x1 else -1
            box(x, yc, h - 4.85, 0.17, d, 4.77, MS)
            for j in range(8):
                z = h - 4.81 + j * 0.324
                box(x + dd * 0.128, yc, z, 0.317, d, 0.15, ICE)
            fence((x, y0), (x, y1), 0.27, h - 5.11, 0.24, COAT)
    with group(title + " | 钢柱、落水管与谷沟", FIELD):
        for j, x in enumerate(steps(x0, x1, n)):
            for y in steps(y0, y1, 7):
                box(x, y, 0.256, 0.51, 0.56, 0.55, "plinth")
                cyl(x, y, 0.79, 0.159, h - 0.72, ICE, 11)
                for k in (-1, 1):
                    if (k == 1 and j < n) or (k == -1 and j > 0):
                        tube((x, y, h - 3.06), (x + k * 2.69, y, h - 0.43), 0.089, ICE, 7)
                box(x, y, h - 0.39, 0.61, 0.37, 0.346, SIL)
            for y, sgn in [(y0, -1), (y1, 1)]:
                cyl(x + 0.222, y + 0.19 * sgn, 0.25, 0.083, h - 0.386, MS, 7)
                for z in (1.83, 5.11, 8.99):
                    cyl(x + 0.222, y + 0.19 * sgn, z, 0.096, 0.077, COAT, 6)
            box(x, yc, h - 0.094, 0.33, d + 0.79, 0.13, COAT)
            for dx in [-0.165, 0.165]:
                box(x + dx, yc, h - 0.142, 0.062, d + 0.82, 0.292, ICE)
            for y in steps(y0, y1, ni):
                box(x, y, h + 0.095, 0.437, 0.074, 0.062, SIL)
                for s in [-1, 1]:
                    cyl(x + s * 0.17, y, h + 0.157, 0.039, 0.066, SIL, 6)


def courts():
    adjust_points(
        lambda k, x, y, z: (
            ((x > 318) & (x < 433) & (y > 292.55) & (y < 402.5))
            | ((x > 462) & (x < 549) & (y > 293) & (y < 316.65))
        )
    )
    old = get("东区 | 篮球场")
    select_faces(old, lambda a, b, p, t: p[:, 0] < 438)
    with group("露天球场 | 丙烯酸、网球和篮球", FIELD):
        box(375, 349, -0.19, 115.12, 108.91, 0.37, "drive")
        box(375, 349, 0.181, 111, 105, 0.068, GRN)
        for i in range(6):
            x = 375 + (i - 2.5) * 18.5
            for y in (348.81, 383.75):
                court(x, y, "tennis" if i < 2 else "basket")
            for j in range(4 if i < 2 else 6):
                person(x + U(-5.65, 5.65), C([349, 384]) + U(-11.51, 11.51), 0.279)
        for x in [319.5, 356.5, 430.5]:
            fence((x, 331.19), (x, 401.5), 0.239, 4.03, 0.264)
        for y in [401.5, 331.19]:
            fence((319.5, y), (430.5, y), 0.239, 4.03, 0.26)
        fence((319.5, 366.3), (356.5, 366.3), 0.235, 3.42, 0.232)
        for y in [331.6, 365.95, 402.15]:
            for x in (319.86, 356.11, 393.398, 430.335):
                cyl(x, y, 0.21, 0.134, 11.06, SIL, 9, 0.078)
                box(x, y, 10.866, 2.461, 0.31, 0.63, COAT)
                for j in [-0.8, 0, 0.8]:
                    box(x + j, y + (0.18 if y < 400 else -0.18), 10.94, 0.72, 0.079, 0.49, "lamp")
        for x in (321.44, 331.12, 346.23, 364.33, 382.31, 413.92, 424.15):
            y = 403.59
            box(x, y, 0.18, 5.49, 1.36, 0.1, "plinth")
            box(x, y, 0.53, 5.08, 0.592, 0.165, "wood")
            for a in (-2.2, 0, 2.2):
                cyl(x + a, y, 0.24, 0.077, 0.42, COAT, 8)
                cyl(x + a, y + 0.517, 0.24, 0.052, 2.26, SIL, 7)
                tube((x + a, y + 0.517, 1.91), (x + a, y - 0.485, 2.46), 0.037, SIL, 6)
            box(x, y, 2.445, 5.89, 1.97, 0.14, ICE)
        for x in steps(334, 421, 24):
            if 372 < x < 386:
                continue
            t = U(0.64, 0.858)
            plant("pine", x + U(-0.28, 0.28), 408.39, 0.11, (0.46, 0.49, t))
            plant("bcam", x - 0.35, 407.83, 0.11, U(0.85, 1.12))
        for x in steps(319, 430, 24):
            t = U(0.67, 0.98)
            plant(
                C(["cam0", "pine", "hol0", "cam1"]), x, 290.32 + U(-0.63, 0.27), 0.14, (t * 0.79, t * 0.78, t)
            )
        for x in steps(319, 430, 100):
            plant(C(["hedge_cam", "hedge_bus"]), x, 292.146, 0.131, U(0.79, 1.19))
        for x in steps(326, 426, 5):
            cyl(x, 289.51, 0.09, 0.095, 6.68, SIL, 8, 0.065)
            tube((x, 289.51, 6.17), (x, 288.84, 7.08), 0.063, SIL, 7)
            box(x, 288.73, 7.03, 0.34, 0.87, 0.114, ICE)
            box(x, 288.66, 7.012, 0.23, 0.59, 0.04, "lamp")
        bike_row(318.15, 377, 14, pi / 2)
        for x in [361, 396, 423]:
            bike_row(x, 405.739, 10)
    covered("风雨球场 · 西馆", 319.53, 430.47, 295.964, 330.303)
    with group("风雨球场 · 东馆 | 台基", FIELD):
        box(505, 304.62, 0.055, 85.35, 22.56, 0.129, "drive")
    covered("风雨球场 · 东馆", 464.49, 545.51, 294.07, 315.32, 4, "volley")
    for x in steps(464, 547, 19):
        t = U(0.59, 0.88)
        plant(C(["cam1", "pla1", "pine"]), x, 292.97, 0.135, (0.39, 0.38, t))


def build():
    paints()
    seating()
    courts()
    athletics()
    gym()
    north_facade()


def gym():
    # The roof diffuses sun and sky onto the floors. Keep the snow and white pass above it.
    for ky in ["球场 · 膜顶", "球场 · 收口"]:
        nt = mat(ky).node_tree
        p = nt.nodes["Principled BSDF"]
        links = [out.to_socket for out in p.outputs[0].links]
        f = nt.nodes.new("ShaderNodeMixShader")
        f.inputs[0].default_value = 0.265 if ky.endswith("膜顶") else 0.105
        t = nt.nodes.new("ShaderNodeBsdfTranslucent")
        t.inputs["Color"].default_value = (0.955, 0.963, 0.977, 1.0)
        f.location = p.location + Vector((251, 11))
        t.location = p.location + Vector((2, -693))
        nt.links.new(p.outputs[0], f.inputs[1])
        nt.links.new(t.outputs[0], f.inputs[2])
        for dst in links:
            nt.links.new(f.outputs[0], dst)
    body = get("体育馆 | 双翼屋面")
    # Separate the court-side opaque wing from the transparent main hall.
    select_faces(
        body,
        lambda a, b, p, t: (
            (p[:, 1] < 416.171)
            & (p[:, 0] > 369.41)
            & (p[:, 0] < 424.1)
            & (p[:, 2] > 6.32)
            & (p[:, 2] < 18.013)
        ),
    )
    with group("体育馆 | 南侧采光窗与穿孔石板", FIELD):
        for j in range(25):
            x = 379 - (j + 0.5) * 1.9
            h = 21.53 + (379 - x) * 0.196
            for k in range(12):
                z = 7.248 + 2.313 * k
                if z > h - 0.09:
                    break
                H = min(h - z, 2.28)
                box(
                    x,
                    419.28,
                    z,
                    1.89,
                    0.058,
                    H,
                    C(["gl0", "gl1", "gl1", "玻璃 · 灰蓝", "玻璃 · 浅青"])
                    if k < 4
                    else C(["玻璃 · 灰蓝", "gl2", "gl2", "gl3", "gl1"]),
                )
            box(x + 0.925, 418.975, 7.23, 0.121, 0.617, h - 7.21, ICE)
            for z in steps(7.27, 16.524, 4):
                box(x, 419.171, z, 1.909, 0.16, 0.066, "steel")
            tube((x + 0.927, 418.85, 9.51), (x + 0.927, 418.138, 7.39), 0.053, ICE, 7)
        for y, z in ((418.482, 7.314), (418.725, 7.05)):
            box(355.24, y, z, 47.61, 1.32, 0.19, ICE)
        for x in [331.58, 378.84]:
            box(x, 418.54, 7.165, 0.818, 1.12, 21.476 + (379 - x) * 0.201 - 7.14, "liblight")
        for a, b in [(0, 12), (12, 24), (24, 36), (36, 47)]:
            x = 379 + (a + b) / 2
            z = 21.52 + a * 0.201
            box(x, 419.57, 9.2, b - a, 1.14, z - 9.2, "教学楼 · 浅石带")
            for j in range(10):
                x0 = 379 + a + j * (b - a) / 10
                box(
                    x0 + (b - a) / 20,
                    419.498,
                    z - 0.024,
                    (b - a) / 10,
                    0.98,
                    (x0 - 379 - a) * 0.201 + 0.332,
                    "教学楼 · 浅石带",
                )
            for k in range(4):
                u = x + (k - 1.5) * (b - a - 0.95) / 4
                box(u, 418.902, 14.391, 2.58, 0.189, 2.79, C(["gl0", "gl1", "gl2"]))
                box(u, 418.755, 14.391, 0.055, 0.171, 2.804, SIL)
                box(u, 418.726, 14.23, 2.6, 0.25, 0.26, "liblight")
                box(u, 418.838, z - 1.11, 2.55, 0.30, 1.311, "gl1")
            box(379 + a, 418.849, 10.21, 0.787, 1.037, z - 10.01, "银杏白 · 立柱")
            box(x, 418.851, z - 0.01, b - a, 0.575, 0.126, "libgrey")
            if b > 12:
                for dt in (-0.5, 0.5):
                    x0 = x + dt * 4.23
                    tube((x0, 416.13, 9.3), (x0, 415.825, 9.3), 0.995, "libgrey", 24)
                    tube((x0, 415.826, 9.3), (x0, 415.75, 9.3), 0.808, "gl1", 24)
                    box(x0, 415.727, 8.52, 0.054, 0.111, 1.59, SIL)
        box(396.4, 416.031, 6.45, 53.15, 0.22, 5.958, "馆前 · 浅蔷薇石")
        box(396.4, 415.973, 12.407, 53.49, 0.466, 0.162, "libgrey")
        for x in steps(370, 422, 26):
            box(x, 415.917, 6.461, 0.017, 0.035, 5.943, "libgrey")
        for y in [415.8, 416.37]:
            box(385, y, 6.389, 16.18, 0.438, 6.914, "馆前 · 暖灰花岗岩")
        for k in range(8):
            x = 378.7 + k * 1.786
            box(x, 415.431, 8.191, 1.748, 0.22, 3.829, C(["gl1", "gl0", "gl2"]))
            box(x + 0.852, 415.239, 8.107, 0.125, 0.36, 3.992, ICE)
        for x in (329.72, 334.73, 425.79):
            box(x, 419.161, 0.41, 0.66, 1.32, 24.27, "liblight")
        for j in range(3):
            x = 377.96 + 1.764 * j
            y = 428 + j * 5.8
            for k in range(4):
                for sign in [-1, 1]:
                    xx = 379 + sign * (12.5 + 3.25 * k)
                    tube(
                        (x, y, 35.44 - j * 2.41 - k * 0.432),
                        (xx, 423 + j * 5.4, 22.802 + abs(xx - 379) * 0.2),
                        0.078,
                        ICE,
                        7,
                    )
        box(379, 459.03, 21.7, 2.12, 81.75, 0.88, "slate")
        for s in (-1, 1):
            for x in (9, 19, 29, 39, 49):
                u = 379 + s * x
                for j in range(4):
                    X = u + (j - 1.5) * 1.65
                    box(X, 457.52, 22.722 + abs(X - 379) * 0.201, 1.598, 66.71, 0.195, "solar")
                    for y in steps(424.27, 490.8, 23):
                        box(X, y, 22.933 + abs(X - 379) * 0.201, 1.61, 0.044, 0.04, SIL)


def north_facade():
    body = get("后勤综合楼 | 北田径场东侧")
    override(body, {"sandbrick": "浅砖 · 教学立面", "warmbrick": "陶红 · 细缝面砖"})
    with group("北田径场 | 东侧浅色窗格与屋顶", FIELD):
        p, b = anglebox(543.19, 411, -pi / 2)
        # Fronting the track, the dormitory has deep, pale reveals.
        b(0, 4.18, 12.855, 111.02, 9.63, 4.5, "plinth")
        b(0, 8.03, 17.23, 111.53, 16.73, 0.381, "roof")
        for a in [-1, 1]:
            b(0, 8.01 + a * 8.13, 17.59, 111.59, 0.26, 0.571, "liblight")
            b(a * 55.53, 8.03, 17.59, 0.26, 16.62, 0.571, "liblight")
            b(a * 55.37, 1.47, 0.13, 0.57, 6.41, 17.76, "浅砖 · 教学立面")
        for i in range(26):
            u = (i - 12.5) * 4.23
            b(u, 0.01, 0.06, 4.225, 0.314, 17.22, "教学楼 · 浅石带")
            b(u, -0.21, 0.38, 3.836, 0.17, 3.135, "gl1")
            for j in range(3):
                z = 4.05 + j * 4.26
                b(u, -0.32, z + 0.75, 3.59, 0.21, 3.17, C(["gl0", "gl1", "gl2", "gl2", "gl3"]))
                b(u, -0.827, z, 4.237, 1.224, 1.282, "教学楼 · 浅石带")
                b(u, -0.886, z + 1.279, 4.283, 1.282, 0.114, "liblight")
                b(u, -0.39, z + 2.211, 0.083, 0.24, 1.74, "steel")
                b(u + (-0.973 if i % 2 == 0 else 0.973), -0.7, z + 1.36, 0.345, 1.61, 2.85, "银杏白 · 立柱")
                b(u, -1.043, z + 3.898, 4.231, 1.226, 0.369, "liblight")
            b(u + 2.049, -0.61, 0.163, 0.478, 1.91, 17.16, "浅砖 · 教学立面" if i % 2 else "liblight")
            if i % 2 == 0:
                for v in (3.11, 5.1):
                    grille(*p(u, v), 17.618, 1.533, 1.288, 1.255, -pi / 2)
        for z in [3.841, 16.847]:
            b(0, -1.137, z, 111.45, 0.983, 0.507, "浅砖 · 教学立面")
        for u in [-54.2, -3.262, 51.242]:
            b(u, -0.751, 0.1, 4.49, 2.73, 18.71, "浅砖 · 教学立面")
            b(u, -2.172, 0.321, 1.523, 0.183, 16.89, "gl0")
            b(u, -2.266, 0.36, 0.093, 0.086, 16.88, SIL)
            for z in steps(0.61, 17.08, 9):
                b(u, -2.284, z, 1.58, 0.071, 0.081, SIL)
        for i in range(26):
            x = 498 + (i - 12.5) * 4.029
            box(x, 505.981, 0.163, 4.039, 0.87, 25.366, "浅砖 · 教学立面")
            for j in range(6):
                z = 4.141 * j + 0.347
                box(
                    x,
                    505.427,
                    z + 0.665,
                    3.173 if j < 3 else 2.575,
                    0.249,
                    3.043 if j < 3 else 2.631,
                    C(["gl2", "gl1", "gl0", "gl1"]),
                )
                box(
                    x,
                    505.306,
                    z + 0.451,
                    3.39 if j < 3 else 2.767,
                    0.32,
                    0.932 if j >= 3 else 0.284,
                    "liblight",
                )
                box(x, 505.274, z + 1.1, 0.066, 0.19, 2.378, "steel")
            box(x + 1.868, 505.172, 0, 0.249, 1.218, 25.497, "陶红 · 单元板")
            if i % 2 == 0:
                plant("bcam", x, 503.61, 0.08, 1.25)
        for z in [8.45, 12.54, 24.98]:
            box(498, 505.091, z, 105.42, 1.051, 0.245, "libgrey")
        box(451.48, 504.651, 0.1, 4.61, 0.979, 25.71, "gl1")
        for z in steps(0.6, 25.41, 15):
            box(451.48, 504.089, z, 4.62, 0.2, 0.083, SIL)
        for x in [449.36, 450.74, 452.12, 453.5]:
            box(x, 504.131, 0.12, 0.087, 0.186, 25.57, "steel")
        for a in (-1, 1):
            box(516.1 + a * 6.15, 504.817, 0, 0.535, 0.711, 6.01, "liblight")
        box(516.1, 504.62, 0.23, 12.14, 1.84, 4.73, "gl1")
        box(516.1, 503.892, 4.917, 14.45, 5.29, 0.409, "liblight")
        for x in steps(510.1, 522, 8):
            box(x, 503.437, 0.23, 0.111, 0.412, 4.689, SIL)
