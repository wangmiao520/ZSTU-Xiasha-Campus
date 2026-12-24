"""Rebuild the south and west reveals and parapets on the 25 laboratory block. MIT."""

from xs_detail import *


def build():
    o = get("25号楼 | 格栅塔楼")
    select_faces(
        o,
        lambda a, d, c, t: (
            ((d[:, 1] < 470.586) & (a[:, 1] < 470.072) & (a[:, 2] < 65.441))
            | ((d[:, 0] < 101.816) & (a[:, 0] < 101.564) & (a[:, 2] < 65.44))
            | ((a[:, 2] > 66.421) & (np.abs(c[:, 0] - 122) < 18.11) & (abs(c[:, 1] - 486) < 9.8))
        ),
    )
    east = get("25号楼 | 东立面")
    select_faces(east, lambda a, d, c, t: a[:, 2] > 65.395)
    for ob in [east, o]:
        override(ob, {BROWN: P25, RED: P25, RB: P25, "陶红 · 转角阴面": P25, RM: CAP})
    for heading, n, loc, angle in [("南", 10, (122, 470.023), 0), ("西", 8, (101.54, 486), -pi * 0.5)]:
        p, b = anglebox(*loc, angle)
        span = 4.093 if n == 10 else 4.037
        w = n * span
        with group("实验塔 | " + heading + "向陶板、腰线与窗间墙", LAB):
            # Tile bands are modelled with recessed joints for grazing sunlight.
            for i in range(16):
                z = i * 4.09
                for j in range(n):
                    x = (j + 0.5 - n * 0.5) * span
                    edge = j in [0, 1, n - 1, n - 2]
                    wid = 3.288 if edge else span - 1.067
                    Y = -0.452 if edge else -0.661
                    b(x, -0.16, z, span + 0.016, 0.328, 4.09, P25)
                    if i == 0 and not edge:
                        study_window(
                            p, b, x, Y - 0.213, z + 0.186, span - 1.141, 3.689, 3, 0, False, MIR, DK
                        )
                        b(x, Y - 0.284, 0.156, span - 1.181, 0.207, 0.186, "libash")
                        continue
                    # alternating spandrels and horizontal white concrete ledges
                    if edge:
                        for side in [-1, 1]:
                            plate(
                                p,
                                b,
                                x + side * (span + wid) / 4,
                                Y - 0.111,
                                z,
                                (span - wid) / 2,
                                4.09,
                                P25,
                                P25B,
                                1,
                                5,
                                0.579,
                            )
                        plate(p, b, x, Y - 0.112, z, wid, 0.893, P25, P25B, 4, 1, 0.576)
                        plate(p, b, x, Y - 0.112, z + 3.14, wid, 0.954, P25, P25B, 4, 1, 0.576)
                    else:
                        plate(p, b, x, Y + 0.013, z, span, 0.893, CAP, P25B, 2, 1, 0.438)
                        plate(
                            p,
                            b,
                            x,
                            Y + 0.017,
                            z + 3.145,
                            span,
                            0.955,
                            P25C if i % 2 == 0 else CAP,
                            "warmjoint",
                            2,
                            1,
                            0.449,
                        )
                    study_window(
                        p,
                        b,
                        x,
                        Y - 0.076,
                        z + 0.927,
                        wid,
                        2.182,
                        3,
                        C([0.052, 0.09, 0.61, 0.14, 0.36, 0.817, 0.026]),
                        False,
                        GLS,
                        DK,
                        R() < 0.137,
                    )
                    b(x, Y - 0.182, z + 0.854, wid + 0.063, 0.367, 0.067, SS)
                    b(x, Y - 0.116, z + 3.092, wid + 0.017, 0.295, 0.053, DK)
                    if not edge and R() < 0.151:
                        b(x + 0.455, Y + 0.017, z + 0.921, 0.346, 0.249, 0.351, "unit")
                if i % 2 == 0:
                    b(0, -0.683, z - 0.013, w + 0.567, 1.987, 0.372, CAP)
                    b(0, -1.66, z + 0.354, w + 0.568, 0.114, 0.033, ALU)
                    b(0, -1.653, z - 0.059, w + 0.56, 0.129, 0.067, "libash")
                    for u in steps(-w * 0.48, w * 0.48, max(5, n * 3)):
                        b(u, -1.691, z, 0.012, 0.023, 0.348, "stonemortar")
                for j in range(2, n - 1):
                    x = (j - 0.5 * n) * span
                    y = -1.056
                    plate(p, b, x, y, z + 0.094, 1.112, 4.087, P25, P25B, 2, 5, 1.495)
                    # A double rib, with a shadowline running from foot to coping.
                    b(x, -1.81, z + 0.108, 0.046, 0.024, 4.026, P25B)
                    for s in [-1, 1]:
                        b(x + s * 0.54, -1.793, z + 0.078, 0.035, 0.056, 4.045, CAP)
                for sign in [-1, 1]:
                    x = sign * (w * 0.5 - 0.124)
                    b(x, -0.285, z, 0.878, 1.308, 4.113, P25)
                    b(x - sign * 0.461, -0.971, z, 0.022, 0.019, 4.111, P25B)
                    for zz in steps(z + 0.787, z + 4.07, 4):
                        b(x, -0.943, zz, 0.902, 0.015, 0.011, P25B)
            # Service floor. Openings with horizontal louvres and stainless fall guards.
            for j in range(n):
                x = (j + 0.5 - n * 0.5) * span
                b(x, -0.182, 65.412, span, 0.667, 0.697, P25)
                if j not in [0, 1, n - 1, n - 2]:
                    b(x, 0.562, 66.083, span, 0.09, 2.274, "slate")
                    for h in steps(66.147, 68.373, 14):
                        b(x, -0.282, h, span, 0.451, 0.051, SS)
                rail(p(x - span * 0.5, -0.961), p(x + span * 0.5, -0.961), 66.081, 1.149, ALU, 3)
                for u in steps(x - span * 0.497, x + span * 0.497, 18):
                    b(u, -0.951, 66.111, 0.023, 0.033, 1.051, SS)
            for j in [0, *range(2, n - 1), n]:
                x = (j - 0.5 * n) * span
                plate(p, b, x, -0.981, 65.371, 0.982, 3.071, P25, P25B, 2, 4, 1.636)
            b(0, -0.811, 68.289, w + 1.172, 2.19, 0.794, P25)
            b(0, -1.842, 69.074, w + 1.174, 0.231, 0.081, SS)
            for u in steps(-w * 0.49, w * 0.49, n * 4):
                b(u, -1.906, 68.287, 0.012, 0.016, 0.784, P25B)
            b(0, -1.821, 68.249, w + 1.153, 0.14, 0.052, DK)
            if n == 10:
                x = -4.441 * span
                b(x, -0.967, 36.111, 1.784, 0.176, 1.607, "二号楼 · 深红底牌")
                for i, k in enumerate("25"):
                    glyph(
                        k,
                        p(x + (i - 0.5) * 0.766, -1.064, 36.923),
                        (1, 0, 0),
                        (0, 0, 1),
                        1.039,
                        0.094,
                        W,
                        SS,
                    )
    with group("实验塔 | 屋盖、设备庭院与巡检通道", LAB):
        box(122.1, 486.23, 66.032, 18.29, 10.867, 3.053, P25)
        box(122.1, 486.23, 69.06, 18.615, 11.217, 0.184, CAP)
        box(122.1, 486.23, 69.243, 18.247, 10.864, 0.095, FELT)
        for i in range(8):
            x = 114.53 + i * 2.161
            box(x, 480.724, 66.443, 1.516, 0.155, 1.873, DK)
            for h in steps(66.456, 68.188, 14):
                box(x, 480.571, h, 1.478, 0.25, 0.058, ALU)
        for x in steps(106.551, 137.347, 9):
            box(x, 499.54, 66.125, 1.989, 1.348, 1.139, "unit")
            for j in [-1, 1]:
                cyl(x + j * 0.494, 499.54, 67.251, 0.442, 0.067, "vent", 16)
                cyl(x + j * 0.494, 499.54, 67.32, 0.112, 0.062, AL, 8)
            box(x, 499.54, 66.031, 2.153, 1.524, 0.225, "concrete")
        for i in range(2):
            box(122, 497.81 + i * 0.283, 66.335, 33.284, 0.121, 0.128, "pipe")
            box(122, 475.651 + i * 0.257, 66.177, 28.184, 0.119, 0.122, AL)
        box(143.81, 486.62, 68.287, 2.71, 35.134, 0.786, P25)
        box(143.81, 486.62, 69.065, 2.74, 35.183, 0.094, SS)
        box(122, 502.381, 68.284, 43.882, 1.953, 0.801, P25)
        box(122, 502.381, 69.077, 44.056, 1.966, 0.115, ALU)
        for z in [66.138, 67.268]:
            box(143.88, 486.741, z, 0.081, 33.46, 0.062, SS)
            box(122, 502.472, z, 43.11, 0.086, 0.058, SS)
        for y in steps(470.521, 502.403, 8):
            box(143.87, y, 65.411, 1.198, 0.651, 2.91, P25)
        for x in steps(101.036, 143.911, 10):
            box(x, 502.516, 65.433, 0.661, 0.985, 2.916, P25)
        for x in [101.462, 143.571]:
            for y in [469.734, 502.655]:
                cyl(x, y, 69.102, 0.038, 1.237, SS, 7)
                box(x, y, 69.161, 0.296, 0.3, 0.284, AL)
