"""The two building sites visible in the 2026 reference. No proposed finished façades."""

from math import ceil, pi

from campus_core import (
    C,
    U,
    adjust_points,
    anglebox,
    box,
    collect,
    cyl,
    get,
    group,
    override,
    path,
    patterned,
    steps,
    tube,
)

SCI = "56 · 科研实验楼工地"
PRE = "56 · 旧球场"
DOR = "56 · 生活一区五号楼工地"
HALL = "52 · 游泳馆"
Y = "塔机 · 金橘漆"
Y2 = "塔机 · 梨黄漆"
WH = "骨白 · 金属"
Z = "锌灰 · 银边"
DARK = "深青 · 氟碳"
FOG = "铝板 · 浅雾"
WOOD = "工地 · 覆膜模板"
CON = "工地 · 现浇混凝土"
TIE = "工地 · 钢筋锈迹"
B = "工地 · 密目网"
B2 = "工地 · 防护围挡"
S1 = "工地 · 镀锌管"
S2 = "工地 · 镀锌斜撑"
PA = "工地 · 帷幕阴影"


def paint():
    for name, lo, hi in (
        (Y, "D67618", "EB9A32"),
        (Y2, "CB6715", "E9A840"),
        (TIE, "683C28", "986747"),
        (B2, "3A728F", "4889A1"),
        (S1, "827666", "BEBAB1"),
        (S2, "A5998C", "D7CFC3"),
    ):
        patterned(name, "steel", lo, hi, 0.431, 0.499, 0.971, 0.184, 0.002)
    patterned(WOOD, "concrete", "885639", "BE8F62", 0.847, 0.751, 0.938, 0.016, 0.004)
    patterned(CON, "concrete", "7D7972", "A59986", 0.79, 0.817, 0.617, 0.009, 0.0044)
    patterned(B, "slate", "136576", "3F8C95", 0.15, 0.896, 0.947, 0.029, 0.008)
    patterned(PA, "slate", "0D3543", "1E4D5F", 0.16, 0.912, 0.926, 0.026, 0.004)
    patterned("工地 · 堆土", "soil", "8F7257", "A57B5A", 0.357, 0.92, 0.746, 0.02, 0.009)
    patterned("泳馆 · 白灰直立缝", "silver", "B5B2AA", "DFDED6", 0.384, 0.527, 0.958, 0.19, 0.003)


def crane(x, y, z, angle, reach, number, cat):
    with group("塔式起重机 | " + number, cat):
        p, b = anglebox(x, y, angle)
        b(0, 0, 0.032, 5, 5, 1, CON)
        for s in (-1, 1):
            for j in (-1, 1):
                b(s * 0.938, j * 0.938, 0.86, 0.504, 0.504, 0.47, "steel")
                b(s * 0.938, j * 0.938, 1.19, 0.195, 0.195, z - 1.19, Y)
                tube(p(s * 1.84, j * 1.84, 0.68), p(s * 0.959, j * 0.959, 3.15), 0.113, Y2, 5)
        count = round((z - 1.1) / 2.56)
        for k in range(count):
            z0 = 1.1 + (z - 1.1) * k / count
            z1 = 1.1 + (z - 1.1) * (k + 1) / count
            m = Y if k % 3 else Y2
            for s in (-1, 1):
                b(s * 0.931, 0, z0, 0.135, 1.88, 0.126, m)
                b(0, s * 0.931, z0, 1.88, 0.135, 0.126, m)
                n = s * (-1 if k % 2 else 1)
                tube(p(s * 0.937, n * 0.929, z0), p(s * 0.937, -n * 0.929, z1), 0.067, m, 6)
                tube(p(n * 0.929, s * 0.937, z1), p(-n * 0.929, s * 0.937, z0), 0.067, m, 6)
                b(0.531 * s, -0.31, z0, 0.048, 0.062, z1 - z0, Y2)
            for j in range(6):
                b(0, -0.31, z0 + j * (z1 - z0) / 6, 1.076, 0.045, 0.036, Y2)
        cyl(x, y, z - 0.31, 1.7, 0.286, DARK, 16)
        cyl(x, y, z, 1.57, 0.741, Y, 16)
        b(0, 0, z + 0.63, 5.521, 4.48, 0.57, Y)
        b(1.1, -1.671, z + 1.173, 2.351, 1.622, 2.038, Y2)
        b(1.13, -1.7, z + 1.737, 2.42, 1.677, 1.305, "gl1")
        b(1.13, -1.7, z + 3.063, 2.656, 1.858, 0.16, Y)
        for i in (-1, 1):
            for j in (-1, 1):
                b(1.13 + i * 1.165, -1.7 + j * 0.768, z + 1.359, 0.078, 0.182, 1.715, Y)
        for c in (-1, 1):
            b(-8.1, c * 1.184, z + 1.11, 14.542, 0.197, 0.517, Y2)
            b(-7.945, c * 1.158, z + 2.609, 14.584, 0.055, 0.078, Y)
            for j in range(12):
                b(-1.331 - j * 1.227, c * 1.158, z + 1.587, 0.056, 0.056, 1.066, Y2)
        b(-8.12, 0, z + 1.2, 14.877, 2.298, 0.291, S2)
        for j in range(6):
            b(-14.858 + j * 0.592, 0, z + 0.537, 0.562, 2.04, 2.717, CON)
        b(-8.157, 0, z + 1.533, 2.135, 1.884, 1.669, Y)
        for y0 in (-0.674, 0.674):
            for v in (-1.454, 1.454):
                tube(p(v, y0, z + 1.11), p(0, y0 * 0.356, z + 8.63), 0.128, Y2, 6)
            for v in (reach * 0.46, reach * 0.896, -13.745):
                tube(p(0, y0 * 0.358, z + 8.482), p(v, y0, z + (2.804 if v > 0 else 1.557)), 0.049, S1, 5)
        for j in range(5):
            b(0, 0, z + 2.97 + j * 1.292, 2.225 - j * 0.479, 1.134 - 0.124 * j, 0.147, Y)
        cyl(x, y, z + 8.61, 0.115, 0.285, "tail", 8)
        n = ceil(reach / 2.06)
        a = reach / n
        for j in range(n):
            low = z + 1.311
            hi = z + 2.79
            mid = j * a + a / 2
            b(mid, 0, hi, a + 0.031, 0.163, 0.162, Y)
            b(mid - a * 0.5, 0, low, 0.109, 1.494, 0.106, Y)
            for s in (-1, 1):
                b(mid, s * 0.687, low, a + 0.03, 0.165, 0.176, Y)
                for dx in (-a * 0.5, a * 0.5):
                    tube(p(mid + dx, s * 0.687, low + 0.047), p(mid, 0, hi + 0.071), 0.068, Y2, 5)
            if j % 3 == 0:
                b(mid, 0, low + 0.068, a, 0.598, 0.06, S2)
        tx = reach * 0.73
        b(tx, 0, z + 0.864, 1.484, 1.725, 0.558, Y)
        for side in (-0.5, 0.5):
            tube(p(tx, side, z + 0.853), p(tx, 0.26 * side, z - 9.446), 0.022, DARK, 5)
        b(tx, 0, z - 9.863, 0.581, 0.631, 0.661, Y2)
        tube(p(tx, 0, z - 9.863), p(tx, 0, z - 10.287), 0.058, DARK, 6)


def frame(cx, cy, w, d, n, stages, tag):
    h = 4.393
    with group("科研实验楼 | " + tag + " · 混凝土楼板与支模", SCI):
        box(cx, cy, 0.169, w, d, 0.271, CON)
        for i in range(stages):
            z = 0.436 + h * i
            for x in steps(cx - w / 2 + 0.39, cx + w / 2 - 0.39, n):
                for y in steps(cy - d / 2 + 0.396, cy + d / 2 - 0.396, 7):
                    box(x, y, z, 0.791, 0.796, h, CON)
                    if i == stages - 1:
                        for t in range(4):
                            cyl(
                                x + 0.211 * (1 if t % 2 else -1),
                                y + 0.227 * (-1 if t < 2 else 1),
                                z + h,
                                0.026,
                                U(0.802, 1.932),
                                TIE,
                                5,
                            )
                box(x, cy, z + h - 0.719, 0.437, d, 0.639, CON)
            for y in steps(cy - d / 2 + 0.396, cy + d / 2 - 0.396, 7):
                box(cx, y, z + h - 0.717, w, 0.426, 0.611, CON)
            box(cx, cy, z + h - 0.344, w, d, 0.344, CON)
            box(cx, cy, z + h - 0.501, w + 0.09, d + 0.084, 0.142, WOOD)
            for x in (cx - 6.747, cx + 6.747):
                box(x, cy, z, 5.442, 9.616, h, CON)
            for side in (-1, 1):
                for j in steps(-d / 2 + 0.337, d / 2 - 0.337, 23):
                    box(cx + side * (w / 2 - 2.144), cy + j, z, 0.107, 0.081, h - 0.126, TIE)
                    box(cx + side * (w / 2 - 0.143), cy + j, z + h - 0.86, 0.605, 0.104, 0.319, WOOD)
            for x in [cx - 11.72, cx + 9.3]:
                box(x, cy, z + h + 0.043, 3.4, 5.18, 0.061, "slate")
        height = stages * h + 0.436
        box(cx, cy, height, w + 0.095, d + 0.084, 0.074, WOOD)
        for i in range(24):
            x = U(cx - w / 2 + 3, cx + w / 2 - 3)
            y = U(cy - d / 2 + 4, cy + d / 2 - 4)
            k = C([S1, S2, CON, WOOD, TIE, "slate"])
            L = U(1.77, 5.492)
            box(x, y, height + 0.087, 1.271, L, 0.61, k)
            if i % 2 == 0:
                for t in range(11):
                    box(x - 0.59 + t * 0.117, y, height + 0.691, 0.066, L + 0.212, 0.065, S1)
        for i in range(43):
            x = cx - w / 2 + 0.5 + (w - 1) * i / 42
            for y in (cy - d / 2, cy + d / 2):
                cyl(x, y, height + 0.056, 0.026, U(0.98, 2.103), TIE, 5)
    with group("科研实验楼 | " + tag + " · 外架与剪刀撑", SCI):
        for side in (-1, 1):
            for rr in (0, pi * 0.5):
                a = rr + (pi if side < 0 else 0)
                l, breadth = (w, d) if rr == 0 else (d, w)
                p, b = anglebox(cx, cy, a)
                v = breadth / 2 + 1.4
                num = round(l / 1.686) + 2
                pitch = (l + 2.84) / num
                end = height + 1.391
                for j in range(num + 1):
                    u = pitch * (j - num / 2)
                    for vv in (v, v - 0.826):
                        b(u, vv, 0.201, 0.077, 0.078, end - 0.201, C([S1, S2, S2]))
                    for lev in range(1, round(end / 1.573)):
                        b(u, v - 0.456, lev * 1.582, 0.058, 1.193, 0.066, S1)
                    if j % 4 == 0 and j + 4 <= num:
                        for i in range(ceil(end / 6)):
                            z1 = min(end, i * 6 + 6.16)
                            if z1 <= i * 6 + 0.233:
                                continue
                            for s in (0, 1):
                                tube(
                                    p(u + s * 4 * pitch, v + 0.059, i * 6 + 0.194),
                                    p(u + (1 - s) * 4 * pitch, v + 0.059, z1),
                                    0.041,
                                    S2,
                                    5,
                                )
                for lev in range(1, ceil(end / 1.576)):
                    for off in [0, -0.878]:
                        b(0, v + off, lev * 1.573, l + 2.911, 0.077, 0.067, S2)
                    if lev % 3 == 0:
                        b(0, v - 0.435, lev * 1.573 - 0.036, l + 2.882, 0.937, 0.086, WOOD)
                b(0, v, end - 0.182, l + 2.824, 0.102, 0.229, Y2)
    if stages > 1:
        with group("科研实验楼 | " + tag + " · 蓝色防护井", SCI):
            x = cx - w / 2 - 1.485
            y = cy + d / 2 - 2.81
            box(x, y, 0.2, 4.084, 8.066, height + 3, B)
            for i in range(6):
                box(x - 2.067, y - 4 + i * 1.6, 0.21, 0.094, 0.093, height + 3.16, PA)
            for i in range(stages + 1):
                box(x, y, 0.194 + i * h, 4.27, 8.149, 0.179, PA)


def science():
    # Keep the displaced red courts in a mutually exclusive collection.
    old = get("东区 | 篮球场")
    layer = collect(PRE)
    if old.name not in layer.objects:
        layer.objects.link(old)
    for other in list(old.users_collection):
        if other != layer:
            other.objects.unlink(old)
    layer.hide_render = True
    layer.hide_viewport = True
    adjust_points(lambda k, x, y, z: (x > 484) & (x < 551.1) & (y > 32) & (y < 175.1))
    with group("科研实验楼 | 围挡、工棚、门架与堆料", SCI):
        for cy, depth in [(69.62, 63.78), (142.96, 60.57)]:
            box(518.02, cy, -0.16, 66.41, depth, 0.378, CON)
            box(518.23, cy, 0.22, 63.18, depth - 0.652, 0.055, "工地 · 堆土")
            for side in [-1, 1]:
                x = 518.02 + side * 33.064
                for j in range(24):
                    if side < 0 and j in (1, 2, 3, 4):
                        continue
                    y = cy + depth * ((j + 0.5) / 24 - 0.5)
                    box(x, y, 0.211, 0.132, depth / 24, 2.658, FOG if j % 7 else B2)
                    box(x, y, 2.788, 0.161, depth / 24, 0.144, B2)
                    box(x, y - depth / 48, 0.213, 0.237, 0.215, 2.699, WH)
                y = cy + side * (depth / 2 - 0.046)
                box(518, y, 0.183, 66.112, 0.098, 2.712, FOG)
                box(518, y, 2.812, 66.346, 0.192, 0.172, B2)
                for x in steps(485, 551, 23):
                    box(x, y, 0.122, 0.149, 0.217, 2.846, WH)
            a = cy - depth * 0.375
            for yy in [a - 5.17, a + 5.17]:
                box(485, yy, 0.148, 0.848, 0.846, 5.572, B2)
            box(485, a, 5.42, 1.071, 11.61, 1.193, B2)
            box(490, a, 0.214, 14.917, 10.631, 0.088, "drive")
            for j in range(7):
                box(545.51, cy - 21 + 7 * j, 0.224, 4.961, 6.821, 3.195, WH)
                box(545.51, cy - 21 + 7 * j, 3.39, 5.124, 7.031, 0.237, B2)
                box(542.953, cy - 21 + 7 * j, 1.67, 0.106, 3.882, 1.02, "gl3")
            for j in range(14):
                x = U(488.11, 492.68)
                y = cy + U(-0.143, 0.386) * depth
                k = C([WOOD, "steel", TIE, "solar", Y2, S1])
                for n in range(4):
                    box(x + 0.255 * n, y, 0.271, 0.244, 3.823, 0.618, k)
    frame(518.438, 142.117, 40.57, 50.322, 5, 4, "北段")
    frame(518.393, 70.963, 39.995, 46.479, 5, 1, "南段")
    crane(537.22, 170.34, 51.46, -2.372, 54.16, "研究楼北", SCI)
    crane(497.188, 42.39, 42.4, 0.623, 44.3, "研究楼南", SCI)


def dorm():
    # The building is still screened by scaffolding in this period, behind the dining hall.
    x = 350.811
    y = 657.86
    w = 43.31
    d = 21.169
    h = 47.81
    adjust_points(lambda k, x, y, z: (x > 322.55) & (x < 376.99) & (y > 642.81) & (y < 673.96))
    with group("一区五号楼 | 施工楼层与青色密目网", DOR):
        box(x, y, -0.14, 51.19, 29.842, 0.345, CON)
        for side in (-1, 1):
            box(x, y + side * 14.668, 0.141, 51.126, 0.178, 2.179, FOG)
            box(x + side * 25.521, y, 0.166, 0.177, 29.143, 2.114, FOG)
        for i in range(14):
            z = 0.235 + 3.395 * i
            box(x, y, z, w - 1.023, d - 1.141, 0.307, CON)
            for u in range(12):
                for v in (-8.696, 0, 8.696):
                    box(x - 20.42 + u * 3.717, y + v, z, 0.693, 0.848, 3.402, CON)
        box(x, y, h - 0.39, w - 1.476, d - 1.478, 0.285, WOOD)
        for j in range(107):
            u = U(-20.842, 20.842)
            v = C([-9.094, 8.986])
            cyl(x + u, y + v, h - 0.128, 0.033, U(0.476, 1.817), TIE, 5)
        for side in (-1, 1):
            a = 0 if side < 0 else pi
            for r in (0, 1):
                p, b = anglebox(x, y, a + r * pi / 2)
                W, H = (w, d) if not r else (d, w)
                for i in range(17 if not r else 8):
                    width = W / (17 if not r else 8)
                    u = -W / 2 + width * (i + 0.5)
                    if r == 0 and i in (2, 3):
                        continue
                    b(u, -H / 2, 0.231, width + 0.018, 0.039, h, B)
                    b(u + width / 2, -H / 2 - 0.07, 0.24, 0.038, 0.053, h, PA)
                    for j in range(15):
                        b(u, -H / 2 - 0.039, 0.24 + 3.395 * j, width, 0.052, 0.078, PA)
                    if not r and i in (4, 9, 12):
                        b(u, -H / 2 - 0.047, 6.0, width, 0.052, 0.412, "oxblood")
                if not r:
                    u = -W / 2 + width * 3
                    b(u, -H / 2 + 0.561, 0.1, width * 2, 0.148, h, "slate")
                    for level in range(14):
                        z = 0.249 + 3.395 * level
                        b(u, -H / 2, z, 5.361, 1.151, 0.32, CON)
                        for j in range(3):
                            b(u, -H / 2 - 0.546, z + 0.338 + j * 0.426, 5.121, 0.065, 0.053, S1)
                        for i in (-1, 1):
                            b(u + i, -H / 2 - 0.529, z, 0.093, 0.083, 3.41, S2)
                    b(-3.56, -H / 2 - 0.346, 0.149, 0.936, 0.714, h, PA)
                b(0, -H / 2 - 0.076, 28.502, W, 0.065, 0.178, S1)
                b(0, -H / 2 - 0.048, h + 0.093, W, 0.119, 0.261, DARK)
        for j in range(28):
            u = U(-18.99, 18.99)
            v = U(-8.74, 8.74)
            box(x + u, y + v, h - 0.101, U(0.441, 2.776), 1.209, U(0.262, 1.188), C([S1, WOOD, TIE, CON]))
    crane(374.178, 657.81, 62.36, pi + 0.079, 51.033, "一区五号楼", DOR)


def swimming():
    # West screen and lamella canopy below the old barrel vault.
    hall = get("游泳馆 | 桁架拱顶")
    override(
        hall,
        {
            "pink": "教学楼 · 浅石带",
            "tint": "玻璃 · 浅青",
            "lime": "泳馆 · 白灰直立缝",
            "aquadark": "玻璃 · 灰蓝",
            "sea": "玻璃 · 天光",
        },
    )
    with group("游泳馆 | 西立面细柱、挑檐和入口", HALL):
        for i in range(36):
            y = 184 + i * 1.883
            box(505.643, y, 3.583, 0.301, 0.174, 6.375, FOG)
            for z in (4.0, 7.854, 9.319):
                box(505.489, y, z, 0.261, 1.89, 0.133, WH)
            box(505.289, y, 9.44, 0.921, 1.912, 0.947, FOG)
        for j in range(6):
            y = 189.352 + j * 10.93
            box(505.554, y, 0.07, 0.571, 0.751, 9.92, "教学楼 · 浅石带")
            box(505.321, y, 0.17, 0.31, 0.328, 9.857, Z)
        for j in [-1, 1]:
            y = 217 + j * 21.16
            box(504.036, y, 0.11, 4.171, 24.11, 0.5, "tread")
            for i in range(4):
                box(501.821 - i * 0.319, y, 0.112, 0.344, 24.097, 0.385 - i * 0.106, "馆前 · 浅蔷薇石")
        box(502.071, 217, 0.141, 7.854, 14.57, 0.556, "tread")
        for i in range(5):
            box(498.024 - 0.316 * i, 217, 0.083, 0.336, 14.567, 0.527 - 0.112 * i, FOG)
        for j in range(9):
            box(505.183, 217 + (j - 4) * 1.2, 0.698, 0.171, 1.168, 3.602, "gl2")
        box(501.71, 217, 4.254, 7.975, 15.957, 0.417, WH)
        for sign in [-1, 1]:
            box(499.0, 217 + sign * 6.999, 0.591, 0.288, 0.298, 3.734, Z)
            for j in (-1, 1):
                tube(
                    (499.0, 217 + sign * 6.999, 2.733),
                    (499.0, 217 + sign * 6.999 + j * 0.884, 4.367),
                    0.068,
                    FOG,
                )
        for i in range(10):
            y = 185.144 + i * 6.931
            if abs(y - 217) < 9:
                continue
            box(504.909, y, 1.238, 0.046, 5.221, 1.787, "gl2")
            for k in range(7):
                box(504.84, y + (k - 3) * 0.862, 1.219, 0.157, 0.041, 1.843, Z)
        for j in range(24):
            y = 183 + j * 2.927
            # Straight standing seams across the pre-existing curved vault.
            if y > 251:
                continue
            for side in (-1, 1):
                a = [(527 + side * v, y, 17.015 - 0.012287 * v * v) for v in steps(4.381, 23.0, 17)]
                path(a, 0.032, FOG, 5)


def build():
    paint()
    science()
    dorm()
    swimming()
