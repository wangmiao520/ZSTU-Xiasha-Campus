"""Additional architectural and garden details, in the campus coordinate system."""

from math import ceil, cos, pi, sin, tau

import numpy as np
from campus_core import (
    C,
    D,
    R,
    S,
    U,
    adjust_points,
    anglebox,
    bike_row,
    box,
    clone,
    colorbrick,
    cyl,
    face,
    get,
    glyph,
    grille,
    group,
    override,
    path,
    patterned,
    person,
    plant,
    q,
    rail,
    ring,
    select_faces,
    steps,
    tube,
)
from mathutils import Vector

W = "骨白 · 金属"
AL = "铝板 · 浅雾"
SS = "锌灰 · 银边"
DK = "深青 · 氟碳"
RED = "陶红 · 细缝面砖"
BROWN = "褐红 · 砖墙"
RM = "檐口 · 米白水刷石"
BLACK = "屋面 · 沥青毡"
GOLD = "金霞 · 拉丝铜"
DR = "通风 · 压铸铝"
RIB = "屋顶 · 分缝"
G = "玻璃 · 灰蓝"
G1 = "玻璃 · 浅青"
A = "51 · 学生活动中心"
T = "51 · 三号楼"
P = "51 · 北教学区"
DORM = "51 · 生活一区"
Z = "51 · 宝铎楼外景"
M = "51 · 丝绸博物馆外景"


def make():
    patterned(RM, "liblimestone", "C8BFB3", "E3D9CA", 0.793, 0.619, 0.813, 0.027, 0.004)
    patterned(BLACK, "roof", "423638", "544549", 0.118, 0.788, 0.537, 0.081, 0.006)
    patterned(DR, "silver", "ADBCBD", "DCE6E7", 1.473, 0.364, 0.796, 0.428, 0.002)
    patterned("风箱 · 浅绿", "silver", "87A79F", "ACBEB6", 1.141, 0.41, 0.843, 0.379, 0.00171)
    patterned("风箱 · 百叶", "steel", "2A383E", "334749", 1.71, 0.43, 0.944, 0.32, 0.001)
    patterned(RIB, "slate", "322A31", "443A40", 1.667, 0.577, 0.843, 0.229, 0.002)
    patterned("屋面 · 红陶瓦", "slate", "703F3A", "B37061", 0.141, 0.628, 0.864, 0.015, 0.008)
    patterned("生活区 · 外墙", "plaster", "C2B8B0", "E1DCCF", 1.045, 0.698, 0.81, 0.016, 0.003)
    patterned("生活区 · 楼芯", "concrete", "A29A96", "BFB9AB", 0.771, 0.725, 0.931, 0.034, 0.003)
    colorbrick(BROWN, "995D50", "854B42", "936857", 0.234, 0.067)
    colorbrick("幕墙 · 立砖", "894D47", "8E534D", "794F4A", 0.09, 0.183)
    for i, cols in enumerate(
        [
            ("777778", "9C9C9F"),
            ("8A8B8B", "ADAEAF"),
            ("929294", "AAA9AB"),
            ("9A9D9E", "B5B4B7"),
            ("828787", "A2A8AD"),
        ]
    ):
        patterned("直立锁边 · %d" % i, "silver", *cols, 0.113, 0.515, 0.893, 0.574, 0.001)


def glass(o, extras={}):
    override(o, {**{"gl" + str(i): "窗格 · gl" + str(i) for i in range(8)}, **extras})


def venthead(x, y, z, r=0.13):
    box(x, y, z, r * 3.8, r * 3.98, 0.097, "roofwall")
    cyl(x, y, z + 0.047, r, 0.464, DR, 10)
    cyl(x, y, z + 0.491, r * 1.16, 0.136, DK, 10)
    cyl(x, y, z + 0.623, r * 1.48, 0.065, AL, 10, r * 1.187)


def solarrow(x, y, z, count, col=2, axis=0.0, tilt=0.21, sw=1.14, sl=2.15):
    # Raked dark-blue module tables, separate frames and distributed feet.
    p, b = anglebox(x, y, axis)
    for i in range(count):
        u = (i - count * 0.5 + 0.5) * sw
        for j in range(col):
            v = (j - col * 0.5 + 0.5) * sl

            def P(a, d, z0=0):
                t = v + sl * d
                return p(u + a * sw, t, z + (t + sl * col * 0.5) * tilt + z0)

            q(P(-0.5, -0.5), P(0.5, -0.5), P(0.5, 0.5), P(-0.5, 0.5), "solar")
            for a1, d1, a2, d2 in [
                (-0.5, -0.5, 0.5, -0.5),
                (-0.5, -0.5, -0.5, 0.5),
                (0.5, -0.5, 0.5, 0.5),
                (-0.5, 0.5, 0.5, 0.5),
            ]:
                tube(P(a1, d1, 0.016), P(a2, d2, 0.016), 0.016, AL, 4)
            tube(P(0, -0.5, 0.011), P(0, 0.5, 0.011), 0.0062, SS, 4)
            for t in [-0.31, -0.144, 0, 0.144, 0.31]:
                tube(P(-0.5, t, 0.009), P(0.5, t, 0.009), 0.0054, SS, 4)
        if i % 3 == 0 or i == count - 1:
            for v in [-sl * col * 0.413, sl * col * 0.413]:
                b(u, v, z - 0.291, 0.136, 0.111, 0.3 + (v + sl * col * 0.5) * tilt, SS)
                b(u, v, z - 0.303, 0.417, 0.476, 0.097, "concrete")


def tray(x1, x2, y, z):
    for v in (-0.133, 0.132):
        tube((x1, y + v, z + 0.291), (x2, y + v, z + 0.291), 0.071, SS, 8)
    for x in steps(x1, x2, ceil((x2 - x1) * 0.238)):
        box(x, y, z, 0.157, 0.712, 0.209, "libash")
        box(x, y, z + 0.204, 0.073, 0.597, 0.166, AL)


def extractunit(x, y, z, w, reverse=False):
    p, b = anglebox(x, y, pi if reverse else 0)
    v = "风箱 · 浅绿"
    mx = w * 0.5 - 0.819
    for u in (-mx, -w * 0.209, w * 0.18, mx):
        b(u, 0, z, 0.378, 1.427, 0.193, "concrete")
        b(u, 0, z + 0.19, 0.116, 1.292, 0.623, SS)
        b(u, 0, z + 0.661, 0.216, 1.351, 0.104, SS)
    b(-0.72, 0, z + 0.728, w - 1.473, 1.028, 0.793, DR)
    b(-w * 0.5 + 0.254, 0, z + 0.17, 0.516, 1.036, 0.828, DR)
    b(-0.694, 0, z + 1.539, w - 1.427, 1.053, 0.03, AL)
    for u in steps(-w * 0.5 + 0.036, mx - 0.814, 5):
        b(u, 0, z + 0.694, 0.057, 1.088, 0.914, AL)
        b(u - 0.026, -0.508, z + 0.731, 0.021, 0.071, 0.833, SS)
    b(mx, 0, z + 0.276, 1.658, 1.509, 0.387, SS)
    b(mx, 0, z + 0.637, 1.574, 1.33, 1.141, v)
    b(mx, 0, z + 1.762, 1.68, 1.473, 0.068, AL)
    # Horizontal fan chamber, motor, stack, split rain hood
    tube(p(mx - 0.09, -0.661, z + 1.134), p(mx - 0.09, -0.855, z + 1.134), 0.519, v, 12)
    tube(p(mx - 0.09, -0.855, z + 1.134), p(mx - 0.09, -0.892, z + 1.134), 0.412, "风箱 · 百叶", 14)
    tube(p(mx - 0.09, -0.892, z + 1.134), p(mx - 0.09, -1.22, z + 1.134), 0.146, SS, 10)
    b(mx, -1.111, z + 0.817, 0.642, 0.633, 0.263, AL)
    for ang in steps(0, pi * 1.8, 9):
        tube(
            p(mx - 0.09, -0.907, z + 1.134),
            p(mx - 0.09 + 0.434 * cos(ang), -0.907, z + 1.134 + 0.434 * sin(ang)),
            0.016,
            AL,
            4,
        )
    x0, y0 = p(mx + 0.061, 0)
    cyl(x0, y0, z + 1.806, 0.396, 0.821, DR, 14)
    for h in [1.984, 2.488, 2.685]:
        cyl(x0, y0, z + h, 0.436, 0.077, SS, 16)
    cyl(x0, y0, z + 2.615, 0.437, 0.309, "风箱 · 百叶", 16)
    cyl(x0, y0, z + 2.916, 0.523, 0.139, AL, 16, 0.239)
    for i in range(4):
        cyl(x0 + 0.395 * cos(i * pi * 0.5), y0 + 0.395 * sin(i * pi * 0.5), z + 2.531, 0.035, 0.416, DR, 6)
    tube(p(mx - 0.838, 0.593, z + 0.896), p(mx - 0.838, 1.186, z + 0.896), 0.043, SS, 6)
    tube(p(mx - 0.838, 1.186, z + 0.896), p(mx - 0.838, 1.186, z + 0.039), 0.043, SS, 6)


def dome(x, y, z, r):
    cyl(x, y, z, r, 0.361, DK, 52)
    ring(x, y, z + 0.34, r, 0.104, 0.128, AL, n=52)
    for j in range(32):

        def P(i, d):
            a = i * tau / 32
            rr = r * d
            return (x + rr * cos(a), y + rr * sin(a), z + 0.44 + (1 - d * d) * 0.694)

        for i in range(5):
            v = 1 - i * 0.196
            q(P(j, v), P(j + 1, v), P(j + 1, v - 0.196), P(j, v - 0.196), "gl6" if j % 4 != 1 else "gl4")
            if j % 2 == 0:
                tube(P(j, v), P(j, v - 0.196), 0.044, AL, 6)
        tube(P(j, 0.548), P(j + 1, 0.548), 0.038, AL, 5)
    cyl(x, y, z + 1.105, 0.216, 0.083, AL, 12)


def headhouse(x, y, z):
    box(x, y, z, 6.329, 5.276, 3.03, BROWN)
    box(x, y, z + 3.006, 6.524, 5.557, 0.247, RM)
    box(x, y, z + 3.248, 6.208, 5.193, 0.044, BLACK)
    box(x - 0.925, y - 2.687, z + 0.094, 1.301, 0.101, 2.344, DK)
    box(x + 1.128, y - 2.675, z + 1.453, 1.449, 0.094, 0.94, "风箱 · 百叶")
    for i in range(7):
        box(x + 1.13, y - 2.76, z + 1.558 + i * 0.122, 1.446, 0.089, 0.024, SS)
    for i in range(3):
        venthead(x + 0.498 + i * 0.65, y + 0.869, z + 3.28)


def labroof():
    z = 22.268
    for s, y, name, w in [(-1, 242.5, "3号南楼", 158), (1, 303.5, "3号北楼", 151)]:
        ob = get(name)

        def purge(a, b, p, t):
            # Keep original rooftop parapets, stair glazing and roof flashes at the edges.
            return (
                (a[:, 2] >= 22.246)
                & (abs(p[:, 0] + 167) < w * 0.5 - 0.689)
                & (abs(p[:, 1] - y) < 9.121)
                & (~np.isin(t, ["roof", "lime", "terra", "joint", "gl6", "aquadark", "tint"]))
                & (b[:, 0] - a[:, 0] < w - 0.4)
            )

        select_faces(ob, purge)
        glass(ob, {"terra": BROWN, "lime": RM, "roof": BLACK, "roofwall": RED, "ledge": RM})
        with group(name + " | 屋面通风、检修与风道", T):
            for h in [-8.44, 8.44]:
                tray(-167 - w / 2 + 3, -167 + w / 2 - 3, y + h, z)
                for i in range(16):
                    x = -237 + i * 9.255
                    if x < -92 and i % 4 != 2:
                        venthead(x, y + h * 0.872, z, 0.117)
            headhouse(-230.2, y - 2.93, z)
            headhouse(-94.72, y + 3.89, z)
            for ix in range(28):
                x = -238.45 + ix * 5.125
                for j in [-1, 1]:
                    if x < -227 or x > -100 or -179 < x < -152:
                        continue
                    venthead(x, y + j * 6.41, z, 0.107)
            if s < 0:
                for row in range(4):
                    for col in range(5):
                        x = -147.49 + col * 10.84 + (row % 2) * 0.654
                        extractunit(
                            x, y - 5.892 + row * 3.675, z, 9.101 - 0.411 * ((col + row) % 3), row == 2
                        )
                for dy in (-0.022, 1.53):
                    for i in range(19):
                        x = -225.2 + 1.58 * i + (4.23 if i > 8 else 0)
                        box(x, y + dy, z, 1.437, 1.272, 0.185, "concrete")
                        grille(x, y + dy, z + 0.184, 1.282, 1.167, 1.246, pi if dy > 1 else 0)
                tray(-224, -174, y - 1.244, z)
                solarrow(-213.64, y + 4.61, z + 0.306, 16, 1, tilt=0.138)
                tray(-150, -101, y + 6.679, z)
                for x in [-184.7, -191.9]:
                    for j in range(2):
                        u = x + j * 0.853
                        tube((u, y + 0.65, z + 0.068), (u, y + 0.65, z + 1.799), 0.142, SS)
                        tube((u, y + 0.65, z + 1.79), (u, y + 4.012, z + 1.79), 0.142, SS)
                        tube((u, y + 4.012, z + 1.799), (u, y + 4.012, z + 0.068), 0.142, SS)
            else:
                for i in range(3):
                    solarrow(-211.4 + i * 24.69, y + 2.86, z + 0.312, 18, 2, tilt=0.122)
                for i in range(2):
                    for j in range(4):
                        extractunit(-143.891 + j * 11.66, y + 2.987 - i * 6.492, z, 9.763, i == 1)
                tray(-226, -99, y - 1.826, z)
                for x in (-207.33, -187.76, -159.84):
                    for j in range(4):
                        grille(x + j * 1.37, y - 4.416, z + 0.06, 1.239, 1.092, 1.2)
            for k in range(19):
                xx = -236 + 7.601 * k
                for level in range(1, 5):
                    if R() < 0.299:
                        continue
                    a = 0 if s < 0 else pi
                    f, b = anglebox(xx, y + s * 10.474, a)
                    h = level * 4.33 + 0.534
                    b(0, 0.011, h - 0.143, 1.376, 1.314, 0.126, RM)
                    b(0, -0.244, h - 0.022, 0.968, 0.525, 0.619, "unit")
                    tube(f(-0.106, -0.532, h + 0.31), f(-0.106, -0.559, h + 0.31), 0.232, "vent", 10)
                    b(0.299, -0.521, h + 0.111, 0.264, 0.075, 0.417, AL)
                    for j in range(4):
                        b(0.299, -0.566, h + 0.142 + j * 0.098, 0.234, 0.026, 0.027, SS)
        if s < 0:
            with group("3号南楼 | 开敞亭与放射状采光顶", T):
                x = -166.7
                y0 = y - 3.161
                box(x, y0, z, 22.112, 10.325, 0.154, BLACK)
                for u in steps(-10.08, 10.08, 3):
                    for v in (-4.38, 4.38):
                        box(x + u, y0 + v, z, 0.442, 0.492, 3.31, RM)
                        box(x + u, y0 + v, z + 2.984, 0.608, 0.618, 0.338, AL)
                box(x, y0, z + 3.276, 23.681, 10.435, 0.476, RM)
                box(x, y0, z + 3.746, 23.375, 10.137, 0.046, BLACK)
                for i in [-1, 1]:
                    box(x, y0 + i * 5.126, z + 3.786, 23.719, 0.131, 0.143, AL)
                    box(x + i * 11.721, y0, z + 3.786, 0.134, 10.338, 0.143, AL)
                dome(x - 6.34, y0, z + 3.792, 2.712)
                headhouse(x + 3.6, y0 - 0.05, z)
    for n in [1, 2]:
        ob = get("3号楼 | 架空连廊 " + str(n))
        glass(ob, {"terra": BROWN, "lime": RM, "roof": BLACK, "ledge": RM})


def hip(cx, cy, w, d, a, z, blink, rise, kind=1, tag=None):
    # Four trapezoidal pitches with true standing seams, zinc hips and folded edges.
    p, b = anglebox(cx, cy, a)

    def loop(x, y, h):
        return [Vector(p(i * x, j * y, h)) for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]

    eaves = loop(w * 0.5, d * 0.5, z)
    top = loop(w * 0.5 - blink, d * 0.5 - blink, z + rise)
    b(0, 0, z - 0.239, w + 0.006, d + 0.006, 0.211, DK)
    b(0, 0, z - 0.079, w + 0.173, d + 0.173, 0.115, AL)
    for j in range(4):
        a0, b0 = eaves[j], eaves[(j + 1) % 4]
        a1, b1 = top[j], top[(j + 1) % 4]
        n = max(ceil((b0 - a0).length / 0.502), 6)
        side = (b0 - a0).length
        ex = (b0 - a0).normalized()

        def P(f):
            A = a0 + ex * (side * f)
            B = a1 + ex * min(side - blink * 2, max(0, side * f - blink))
            if side * f < blink:
                B = a0.lerp(a1, side * f / blink)
            if side * f > side - blink:
                B = b0.lerp(b1, side * (1 - f) / blink)
            return A, B

        for i in range(n):
            sm, lg = P(i / n)
            sm1, lg1 = P((i + 1) / n)
            k = tag or ("直立锁边 · " + str(C([kind, kind, kind, kind + 1, kind + 2, kind])))
            if i == 0:
                face([sm, sm1, lg1], k)
            elif i == n - 1:
                face([sm, sm1, lg], k)
            else:
                q(sm, sm1, lg1, lg, k)
            if i:
                tube(sm, lg, 0.028, AL if i % 3 != 0 else SS, 5)
                if i % 8 == 2:
                    tube(sm.lerp(lg, 0.015), sm.lerp(lg, 0.982), 0.051, SS, 6)
        tube(a0, a1, 0.096, AL, 8)
        tube(a1, b1, 0.089, AL, 8)
        tube(a0, b0, 0.108, AL, 8)
        # Cover any tiny gap left between the final seam and the head.
        q(*(v - Vector((0, 0, 0.036)) for v in [a0, b0, b1, a1]), SS)
    if w - 2 * blink > 0.2 and d - 2 * blink > 0.2:
        b(0, 0, z + rise - 0.118, w - 2 * blink, d - 2 * blink, 0.126, SS)
        for i in range(1, ceil((w - 2 * blink) / 0.57)):
            b(-w * 0.5 + blink + i * 0.57, 0, z + rise, 0.049, d - 2 * blink, 0.063, AL)


def parapet(p, b, x, y, z, w, d, h, k, roof="直立锁边 · 2"):
    b(x, y, z, w, d, h, k)
    b(x, y, z + h - 0.107, w + 0.187, d + 0.141, 0.19, roof)
    for v in (-1, 1):
        b(x + v * (w * 0.5 - 0.113), y, z + h, 0.279, d, 0.58, SS)
        b(x, y + v * (d * 0.5 - 0.101), z + h, w, 0.27, 0.58, SS)
        b(x + v * (w * 0.5 - 0.113), y, z + h + 0.564, 0.416, d + 0.228, 0.096, AL)
        b(x, y + v * (d * 0.5 - 0.101), z + h + 0.564, w + 0.241, 0.391, 0.096, AL)
    nx = ceil(w / 0.62)
    for i in range(1, nx):
        b(x + (i - nx * 0.5) * w / nx, y, z + h + 0.081, 0.032, d - 0.361, 0.052, AL if i % 3 else SS)
    for i in [-1, 1]:
        b(x, y + i * 0.113, z + h + 0.086, w - 0.428, 0.156, 0.216, AL)


def activity():
    ob = get("学生活动中心 | 斜挑")
    select_faces(ob, lambda a, b, p, t: (a[:, 2] >= 21.211) | ((t == "silver") & (a[:, 2] >= 20.999)))
    glass(
        ob,
        {
            "sandbrick": BROWN,
            "cap": "陶红 · 转角阴面",
            "bronze": "日影 · 棕铜",
            "plinth": "图书馆 · 蔷薇花岗岩" if "图书馆 · 蔷薇花岗岩" in D.materials else "馆前 · 浅蔷薇石",
            "slate": "陶红 · 单元板",
        },
    )
    with group("学生活动中心 | 交叠锌板坡屋顶", A):
        hip(249, 429, 34.88, 39.118, -0.194, 21.303, 13.858, 2.869, 1)
        hip(247, 468, 33.733, 41.123, 0.21, 21.317, 15.324, 2.341, 0)
        hip(221.78, 449.18, 39.114, 66.936, 0.014, 21.596, 12.025, 2.838, 1)
        # Raised level and two offset ridges.
        p, b = anglebox(219.51, 431.631, 0.014)
        parapet(p, b, 0, 0, 22.112, 22.121, 25.864, 4.26, BROWN)
        p, b = anglebox(217.224, 465.718, 0.014)
        b(0, 0, 22.289, 26.824, 34.115, 4.119, BROWN)
        for k in (-1, 1):
            b(k * 13.519, 0, 24.093, 0.227, 33.963, 1.853, G)
            for i in steps(-16.85, 16.85, 24):
                b(k * 13.652, i, 24.149, 0.228, 0.106, 1.756, AL)
            for i in range(4):
                b(k * 13.718, 0, 23.269 + i * 0.174, 0.361, 34.092, 0.049, SS)
            b(0, k * 17.121, 24.093, 26.786, 0.12, 1.897, G1)
            for u in steps(-13.32, 13.32, 19):
                b(u, k * 17.208, 24.132, 0.131, 0.192, 1.81, SS)
        hip(217.224, 465.718, 31.964, 37.01, 0.014, 26.485, 14.964, 2.739, 2)
        p, b = anglebox(240.818, 433.427, -0.194)
        parapet(p, b, 0, 0, 22.521, 17.423, 33.732, 3.633, BROWN)
        p, b = anglebox(239.9, 461.017, 0.025)
        b(0, 0, 21.211, 18.576, 23.772, 2.369, SS)
        b(0, 0, 23.577, 18.72, 23.94, 0.217, AL)
        for i in range(-15, 16):
            b(i * 0.595, 0, 23.788, 0.051, 23.546, 0.081, SS)
        for k in (-1, 1):
            b(0, 11.771 * k, 23.735, 18.722, 0.251, 0.351, AL)
        for i in range(5):
            for j in range(4):
                x = (i - 2) * 2.01
                y = (j - 1.5) * 2.411
                b(x, y, 23.748, 1.996, 2.395, 0.291, SS)
                b(x, y, 24.023, 1.91, 2.322, 0.083, C(["gl6", "gl4", "gl4", "gl5"]))
    with group("学生活动中心 | 玻璃门厅与悬挑顶", A):
        p, b = anglebox(261.391, 450.567, pi / 2)
        # central roof above double-height glazing
        b(0, 0, 14.29, 26.874, 17.906, 5.986, BROWN)
        for i in range(14):
            b((i - 6.5) * 1.877, -8.973, 17.481, 1.822, 0.131, 2.147, C(["gl2", "gl1", "gl4", "gl3"]))
            b((i - 6.5) * 1.877 + 0.901, -9.029, 17.461, 0.102, 0.152, 2.251, AL)
        for j in range(5):
            b(0, -9.104, 16.511 + j * 0.172, 26.585, 0.583, 0.076, SS)
        b(0, -9.278, 19.699, 28.198, 0.812, 0.278, RM)
        b(0, 0, 20.247, 28.261, 19.651, 0.845, SS)
        b(0, 0, 21.074, 28.722, 19.918, 0.297, AL)
        hip(260.091, 450.718, 36.618, 24.489, pi / 2, 21.537, 10.932, 2.124, 1)
        # Thin, layered eaves, pilasters, entrance steps and glazed swing doors.
        for side in [-1, 1]:
            b(side * 11.418, -8.04, 0.189, 0.591, 1.294, 16.961, RM)
            b(side * 11.418, -8.749, 0.189, 0.349, 0.125, 16.971, AL)
        b(0, -6.328, 12.307, 22.411, 7.94, 0.319, DK)
        b(0, -6.328, 12.612, 22.619, 8.235, 0.284, AL)
        for i in range(9):
            b((i - 4) * 2.56, -6.778, 12.166, 0.173, 7.089, 0.181, SS)
        for i in range(12):
            b((i - 5.5) * 1.611, -0.201, 1.241, 1.551, 0.089, 3.037, C(["gl2", "gl3", "gl1"]))
            b((i - 5.5) * 1.611 + 0.8, -0.287, 1.217, 0.069, 0.069, 3.065, AL)
            b((i - 5.5) * 1.611 + 0.533 * (-1) ** i, -0.382, 2.151, 0.041, 0.056, 0.828, SS)
        b(0, -0.347, 4.282, 19.432, 0.192, 0.119, AL)
        b(0, -9.439, 13.163, 16.989, 0.344, 2.366, "日影 · 棕铜")
        glyph("学生活动中心", p(0, -9.674, 14.376), (0, 1, 0), (0, 0, 1), 1.664, 0.155, W, AL)
        for side in [-1, 1]:
            for i in range(6):
                b(side * 10.436, -1.215 - i * 1.338, 1.223 - 0.149 * i, 0.13, 0.178, 0.887, SS)
            tube(p(side * 10.436, -1.215, 2.111), p(side * 10.436, -7.905, 1.366), 0.056, SS, 7)
    with group("学生活动中心 | 前场、展栏与林下通道", A):
        adjust_points(
            lambda k, x, y, z: (
                (x > 266.92) & (x < 296.91) & (y > 433.722) & (y < 466.281) if k not in ["lampt"] else None
            )
        )
        box(281.802, 450.57, 0.076, 27.71, 37.665, 0.059, "广场 · 暖石1")
        for i in range(10):
            for j in range(15):
                x = 269.831 + i * 2.651
                y = 433.36 + j * 2.485
                box(
                    x,
                    y,
                    0.14,
                    2.611,
                    2.46,
                    0,
                    C(["广场 · 暖石1", "广场 · 暖石1", "广场 · 暖石3", "广场 · 暖石3"]),
                )
        for s in [-1, 1]:
            y = 450.92 + 16.511 * s
            box(279.98, y, 0.132, 17.692, 1.67, 0.407, "libash")
            box(279.98, y, 0.535, 17.39, 1.494, 0.045, "soil")
            for i in range(16):
                plant(
                    C(["hedge_cam", "hedge_pla", "hedge_bus"]),
                    271.912 + i * 1.07,
                    y,
                    0.546,
                    U(0.797, 0.978),
                    cat=A,
                )
            for i in range(5):
                box(272.187 + i * 3.287, y, 0.159, 0.14, 0.12, 2.69, SS)
                if i < 4:
                    box(273.833 + i * 3.287, y, 1.157, 3.111, 0.192, 1.626, DK)
                    box(
                        273.833 + i * 3.287,
                        y - 0.09 * s,
                        1.265,
                        2.982,
                        0.098,
                        1.374,
                        C(["liblight", "gl3", "slate", "gl6"]),
                    )
            box(278.745, y, 2.84, 14.262, 0.838, 0.126, AL)
            bike_row(278.73, y + 2.06 * s, 18)
            for x in [279.631, 292.788]:
                plant("cam0" if x < 285 else "hol0", x, y + 4.215 * s, 0.015, U(0.78, 0.999), cat=A)
            for j in range(4):
                cyl(294.236, 450.79 + s * (3.414 + j * 2.132), 0.125, 0.117, 0.878, SS)
                cyl(294.236, 450.79 + s * (3.414 + j * 2.132), 0.884, 0.126, 0.065, "yellow")
        for i in range(12):
            person(U(271.048, 294), U(438.675, 462.001), 0.144)


def north():
    # Eastern tower face. Preserve the side/rear window pattern. Tower and wings retain their existing datums.
    tall = get("25号楼 | 格栅")
    wing = get("23、24号楼 | 第二")
    lab = get("创新实验楼 | 连廊")
    for ob in [wing, tall, lab]:
        glass(
            ob,
            {
                "terra": BROWN,
                "warmbrick": "幕墙 · 立砖",
                "sandbrick": BROWN,
                "lime": RM,
                "roof": BLACK,
                "roofwall": RED,
                "ledge": RM,
            },
        )
    with group("25号楼 | 东立面竖框、楼层板和顶冠", P):
        p, b = anglebox(142.47, 486, pi / 2)
        b(0, -0.497, 0.12, 32.73, 1.087, 65.3, BROWN)
        for j in range(16):
            z = 0.111 + 4.09 * j
            for i in range(8):
                x = (i - 3.5) * 3.785
                light = i in (3, 4)
                b(x, -1.162, z, 3.751, 0.44, 4.046, "银杏白 · 立柱" if light else BROWN)
                b(x, -1.42, z + 0.511, 3.409, 0.248, 3.507, "玻璃 · 背衬" if not light else "libash")
                subdiv = 2 if light else 3
                width = (3.172 if light else 3.087) / subdiv
                z1 = z + (1.116 if j > 0 or not light else 0.134)
                z2 = z + (3.418 if light else 3.862)
                for n in range(subdiv):
                    u = x + (n - (subdiv - 1) * 0.5) * width
                    b(
                        u,
                        -1.559,
                        z1,
                        width - 0.042,
                        0.102,
                        z2 - z1,
                        C(["gl3", "gl4", "gl0", "gl3", "gl1", "gl2", "gl5"]),
                    )
                    b(u - width * 0.5, -1.646, z1, 0.055, 0.088, z2 - z1, SS)
                    if not light:
                        b(u, -1.684, z1 + 0.727, width, 0.074, 0.059, SS)
                    if j > 0 and R() < 0.28:
                        b(u, -1.617, z2 - 0.447, width - 0.027, 0.036, 0.457, "blind")
                if j > 0 or not light:
                    b(x, -1.592, z + 0.253, 3.259, 0.259, 0.769, RM if light else "幕墙 · 立砖")
                    b(x, -1.68, z + 0.988, 3.218, 0.313, 0.153, AL if light else RM)
                if light:
                    b(x, -1.58, z + 3.426, 3.455, 0.312, 0.568, RM)
                if not light and i in (1, 2, 5, 6) and j > 1 and j < 10 and j % 2 == 0:
                    b(x + 0.756, -1.961, z + 0.395, 0.823, 0.459, 0.551, "unit")
                    b(x + 0.658, -2.201, z + 0.457, 0.521, 0.053, 0.423, "vent")
            b(0, -1.428, z + 3.908, 32.264, 1.047, 0.198, RM)
            b(0, -1.815, z + 3.87, 32.277, 0.329, 0.069, SS)
        for x in steps(-15.141, 15.141, 8):
            k = "银杏白 · 立柱" if abs(x) < 0.1 else "幕墙 · 立砖"
            b(x, -1.889, 0.14, 0.573, 0.968, 65.106, k)
            b(x + 0.189, -2.371, 0.214, 0.076, 0.111, 65.026, RM if abs(x) < 0.1 else "陶红 · 转角阴面")
        for s in [-1, 1]:
            b(s * 15.991, -1.084, 0.12, 1.465, 2.617, 65.217, BROWN)
        for x in (-2.4, 2.4):
            b(x, -2.229, 0.114, 0.451, 1.171, 6.274, RM)
        b(0, -3.331, 5.942, 9.255, 5.477, 0.312, DK)
        b(0, -3.331, 6.208, 9.363, 5.533, 0.143, RM)
        for i in range(4):
            b(0, -3.671 - i * 0.431, 0.097, 9.917, 0.471, 0.114 * (4 - i), RM)
        for t in [-1, 1]:
            u = t * 15.213
            for x in steps(-19.603, 19.603, 8):
                box(122 + x, 486 + u, 65.225, 0.714, 0.798, 4.732, "幕墙 · 立砖")
            box(122, 486 + u, 69.213, 40.061, 0.856, 0.881, BROWN)
            box(122, 486 + u, 70.069, 40.261, 1.006, 0.124, SS)
            for i in steps(-11.319, 11.319, 5):
                box(122 + t * 19.62, 486 + i, 65.328, 0.793, 0.724, 4.669, "幕墙 · 立砖")
            box(122 + t * 19.62, 486, 69.213, 0.838, 30.902, 0.882, BROWN)
            box(122 + t * 19.62, 486, 70.071, 1.028, 31.114, 0.124, SS)
            b(15.913 * t, -1.421, 65.294, 1.504, 1.989, 4.681, BROWN)
        b(0, -1.532, 69.241, 33.335, 1.969, 0.847, BROWN)
        b(0, -1.532, 70.061, 33.514, 2.084, 0.142, SS)
        b(-12.78, -2.557, 40.846, 1.63, 0.157, 1.565, "sign")
        for i, k in enumerate("25"):
            glyph(k, p(-13.094 + i * 0.671, -2.657, 41.59), (0, 1, 0), (0, 0, 1), 0.838, 0.061, W)
    # The box to the south has a recessed central lightwell, two banks of service plant and raked solar arrays.
    select_faces(
        lab,
        lambda a, b, p, t: (
            (a[:, 2] > 26.568)
            & (p[:, 0] > 111.93)
            & (p[:, 0] < 154.13)
            & (p[:, 1] > 407.17)
            & (p[:, 1] < 446.79)
            & (t != "roof")
        ),
    )
    with group("北区实验楼 | 窗洞、采光井和光伏排", P):
        box(133, 427, 26.573, 42.622, 40.201, 0.022, BLACK)
        p, b = anglebox(154.271, 427, pi / 2)
        b(0, -0.774, 0.156, 40.519, 1.986, 26.956, BROWN)
        for v, w1 in [(-11.736, 1.693), (-2.12, 7.672), (11.324, 2.31)]:
            b(v, -1.787, 0.32, w1, 0.119, 25.621, "玻璃 · 背衬")
            for j in range(6):
                z = j * 4.33 + 0.515
                n = 6 if w1 > 5 else 2
                for a in range(n):
                    u = v + (a - (n - 1) / 2) * (w1 - 0.04) / n
                    b(
                        u,
                        -1.893,
                        z + 0.427,
                        (w1 - 0.066) / n - 0.027,
                        0.085,
                        3.262,
                        C(["gl1", "gl3", "gl3", "gl2", "gl4"]),
                    )
                    b(u - (w1 - 0.04) / n * 0.5, -1.932, z + 0.369, 0.041, 0.078, 3.357, SS)
                b(v, -1.996, z + 2.749, w1 - 0.019, 0.114, 0.097, SS)
                b(v, -1.976, z + 3.643, w1 + 0.076, 0.463, 0.536, RM if w1 > 5 else "幕墙 · 立砖")
                b(v, -2.136, z + 0.251, w1 + 0.15, 0.394, 0.186, SS)
                if w1 > 5:
                    rail(p(v - w1 * 0.5, -2.183), p(v + w1 * 0.5, -2.183), z + 0.453, 0.752, SS, 5)
            for sign in (-1, 1):
                b(v + sign * (w1 * 0.5 + 0.081), -1.891, 0.141, 0.161, 0.594, 26.846, "幕墙 · 立砖")
        for u in [-19.956, -18.36, -9.985, -7.648, 2.72, 5.498, 8.847, 13.08, 15.364, 17.639, 19.981]:
            b(u, -1.792, 0.179, 0.243, 0.257, 26.786, "幕墙 · 立砖")
        b(0, -1.13, 27.049, 40.699, 1.923, 0.164, RM)
        for i in range(2):
            yy = 407.15 + i * 39.7
            box(133.114, yy, 26.362, 42.678, 0.436, 1.219, BROWN)
            box(133.114, yy, 27.564, 42.707, 0.529, 0.094, RM)
        box(129.324, 424.93, 26.591, 27.236, 6.311, 0.055, DK)
        box(129.324, 424.93, 26.638, 26.521, 5.993, 0.511, "玻璃 · 背衬")
        for i in range(15):
            for j in [-1, 1]:
                box(117.007 + i * 1.759, 424.93 + 1.42 * j, 27.14, 1.686, 2.754, 0.041, "gl2")
        for i in [-1, 1]:
            box(129.324, 424.93 + i * 3.14, 26.591, 27.575, 0.221, 1.051, BROWN)
            box(129.324 + i * 13.433, 424.93, 26.591, 0.272, 6.31, 1.066, BROWN)
            box(129.324, 424.93 + i * 3.14, 27.637, 27.614, 0.293, 0.147, AL)
            box(129.324 + i * 13.433, 424.93, 27.648, 0.307, 6.4, 0.148, AL)
        headhouse(119.521, 434.136, 26.599)
        for v in (411.201, 417.214, 443.516):
            for u0 in [123.72, 142.582]:
                solarrow(u0, v, 26.891, 15, 2, tilt=0.111)
        solarrow(139.662, 430.94, 26.893, 18, 2, tilt=0.126)
        for j in range(6):
            x = 117.937 + j * 5.82
            grille(x, 438.721, 26.699, 1.522, 1.241, 0.87)
            grille(x, 420.939, 26.699, 1.438, 1.216, 0.811)
        for v in [437.572, 419.831]:
            tray(115.76, 152.23, v, 26.602)
        for j in [-1, 1]:
            bike_row(158.991, 428.9 + j * 10.111, 15, pi / 2, 0.953)
        for ss in [1, -1]:
            for i in range(8):
                plant(
                    C(["hedge_cam", "hedge_bus", "bred", "hedge_cam"]),
                    157.397,
                    428.9 + ss * (6.24 + 1.26 * i),
                    0.114,
                    0.979,
                    cat=P,
                )


def residence():
    # Do not recolour shared meshes outside the first residential quarter.
    buildings = [
        o
        for o in S.objects
        if o.name.startswith("学生公寓 | 6层") and 382 < o.location.x < 565 and 547 < o.location.y < 692
    ]
    assert len(buildings) == 6, len(buildings)
    src = buildings[0]
    mesh = src.data.copy()
    mesh.name = "生活一区 · 白墙开窗与赭色坡檐"
    for o in buildings:
        assert o.data.name == "学生公寓 | 6层 cityblue"
        o.data = mesh
    glass(
        src,
        {
            "cityblue": "生活区 · 外墙",
            "lime": RM,
            "whitewall": "生活区 · 楼芯",
            "baffle": "屋面 · 红陶瓦",
            "slate": "屋面 · 红陶瓦",
            "roof": BLACK,
        },
    )
    with group("生活一区 | 窗套、护栏及斜面集热板", DORM):
        for o in buildings:
            cx, cy, z = o.matrix_world.translation
            angle = o.matrix_world.to_euler().z
            sx, sy, sz = o.matrix_world.to_scale()
            if abs(sz - 1) > 0.001:
                raise ValueError("Unexpected residential height")
            f, g = anglebox(cx, cy, angle)

            def p(x, y, h=None):
                return f(x * sx, y * sy, h)

            def b(x, y, h, w, d, height, k):
                g(x * sx, y * sy, h, w * sx, d * sy, height, k)

            # Local coordinates in the reused dormitory prototype.
            def P(x, y, h):
                return p(x, y, z + h)

            for side in (-1, 1):
                for i in range(16):
                    x = (i - 7.5) * 3.64
                    for j in range(6):
                        h = j * 3.47 + z
                        b(x, side * 9.883, h + 2.851, 2.897, 0.258, 0.132, W)
                        b(x - 0.65 * side, side * 9.91, h + 0.678, 0.061, 0.093, 2.16, AL)
                        for s in [-1, 1]:
                            b(x + 1.382 * s, side * 9.841, h + 0.592, 0.124, 0.288, 2.385, W)
                        if (i % 4 in (2, 3) and side < 0) or ((15 - i) % 5 == 0 and side > 0):
                            b(x, side * 10.971, h + 1.311, 3.546, 0.051, 0.063, SS)
                            for k in range(8):
                                b(x + (k - 3.5) * 0.455, side * 10.973, h + 0.438, 0.025, 0.047, 0.916, AL)
                        if i % 4 == 0:
                            b(x + side * 1.592, side * 10.161, h + 0.063, 0.091, 0.118, 3.531, "pipe")
                    if i % 2 == 0:
                        b(x + 1.804, side * 10.205, z + 0.181, 0.259, 0.421, 20.541, RM)
                    if i % 3 == 0 and side < 0:
                        b(x, -10.151, z + 2.943, 3.462, 1.575, 0.132, C(["oxblood", SS, DK]))
                for step in range(15):
                    v0 = 4.913 + step * 0.403
                    zz = 24.383 - 0.231 * v0
                    q(
                        P(-31.064, v0 * side, zz),
                        P(31.064, v0 * side, zz),
                        P(31.064, (v0 + 0.42) * side, zz - 0.091),
                        P(-31.064, (v0 + 0.42) * side, zz - 0.091),
                        "屋面 · 红陶瓦",
                    )
                    tube(P(-31.011, side * v0, zz), P(31.011, side * v0, zz), 0.035, RIB, 5)
                b(0, side * 11.023, z + 21.171, 62.207, 0.239, 0.462, W)
            for x in [-30.38, 30.38]:
                for i in [-1, 1]:
                    for k in range(3):
                        b(
                            x + (1 if x > 0 else -1) * 0.44,
                            (7.975 + k * 0.621) * i,
                            z + 0.071,
                            0.411,
                            0.365,
                            21.115,
                            W,
                        )
                b(x, 0, z + 21.208, 0.504, 20.414, 0.263, RM)
            # Flushed south-facing PV panels, span between the existing roof beams.
            for i in range(20):
                x = (i - 9.5) * 1.27 + 2.22

                def pv(dx, h):
                    return P(x + dx * 1.27, h, 24.536 + 0.237 * h)

                for j in range(2):
                    y0 = -4.931 + 2.396 * j
                    q(pv(-0.49, y0), pv(0.49, y0), pv(0.49, y0 + 2.371), pv(-0.49, y0 + 2.371), "solar")
                    tube(pv(-0.5, y0), pv(-0.5, y0 + 2.39), 0.031, AL, 5)
                    tube(pv(-0.5, y0), pv(0.5, y0), 0.019, AL, 5)
                    tube(pv(0, y0), pv(0, y0 + 2.39), 0.012, SS, 5)
            if cy < 590:
                for x in (-10, 15):
                    bike_row(*p(x, -13.521), 15, angle, 0.9)


def clockgarden():
    # Keep the calibrated numeral ring and all inscription outlines.
    t = get("宝铎楼 | 四面钟盘")
    colorbrick("宝铎 · 深绛陶砖", "934731", "853E31", "946450", 0.238, 0.071)
    override(t, {"宝铎 · 细缝陶土面砖": "宝铎 · 深绛陶砖"})

    def trim(k, x, y, z):
        r = np.hypot(x - 302, y - 271)
        if k in ("bbus", "bred", "bpla", "young", "bcam"):
            return (r < 16.229) | ((x > 248) & (x < 276) & (abs(y - 271) < 12))
        if k in ("lamps", "lampt"):
            return (x > 253) & (x < 276) & (abs(y - 271) < 13.43)
        return None

    adjust_points(trim)
    with group("宝铎楼 | 环形绿篱、塔下树池与灯座", Z):
        x = 302
        y = 271
        # Reveal the foot of the limestone plinth and plant out the verge.
        ring(x, y, 0.213, 16.774, 0.391, 0.155, "宝铎 · 浅色石灰岩", n=144)
        ring(x, y, 0.33, 16.344, 0.647, 0.081, "soil", n=144)
        ring(x, y, 0.347, 5.902, 0.556, 0.051, "宝铎 · 浅色石灰岩", n=76)
        for j in range(127):
            a = tau * j / 127
            plant(
                "hedge_cam" if j % 5 else "hedge_bus",
                x + 16.328 * cos(a),
                y + 16.328 * sin(a),
                0.388,
                (0.706, 0.814, U(0.416, 0.553)),
                a,
                Z,
            )
        for j in range(50):
            a = tau * j / 50
            r = U(6.795, 8.088)
            s = U(0.76, 1.348)
            plant(
                C(["bpla", "bcam", "bcam", "bbus"]),
                x + r * cos(a),
                y + r * sin(a),
                0.347,
                (1.16 * s, 1.04 * s, s),
                a,
                Z,
            )
        for j in range(12):
            a = tau * (j + 0.451) / 12
            r = 12.462
            xx = x + r * cos(a)
            yy = y + r * sin(a)
            plant("young", xx, yy, 0.344, U(0.261, 0.41), a, Z)
            cyl(xx, yy, 0.351, 0.48, 0.016, "soil", 16)
            for i in range(3):
                t0 = tau * i / 3 + a
                tube(
                    (xx + 0.58 * cos(t0), yy + 0.58 * sin(t0), 0.324),
                    (xx + 0.061 * cos(t0), yy + 0.061 * sin(t0), 1.524),
                    0.029,
                    "wood",
                    6,
                )
            for j0 in range(3):
                plant("tuft2", xx + U(-0.34, 0.34), yy + U(-0.34, 0.34), 0.349, U(0.45, 0.86), cat=Z)
        for j in range(16):
            a = tau * (j + 0.5) / 16
            p, b = anglebox(x, y, a)
            b(5.86, 0, 0.377, 0.32, 0.429, 0.123, DK)
            b(5.87, 0, 0.488, 0.244, 0.339, 0.028, "silklamp")
        for i in range(4):
            p, b = anglebox(x, y, i * pi / 2)
            for u in [-2.452, 2.452]:
                b(u, -2.81, 17.385, 0.123, 0.21, 0.194, SS)
                b(u, -2.815, 17.534, 0.097, 0.189, 0.069, "silklamp")
            # Limestone drip cap below each clock chamber.
            b(0, -2.543, 18.007, 5.421, 0.468, 0.14, "宝铎 · 白石线脚")
            b(0, -2.387, 23.402, 5.071, 0.325, 0.106, "宝铎 · 浅色石灰岩")
            for j in range(9):
                b((j - 4) * 0.544, -2.657, 17.889, 0.216, 0.196, 0.12, "宝铎 · 白石线脚")
    with group("宝铎楼 | 西口路桩、车棚和停车线", Z):
        box(263.284, 271, 0.045, 28.821, 25.225, 0.067, "广场 · 暖石3")
        for i in range(14):
            for j in range(12):
                box(
                    250.285 + i * 1.962,
                    271 + (j - 5.5) * 2.071,
                    0.114,
                    1.959,
                    2.058,
                    0.008,
                    C(["广场 · 暖石1", "广场 · 暖石3", "广场 · 暖石3"]),
                )
        for i in range(7):
            yy = 271 + (i - 3) * 1.689
            cyl(274.701, yy, 0.127, 0.182, 0.126, "libash", 10, 0.129)
            cyl(274.701, yy, 0.241, 0.117, 0.709, SS, 12, 0.091)
            cyl(274.701, yy, 0.757, 0.119, 0.077, "yellow", 12)
        for s in [-1, 1]:
            xx = 265.713
            yy = 271 + s * 6.545
            box(xx, yy, 0.108, 17.238, 2.24, 0.206, "libash")
            box(xx, yy, 0.302, 17.418, 2.374, 0.093, RM)
            box(xx, yy, 0.39, 16.83, 2.151, 0.069, "soil")
            for i in range(18):
                for j in [-1, 1]:
                    plant(
                        C(["hedge_cam", "hedge_pla", "hedge_bus"]),
                        xx - 7.993 + i * 0.928,
                        yy + j * 0.457,
                        0.423,
                        U(0.806, 1.098),
                        cat=Z,
                    )
            for i in range(4):
                plant("bbus", xx + (i - 1.5) * 3.916, yy, 0.455, U(0.736, 1.191), cat=Z)
            y1 = 271 + s * 9.461
            box(264.038, y1, 0.121, 20.698, 2.474, 0.009, "teal")
            for i in range(26):
                box(254.173 + i * 0.788, y1, 0.133, 0.033, 2.38, 0.003, "paint")
            bike_row(261.753, y1, 19)
            bike_row(272.029, y1, 6)
            for x in [255.211, 275.148]:
                cyl(x, y1 + s * 1.965, 0.137, 0.078, 3.775, SS, 10)
                cyl(x, y1 + s * 1.965, 3.916, 0.413, 0.135, DK, 18, 0.386)
                cyl(x, y1 + s * 1.965, 3.858, 0.322, 0.066, "silklamp", 16)
            for i in [0, 1, 2, 3]:
                xx = 255.918 + i * 4.264
                person(xx, 271 + s * U(2.177, 4.583), 0.136)
            box(248.314, 273 + s * 7.991, 0.142, 8.891, 1.82, 0.33, "tread")
            for i in range(9):
                plant("hedge_cam", 244.737 + i * 0.921, 273 + s * 7.991, 0.463, U(0.62, 1.019), cat=Z)


def silk():
    o = get("丝绸博物馆 | 双丝馆徽")
    # Keep the five original full-size characters, framing and double-丝 mark.
    # The earlier coating was too wavy. Reduce normal variation, leave sky and interior as separate lobes.
    lut = {}
    for k in ["silkcurtglass", "silkglass", "silksage", "silkpearl", "silksky", "silksky2", "silklobby"]:
        tag = "展厅 · " + k
        v = clone(tag, k)
        lut[k] = tag
        for n in v.node_tree.nodes:
            if n.type == "BUMP":
                n.inputs["Strength"].default_value = 0.214
                n.inputs["Distance"].default_value = 0.0044
            if n.type == "BSDF_TRANSPARENT":
                pin = n.inputs[0]
                if not pin.is_linked:
                    r, g, b, _ = pin.default_value
                    pin.default_value = (r * 0.702, g * 0.749, b * 0.868, 1)
            if n.type == "BSDF_GLOSSY":
                if not n.inputs[0].is_linked:
                    n.inputs[0].default_value = (0.769, 0.849, 0.921, 1)
    lut["silkcurtain"] = "展厅 · 木灰帘"
    clone(lut["silkcurtain"], "silkcurtain", "4A4846", 0.412, 0.59, 0.08)
    override(o, lut)
    for i, (lo, hi) in enumerate([("C4B8AE", "D9D5C7"), ("979086", "BEBCB4"), ("B3ADA4", "C8C9C4")]):
        patterned("展馆 · 场地%d" % i, "tread", lo, hi, 0.446, 0.668, 0.824, 0.027, 0.003)
    with group("丝绸博物馆 | 菱格铺装与外廊细节", M):
        orig, bb = anglebox(-113, 72, -0.61)
        cen = orig(50.9, 0)
        p, b = anglebox(*cen, pi * 0.5 - 0.61)
        foot = p(1.31, -16.38)
        b(1.024, -13.716, 0.003, 27.648, 18.288, 0.155, "展馆 · 场地2")
        for side in (-1, 1):
            b(1.024 + side * 15.36, -9.144, 0.003, 3.072, 12.573, 0.155, "展馆 · 场地2")
        # Square-set stone forecourt with a terracotta cross grid beyond the entrance.
        for ix in range(-16, 18):
            for j in range(-20, -3):
                xx = (ix + 0.5) * 1.024
                yy = (j + 0.5) * 1.143
                if abs(xx) > 14 and yy < -15.5:
                    continue
                bbk = C(["展馆 · 场地0", "展馆 · 场地2", "展馆 · 场地0", "展馆 · 场地1"])
                if j in (-9, -10):
                    bbk = "展馆 · 场地0"
                b(xx, yy, 0.161, 1.021, 1.132, 0, bbk)
                if ix % 5 == 0:
                    b(
                        xx - 0.51,
                        yy,
                        0.163,
                        0.173,
                        1.144,
                        0.006,
                        "中轴 · 砂岩片" if "中轴 · 砂岩片" in D.materials else "玫红 · 米石2",
                    )
                if (j + 3) % 4 == 0:
                    b(xx, yy - 0.551, 0.163, 1.038, 0.186, 0.009, "玫红 · 米石2")
        ring(*foot, 0.153, 6.437, 0.31, 0.254, RM, n=76)
        ring(*foot, 0.399, 6.414, 0.366, 0.097, "馆前 · 浅蔷薇石", n=76)
        cyl(*foot, 0.209, 6.263, 0.269, "soil", 76)
        for k in range(5):
            n = 15 + 9 * k
            r = 1.047 + 1.097 * k
            for i in range(n):
                a = tau * (i + 0.182 * (k % 2)) / n
                plant(
                    "bed" + str(2 if k < 3 else 0 if k == 3 else 1),
                    foot[0] + r * cos(a),
                    foot[1] + r * sin(a),
                    0.474,
                    (1.141, 1.159, 0.791),
                    a,
                    M,
                )
        for s in (-1, 1):
            for i in range(3):
                xx = s * (13.711 + i * 2.263)
                yy = -6.413 + 0.316 * i
                cyl(*p(xx, yy), 0.129, 1.141, 0.246, RM, 22)
                cyl(*p(xx, yy), 0.375, 0.994, 0.031, "soil", 22)
                plant("bbus", *p(xx, yy), 0.392, U(0.77, 1.235), cat=M)
            for j in range(4):
                b(11.68 * s, -19.17 + j * 1.786, 0.174, 1.695, 0.37, 0.205, RM)
                b(11.68 * s, -19.17 + j * 1.786, 0.369, 1.725, 0.392, 0.061, "wood")
            for j in range(2):
                xx = s * (9.178 + j * 5.78)
                person(*p(xx, -14.418), 0.174)
            for n in range(9):
                t = s * (0.332 + n * 0.062)
                xc, yc = orig(60.68 * cos(t), 43.671 * sin(t))
                plant(C(["bbus", "bcam", "bpla"]), xc, yc, 0.092, U(0.686, 1.206), cat=M)
        for i in range(11):
            ang = 0.364 + i * 0.069

            def P0(r, z):
                return (*orig((50.92 + r) * cos(ang), (32.328 + r) * sin(ang)), z)

            tube(P0(0.135, 13.086), P0(0.135, 20.419), 0.044, AL, 8)
        for f0, f1 in [(0.068, 1.203), (-1.203, -0.068)]:
            for z in [12.79, 17.814, 18.238, 18.586, 18.912, 19.241, 20.337]:
                pts = [
                    (*orig((51.048 + 0.033) * cos(a), (32.455 + 0.046) * sin(a)), z)
                    for a in steps(f0, f1, 35)
                ]
                path(pts, 0.048 if z < 17.91 else 0.032, AL, 6)
        for xx in [-17.624, 17.624]:
            b(xx, -11.682, 0.121, 1.861, 1.638, 0.152, "libash")
            b(xx, -11.682, 0.274, 1.652, 1.466, 0.049, "soil")
            plant("young", *p(xx, -11.682), 0.325, 0.551, cat=M)
        for j in range(8):
            x = -70.3 + j * 0.871
            y = 13.751 - (x + 60.4) * 0.241
            box(x, y, 0.069, 0.427, 7.687, 0.018, "paint", -0.243)
        for i in range(16):
            xx = -61.836
            yy = 13.561 + i * 0.488 - 3.725
            box(xx, yy, 0.06, 0.378, 0.488, 0.073, "yellow" if i % 2 else DK, 0.034)
        bike_row(-50.766, 20.934, 10, 0.02, 0.93)
        for x in [-49.172, -46.641]:
            cyl(x, 20.247, 0.118, 0.086, 1.22, SS, 10)
            cyl(x, 21.247, 0.117, 0.089, 1.212, SS, 10)


def build():
    make()
    labroof()
    activity()
    north()
    residence()
    clockgarden()
    silk()
