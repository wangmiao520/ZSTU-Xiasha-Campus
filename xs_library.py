"""Xiasha library envelope. Keep the base geometry behind the reclad fronts. MIT."""

from xs_detail import *


def canopy():
    removeone("图书馆 | 立体馆名")
    removeone("图书馆 | 门廊锌板")
    lower = get("图书馆 | 门厅")
    override(
        lower,
        {"日影 · 棕铜": SAT, "锌灰 · 银边": ALU, "窗格 · gl5": SILT, "窗格 · gl3": DGL, "窗格 · gl2": DGL},
    )
    with group("馆前 | 弧檐、金属包边与防水卷材", LIB):

        def front(x):
            return 315.967 - 0.00451 * x * x

        # Bowed blade fascia, radial soffit seams and bitumen felt laid in 1 m rolls.
        X = 26.78
        for i in range(48):
            x, X2 = [(k / 24 - 1) * X for k in (i, i + 1)]
            y, Y = front(x), front(X2)
            poly([(x, y), (X2, Y), (X2, 317.08), (x, 317.08)], 17.317, 1.26, SAT)
            stripe((x, y - 0.016), (X2, Y - 0.016), 17.325, 0.099, C(WM), 0.428)
            stripe((x, y - 0.036), (X2, Y - 0.036), 17.783, 0.1, SAT, 0.748)
            stripe((x, y - 0.109), (X2, Y - 0.109), 17.737, 0.144, SS, 0.05)
            stripe((x, y - 0.099), (X2, Y - 0.099), 18.508, 0.118, DK, 0.081)
            stripe((x, y - 0.138), (X2, Y - 0.138), 18.599, 0.255, ALU, 0.098)
            box(x, y - 0.094, 17.319, 0.027, 0.053, 1.28, "warmjoint")
            stripe((x, y + 0.2), (x, 317.55), 17.31, 0.026, SS, 0.06)
            poly([(x, y - 0.067), (X2, Y - 0.067), (X2, 341.66), (x, 341.66)], 18.576, 0.1, FELT)
            stripe((x, y + 0.16), (x, 341.68), 18.676, 0.038, "charcoal", 0.004)
        for i in range(4):
            box(0, 319.0 + i * 5.72, 18.676, 53.48, 0.031, 0.0035, FELT)
        for s in [-1, 1]:
            x = s * 26.76
            y = front(x)
            box(x, (y + 341.66) / 2, 17.374, 0.19, 341.66 - y, 1.298, SAT)
            box(x, (y + 341.64) / 2, 18.633, 0.299, 341.66 - y, 0.115, ALU)
            for i in range(3):
                x = s * (5.02 + i * 6.3)
                y = 334.78 - 0.0055 * x * x
                box(x, y, 18.653, 3.82, 3.63, 0.249, DK)
                box(x, y, 18.887, 3.984, 3.75, 0.109, ALU)
                box(x, y, 18.991, 3.829, 3.63, 0.066, "玻璃 · 天光")
                for u in (-1, 0, 1):
                    box(x + u * 1.89, y, 19.036, 0.071, 3.62, 0.045, ALU)
                    box(x, y + u * 1.8, 19.038, 3.839, 0.07, 0.049, ALU)
        box(0, 341.43, 18.63, 53.62, 0.514, 0.219, DK)
    with group("馆前 | 手书馆名与后撑", LIB):
        for item, x, H, W0 in zip("圖書館", [-3.59, 0, 3.59], [2.14, 2.43, 2.22], [1.903, 1.864, 1.846]):
            y = front(x) + 0.54
            for u in (-0.665, 0.665):
                box(x + u, y, 18.67, 0.263, 0.266, 0.066, DK)
                box(x + u, y, 18.736, 0.058, 0.076, 4.081, SS)
                box(x + u, y + 2.67, 18.67, 0.262, 0.29, 0.076, DK)
                tube((x + u, y, 22.09), (x + u, y + 2.67, 18.727), 0.041, DK, 6)
                tube((x + u, y, 19.365), (x + u, y + 2.67, 18.727), 0.022, SS, 6)
            for z in [18.877, 20.984, 22.58]:
                box(x, y, z, 1.364, 0.059, 0.051, SS)
            mesh_text(SIGN[item], (x, y - 0.053, 20.589), (W0, 0, 0), (0, 0, H), 1, 0.151, GOLD, GILT)
            mesh_text(
                SIGN[item],
                (x, y - 0.198, 20.612),
                (W0 * 0.985, 0, 0),
                (0, 0, H * 0.985),
                1,
                0.027,
                GILT,
                GOLD,
            )
        box(0, 316.503, 19.063, 8.51, 0.062, 0.059, SS)
        for x in [-4.31, -2.9, -0.67, 0.67, 2.9, 4.31]:
            box(x, 316.503, 18.753, 0.12, 0.118, 0.294, DK)


WM = ["银杏 · 荔枝石" + str(j) for j in range(4)]


def stone():
    trg = {"图书馆 · 蔷薇花岗岩": WALL}
    for j in range(4):
        k = "馆墙 · 石板" + str(j)
        clone(WM[j], k, ["C0AE9E", "C9BFB4", "C0BAB2", "B6ADA6"][j], 0.67, 0.58, 0.015)
        trg[k] = WM[j]
    for o in (get("图书馆 | 弧面主楼"), get("图书馆 | 门厅")):
        override(o, trg)
    for j, k in enumerate(("turreta", "turretb", "turretc", "turretsp")):
        name = "塔窗 · 背衬" + str(j)
        clone(name, k, ["BCC6B9", "D0D3C8", "B6C2BB", "ADB8B1"][j], 0.757, 0.235, 0.21)
        override(get("图书馆 | 弧面主楼"), {k: name})


def frontage():
    stone()
    removeone("图书馆 | 通高玻璃中脊")
    with group("阅览室 | 落地窗、弧廊和布帘", LIB):
        for j in range(12):
            a = (j - 5.5) * 0.074
            p, b = anglebox(79 * sin(a), 265 + 79 * cos(a), -a)
            ismid = j in (5, 6)
            width = 5.76 if ismid else 5.55
            b(0, -2.759, 18.654, 5.841, 0.971, 1.936, WALL)
            for row in range(5):
                z = 20.54 + row * 4.82
                # Floor beams behind the thin face panel and continuous sill flashing.
                b(0, -2.265, z - 0.022, 5.82, 1.179, 4.818, "libash")
                if ismid:
                    y = -3.215
                    b(0, -2.96, z - 0.204, 5.826, 1.57, 0.278, CAP)
                    b(0, -3.735, z - 0.177, 5.869, 0.191, 0.19, ALU)
                    b(0, -3.063, z + 4.033, 5.801, 0.316, 0.716, SILT)
                    study_window(p, b, 0, y, z + 0.072, width, 4.016, 3, U(0.16, 0.69), False, GLS, ALU)
                    for h in [0.215, 0.365, 0.518, 0.673, 0.838, 1.015]:
                        b(0, -3.662, z + h, 5.758, 0.052, 0.032 if h < 1 else 0.075, ALU)
                    for x in steps(-2.833, 2.833, 6):
                        b(x, -3.684, z + 0.068, 0.055, 0.071, 0.979, ALU)
                    b(0, y - 0.063, z + 0.893, width, 0.15, 0.075, ALU)
                    b(0, y - 0.097, z + 3.978, width, 0.175, 0.087, ALU)
                else:
                    y = -3.153
                    for z1, h in [(z - 0.097, 1.067), (z + 3.99, 0.73)]:
                        plate(p, b, 0, y + 0.041, z1, 5.689, h, C(WM), "warmjoint", 3, 1, 0.241)
                    b(0, -3.413, z + 0.946, 5.643, 0.206, 0.126, ALU)
                    f = 0.6 if row == 1 else 0.889
                    study_window(
                        p,
                        b,
                        0,
                        y,
                        z + 1.006,
                        width,
                        2.981,
                        6,
                        C([f, 1, 0.983, 0.97, 1, 0.905, 1, 0.639, 0.277 if row < 3 else 0.85]),
                        True,
                        GLS,
                        ALU,
                        R() < 0.07,
                    )
                    b(0, y - 0.073, z + 4.006, width, 0.193, 0.107, ALU)
                    b(0, -3.023, z - 0.186, 5.807, 2.042, 0.21, CAP)
                    b(0, -4.052, z - 0.186, 5.877, 0.063, 0.181, W)
                    for x in (-2.68, 2.68):
                        b(x, -3.116, z - 0.056, 0.115, 0.365, 4.841, SAT)
            # Double-height stack reading room. Louvres sit behind tinted panes.
            z = 44.607
            b(0, -2.57, z, 5.841, 0.739, 9.951, DGL)
            for h in steps(z + 0.38, 54.41, 31):
                b(0, -3.044, h, 5.592, 0.139, 0.054, SS)
            for x in steps(-2.752, 2.752, 6):
                b(x, -3.211, z, 0.069, 0.228, 9.932, ALU)
            for h in steps(z + 0.211, 54.42, 3):
                b(0, -3.206, h, 5.63, 0.219, 0.087, SS)
            pane(p, 0, -3.151, z, 5.61, 9.86, GLS)
            for h in (z, 54.436):
                b(0, -3.414, h - 0.157, 5.774, 1.155, 0.308, CAP)
            plate(p, b, 0, -3.17, 54.58, 5.706, 2.702, C(WM), "warmjoint", 5, 3, 0.907)
            b(0, -3.585, 57.24, 5.722, 0.449, 0.155, CAP)
    with group("阅览室 | 分段铝包圆柱、转角与双塔", LIB):
        for j in range(13):
            a = (j - 6) * 0.074
            x, y = 75.47 * sin(a), 265 + 75.47 * cos(a)
            if j == 6:
                box(0, 340.604, 18.84, 0.139, 0.265, 35.685, ALU)
                continue
            fluted(x, y, 18.54, 35.892, 0.51, SAT, 32)
            for i in range(6):
                cyl(x, y, 20.312 + i * 4.82, 0.542, 0.229, ALU, 32)
        for s in [-1, 1]:
            a = s * 0.506
            p, b = anglebox(77 * sin(a), 265 + 77 * cos(a), -a)
            for i in range(10):
                z = 6.2 + i * 4.82
                b(0, -2.512, z - 0.106, 9.136, 0.428, 0.236, CAP)
                b(0, -2.712, z + 0.119, 9.149, 0.163, 0.04, ALU)
            # Close the return around the projecting library pilaster.
            b(-s * 4.416, -1.83, 1.855, 0.474, 2.311, 55.304, WALL)
            a = s * 0.596
            X = 82 * sin(a) + s * 4.1 * cos(a)
            Y = 265 + 82 * cos(a) - s * 4.1 * sin(a)
            for j in range(10):
                z = 0.41 + 4.64 * j
                ring(X, Y, z + 0.78, 5.587, 0.221, 0.118, ALU, n=64)
                ring(X, Y, z + 4.063, 5.579, 0.22, 0.132, CAP, n=64)
                for i in range(28):
                    a = tau * (i + 0.5) / 28
                    p, b = anglebox(X + 5.49 * cos(a), Y + 5.49 * sin(a), a + 0.5 * pi)
                    if (i + 3 * j + s * 3) % 6 == 0 and j % 3 != 2:
                        continue
                    if R() > 0.1:
                        cloth(p, 0, 0.017, z + 1.059, 1.169, 2.884, C(GAUZE[1:]), 6)
                    pane(p, 0, -0.052, z + 0.995, 1.219, 2.941, MIR)
                    b(-0.603, -0.047, z + 0.98, 0.053, 0.086, 3.015, ALU)
            for h, R1, t, m in [
                (46.732, 5.672, 0.239, ALU),
                (46.98, 5.49, 0.282, WALL),
                (47.24, 5.554, 0.167, ALU),
                (47.399, 5.466, 1.47, WALL),
                (48.825, 5.68, 0.217, CAP),
                (49.043, 5.669, 0.061, SS),
            ]:
                cyl(X, Y, h, R1, t, m, 64)
            for i in range(28):
                a = tau * i / 28
                box(X + 5.47 * cos(a), Y + 5.47 * sin(a), 47.389, 0.019, 0.02, 1.477, "warmjoint", a)
    with group("阅览室 | 檐顶镂空石框与检修横杆", LIB):
        for i in range(15):
            a = (i - 7) * 0.042
            p, b = anglebox(82.4 * sin(a), 265 + 82.4 * cos(a), -a)
            b(0, -0.284, 57.117, 3.649, 0.935, 1.122, WALL)
            b(0, -0.271, 59.449, 3.641, 0.923, 0.623, WALL)
            for k in [0, 1, 2, 3]:
                b(-1.74 + k * 0.887, -0.759, 57.15, 0.023, 0.031, 1.043, "warmjoint")
                b(-1.74 + k * 0.887, -0.759, 59.493, 0.023, 0.017, 0.891, "warmjoint")
            b(0, -0.113, 58.914, 3.465, 0.079, 0.065, SS)
            if i in [0, 1, 13, 14]:
                plate(p, b, 0, -0.666, 57.128, 3.458, 3.227, C(WM), "warmjoint", 3, 3, 0.277)
        cyl(0, 349.28, 57.069, 0.058, 7.214, SS, 10)
        cyl(0, 349.28, 64.256, 0.027, 1.912, SS, 9)
    canopy()
