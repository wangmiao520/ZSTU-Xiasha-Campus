"""North-west science and research complex. Dimensions in metres."""

from math import pi

from campus_core import (
    C,
    R,
    U,
    adjust_points,
    anglebox,
    bike_row,
    box,
    colorbrick,
    cyl,
    get,
    glyph,
    grille,
    group,
    mat,
    path,
    patterned,
    person,
    plant,
    prism,
    q,
    rng,
    select_faces,
    steps,
    tube,
)

CAT = "53 · 尚＋产教融合大楼"
CER = "尚＋ · 矿物装饰板"
LIM = "尚＋ · 石灰石"
NEUT = "锌灰 · 银边"
WHT = "银杏白 · 立柱"
INK = "深青 · 氟碳"
ICE = "铝板 · 浅雾"
BACK = "玻璃 · 背衬"
AL = "骨白 · 金属"
TX, TY = -278.39, 492.2
PX, PY = -226.52, 492.27
TW, TD = 34.14, 32.58
PW, PD = 38.31, 38.54
H = 79.99
HP = 28.41


def init():
    colorbrick(CER, "B67C61", "A26A55", "825543", 1.12, 0.632)
    q = next(n for n in mat(CER).node_tree.nodes if n.type == "TEX_BRICK")
    q.offset = 0
    q.inputs["Mortar Size"].default_value = 0.004
    patterned(LIM, "libgrey", "B1B0AC", "E2E1DC", 1.23, 0.58, 0.944, 0.01, 0.0024)
    patterned("尚＋ · 石灰石背风", "libgrey", "A0A2A1", "C6C8C9", 0.671, 0.5, 0.97, 0.041, 0.002)
    patterned("尚＋ · 窗下灰板", "steel", "48555D", "7B8689", 1.33, 0.46, 0.979, 0.27, 0.0012)
    patterned("尚＋ · 采光面", "steel", "588096", "B1CBD4", 0.75, 0.161, 0.92, 0.61, 0.0007)
    patterned("尚＋ · 金属遮阳", "steel", "605349", "AD9D8B", 0.89, 0.38, 0.962, 0.63, 0.0007)
    patterned("尚＋ · 组件", "solar", "122137", "324058", 1.64, 0.246, 0.859, 0.416, 0.0007)


def glass(p, b, u, w, z, h, depth, opened=False):
    # Isolated operable awning windows throw a different reflection from the fixed ones.
    f = "尚＋ · 窗下灰板"
    s = C(["gl2", "gl3", "gl3", "gl1", "玻璃 · 灰蓝", "gl2", "gl6", "gl4"])
    b(u, depth + 0.015, z, w, 0.102, h, BACK)
    b(u, depth - 0.065, z + 0.026, w - 0.092, 0.095, h * 0.179, f)
    b(u, depth - 0.071, z + h * 0.188, w - 0.089, 0.09, h * 0.414 - 0.03, s)
    b(u, depth - 0.078, z + h * 0.602, w - 0.089, 0.095, h * 0.376, C([s, "gl6", s, "gl2"]))
    for dz in (0.002, 0.182, 0.598, 0.981):
        b(u, depth - 0.138, z + h * dz, w + 0.008, 0.083, 0.058, INK)
    for sign in (-1, 1):
        b(u + sign * (w / 2 - 0.029), depth - 0.105, z, 0.056, 0.143, h, INK)
    if opened:
        a = p(u - w / 2 + 0.05, depth - 0.486, z + h * 0.604)
        d = p(u - w / 2 + 0.05, depth - 0.185, z + h * 0.961)
        c = p(u + w / 2 - 0.05, depth - 0.185, z + h * 0.961)
        b1 = p(u + w / 2 - 0.05, depth - 0.486, z + h * 0.604)
        q(a, b1, c, d, "尚＋ · 采光面" if R() < 0.66 else "gl4")
        path([a, b1, c, d, a], 0.032, "尚＋ · 金属遮阳", 6)
        for j in [a, b1]:
            tube(j, (j[0] + d[0] - a[0], j[1] + d[1] - a[1], j[2] + 0.215), 0.016, SIL, 5)
    if R() < 0.28:
        for j in range(rng.randrange(3, 9)):
            b(u, depth - 0.119, z + h * 0.54 - j * 0.134, w - 0.11, 0.018, 0.033, "尚＋ · 金属遮阳")


SIL = NEUT


def tower():
    # Two 5.72 m base levels and seven double-storey recesses.
    base = 11.44
    pitch = (H - base) / 7
    with group("尚＋ | 主楼 · 砖红仿石框架", CAT):
        box(TX, TY, 0.025, TW - 1.61, TD - 1.61, H - 1.622, BACK)
        for x, y, A, W, N in [
            (TX, TY - TD / 2, 0, TW, 13),
            (TX + TW / 2, TY, pi / 2, TD, 13),
            (TX, TY + TD / 2, pi, TW, 13),
            (TX - TW / 2, TY, -pi / 2, TD, 13),
        ]:
            p, b = anglebox(x, y, A)
            slim = A in (0, pi)
            gap = 3.268 if slim else 0.0
            span = (W - gap - 1.21) / N
            split = 3 if A == 0 else 10
            start = -W / 2 + 0.604
            end = start + span * split
            half = end + gap * 0.5
            for j in range(N):
                u0 = start + j * span + (gap if j >= split else 0)
                u = u0 + span * 0.5
                w = span * (0.589 if slim else 0.555)
                z0 = 0.262 if not slim or (A == 0 and j < split or A == pi and j >= split) else base
                for k in range(7):
                    zz = base + k * pitch + 0.641
                    for s in (-1, 1):
                        b(u + s * (w / 2 + 0.056), 0.426, zz, 0.131, 0.745, pitch - 1.16, CER)
                    for f in [0, 1]:
                        ht = (pitch - 1.249) / 2
                        glass(p, b, u, w - 0.031, zz + f * ht, ht, 0.585, R() < 0.128)
                    b(u, 0.312, zz - 0.063, w + 0.184, 0.716, 0.096, "尚＋ · 金属遮阳")
                for side in [-1, 1]:
                    wid = (span - w) / 2
                    b(u + side * (span / 2 - wid / 2), 0.338, z0, wid - 0.004, 0.72, H - z0, CER)
                if z0 == base:
                    for k in range(5):
                        b(
                            u,
                            0.332,
                            0.333 + 2.205 * k,
                            span - 0.032,
                            0.062,
                            2.187,
                            C(["gl1", "gl2", "玻璃 · 灰蓝"]),
                        )
                        b(u, 0.256, 0.312 + 2.212 * k, span, 0.141, 0.065, NEUT)
                    for a in (-0.494, 0):
                        b(u + a * span, 0.238, 0.16, 0.061, 0.143, base - 0.08, NEUT)
                else:
                    for k in range(2):
                        glass(p, b, u, w, 0.29 + k * 5.49, 5.49, 0.586, False)
                    b(u, 0.04, 0.15, w + 0.08, 0.47, 0.36, "libash")
            for s in [-1, 1]:
                b(s * (W / 2 - 0.31), 0.366, 0.18, 0.625, 0.746, H - 0.18, CER)
                b(s * (W / 2 - 0.31), 0.332, 0.143, 0.706, 0.941, 0.24, "libash")
            for k in range(8):
                z = base + k * pitch - 0.641
                if slim:
                    for a, aa in [(-W / 2 + 0.36, end), (end + gap, W / 2 - 0.36)]:
                        b((a + aa) * 0.5, 0.377, z, aa - a, 0.806, 1.265 if k < 7 else 0.637, CER)
                else:
                    b(0, 0.377, z, W - 0.69, 0.806, 1.265 if k < 7 else 0.637, CER)
            if slim:
                b(half, 0.419, 0.165, gap, 0.47, H - 0.87, BACK)
                for i in range(3):
                    u = half + (i - 1) * (gap / 3)
                    for z0, z1 in zip(steps(0.26, H - 0.591, 36), steps(0.26, H - 0.591, 36)[1:]):
                        b(
                            u,
                            0.135,
                            z0,
                            gap / 3 - 0.013,
                            0.077,
                            z1 - z0 - 0.03,
                            C(["gl3", "gl6", "玻璃 · 灰蓝", "gl6"]),
                        )
                        b(u, 0.087, z0, gap / 3, 0.126, 0.031, NEUT)
                for u in steps(end, end + gap, 3):
                    b(u, 0.042, 0.25, 0.061, 0.126, H - 0.81, NEUT)
            b(0, 0.37, H - 0.053, W + 0.062, 0.853, 0.051, "尚＋ · 金属遮阳")
        for s in (-1, 1):
            for k in range(2):
                xx = TX + s * (TW / 2 - 0.493)
                y = TY + (-1 if k == 0 else 1) * (TD / 2 - 0.491)
                box(xx, y, 0.167, 0.957, 0.96, H - 0.169, CER)
    with group("尚＋ | 主楼 · 门厅与柱廊", CAT):
        for sign in (-1, 1):
            p, b = anglebox(TX, TY + sign * TD / 2, 0 if sign == -1 else pi)
            # An open portico extends to the lower building. Transverse girders at each bay.
            for j in range(11):
                x = -282.78 + 4.086 * j
                box(x, TY + sign * 20.13, 0.117, 0.762, 0.845, 9.86, LIM)
                box(x, TY + sign * 20.13, 0.164, 0.846, 0.915, 0.426, "libash")
                box(x, TY + sign * 18.178, 9.53, 0.816, 4.5, 0.83, LIM)
                for z in steps(0.879, 9.36, 8):
                    box(x, TY + sign * 20.13, z, 0.772, 0.851, 0.013, "尚＋ · 石灰石背风")
                if j < 10:
                    box(x + 2.04, TY + sign * 18.213, 9.532, 3.327, 3.295, 0.083, "glassroof")
                    box(x + 2.04, TY + sign * 18.213, 9.491, 3.31, 0.081, 0.161, ICE)
                    for a in [-1, 1]:
                        box(x + 2.04 + a * 0.88, TY + sign * 18.213, 9.397, 0.107, 1.52, 0.091, "silklamp")
            for r in (20.212, 16.404):
                box(-262.353, TY + sign * r, 9.28, 41.82, 0.79, 1.127, LIM)
            box(-277.181, TY + sign * 17.171, 0.19, 10.385, 2.99, 0.18, "tread")
            for j in range(6):
                x = -277.181 + (j - 2.5) * 1.572
                box(x, TY + sign * 16.523, 0.361, 1.552, 0.203, 3.83, C(["gl0", "gl1", "gl2"]))
                box(x + 0.777, TY + sign * 16.641, 0.362, 0.082, 0.156, 3.93, NEUT)
                for d in (-1, 1):
                    cyl(x + 0.622 * d, TY + sign * 16.683, 1.16, 0.044, 1.47, ICE, 6)
            box(-277.181, TY + sign * 17.178, 4.216, 10.39, 2.622, 0.251, NEUT)
            for x in (-281.87, -272.63):
                tube((x, TY + sign * 16.1, 6.115), (x, TY + sign * 18.28, 4.364), 0.042, ICE, 7)
            box(-277.181, TY + sign * 16.48, 4.507, 8.29, 0.197, 1.421, INK)
            glyph(
                "尚＋", (-277.181, TY + sign * 16.626, 5.24), (-sign, 0, 0), (0, 0, 1), 0.914, 0.105, AL, NEUT
            )
            for j in [0, 1, 2]:
                box(-277.181, TY + sign * (18.89 - 0.326 * j), 0.152, 10.397, 0.329, 0.067 * (j + 1), "tread")


def podium():
    with group("尚＋ | 裙楼 · 细长肋板与两层通窗", CAT):
        box(PX, PY, 0.103, PW - 1.76, PD - 1.796, HP - 0.718, BACK)
        for x, y, A, W in [
            (PX, PY - PD / 2, 0, PW),
            (PX + PW / 2, PY, pi / 2, PD),
            (PX, PY + PD / 2, pi, PW),
            (PX - PW / 2, PY, -pi / 2, PD),
        ]:
            p, b = anglebox(x, y, A)
            count = 18 if abs(A) == pi / 2 else 22
            solid = 6.351 if abs(A) == pi / 2 else 0.26
            width = W - solid - 0.47
            span = width / count
            start = -W / 2 + (0.27 if A != -pi / 2 else solid)
            if solid > 1:
                mid = W / 2 - solid / 2 if A > 0 else -W / 2 + solid / 2
                b(mid, 0.491, 0.119, solid, 1.007, HP - 0.12, LIM)
                for j in range(5):
                    b(mid + (j - 2) * 1.222, -0.027, 0.19, 0.021, 0.035, HP - 0.217, "尚＋ · 石灰石背风")
            b(0, 0.564, HP - 0.681, W, 1.272, 0.674, LIM)
            b(0, 0.448, 9.848, W, 1.128, 0.749, LIM)
            b(0, 0.44, 18.908, W, 1.035, 0.376, LIM)
            for j in range(count + 1):
                u = start + j * span
                b(u, 0.377, 10.13, 0.466, 0.965, HP - 10.39, LIM)
                for z in [11.45, 14.67, 17.89, 21.11, 24.33, 27.55]:
                    b(u, -0.105, z, 0.474, 0.019, 0.021, "尚＋ · 石灰石背风")
                if j % 2 == 0:
                    b(u, 0.186, 0.163, 0.691, 1.098, 9.996, LIM)
                if j == count:
                    continue
                for k in range(4):
                    zz = 10.467 + k * 4.301
                    glass(p, b, u + 0.5 * span, span - 0.339, zz, 4.27, 0.807, R() < 0.067)
                for k in range(5):
                    b(
                        u + 0.5 * span,
                        0.68,
                        0.214 + k * 1.924,
                        span - 0.069,
                        0.098,
                        1.904,
                        C(["gl1", "gl2", "gl1", "gl0"]),
                    )
                    b(u + 0.5 * span, 0.59, 0.182 + k * 1.924, span, 0.103, 0.052, NEUT)
                b(u, 0.513, 0.191, 0.072, 0.201, 9.83, SIL)
            for s in [-1, 1]:
                b(s * (W / 2 - 0.267), 0.183, 0.186, 0.609, 1.114, HP - 0.186, LIM)
                b(s * (W / 2 - 0.267), 0.172, 0.126, 0.663, 1.169, 0.419, "libgrey")
            b(0, 0.354, HP - 0.059, W + 0.051, 1.28, 0.059, NEUT)
            if A != pi / 2:
                continue
            b(-2.73, -0.8, 4.121, 9.623, 3.51, 0.266, NEUT)
            for j in range(6):
                u = -2.73 + (j - 2.5) * 1.26
                b(u, 0.081, 0.275, 1.228, 0.143, 3.83, C(["gl1", "gl2"]))
                b(u + 0.62, -0.027, 0.27, 0.087, 0.178, 3.891, SIL)
                cyl(*p(u + 0.427, -0.24), 1.242, 0.034, 1.311, ICE, 6)
            for j in [-1, 1]:
                tube(p(-2.73 + j * 4.012, 0.21, 6.419), p(-2.73 + j * 4.012, -2.26, 4.353), 0.043, ICE, 7)
            b(-2.73, -1.063, 0.124, 11.277, 3.325, 0.186, "tread")
            for j in range(2):
                b(-2.73, -3.051 + j * 0.387, 0.109, 11.299, 0.389, 0.064 * (j + 1), "liblight")


def roofs():
    with group("尚＋ | 屋面机房与检修道", CAT):
        for x, y, w, d, h in [(TX, TY, TW, TD, H), (PX, PY, PW, PD, HP)]:
            z = h - 1.027
            box(x, y, z - 0.31, w - 0.863, d - 0.81, 0.31, "tarroof")
            for i in [-1, 1]:
                box(x + (w / 2 - 0.762) * i, y, z, 0.219, d - 0.851, 1.021, "concrete")
                box(x, y + (d / 2 - 0.776) * i, z, w - 0.85, 0.241, 1.023, "concrete")
            for i in steps(-w / 2 + 2, w / 2 - 2, 15):
                box(x + i, y, z + 0.006, 0.026, d - 1.74, 0.017, "rimplain")
            for i in steps(-d / 2 + 2, d / 2 - 2, 13):
                box(x, y + i, z + 0.005, w - 1.788, 0.034, 0.014, "rimplain")
            for s in (-1, 1):
                xx = x + 8.45 * s
                box(xx, y + 7.51, z + 0.011, 9.56, 6.19, 1.589, "unit")
                box(xx, y + 7.51, z + 1.579, 9.886, 6.546, 0.22, ICE)
                for k in range(7):
                    box(xx + (k - 3) * 1.345, y + 7.51, z + 1.795, 0.077, 6.411, 0.072, SIL)
                for i in (-1, 1):
                    box(xx + 2.16 * i, y + 4.31, z + 0.19, 3.41, 0.261, 1.211, "vent")
                    for k in range(7):
                        box(xx + 2.16 * i, y + 4.153, z + 0.26 + k * 0.163, 3.45, 0.166, 0.064, NEUT)
                for n in range(5):
                    grille(xx + (n - 2) * 1.893, y + 12.77, z + 0.12, 1.517, 1.645, 1.356, pi)
                for vv in (-3.1, -2.65):
                    tube(
                        (xx - 4.221, y + 9.867 + vv, z + 1.919),
                        (xx + 4.221, y + 9.867 + vv, z + 1.919),
                        0.127,
                        "silver",
                        8,
                    )
            for a in [-0.63, 0, 0.632]:
                tube((x + a, y - 14.34, z + 0.389), (x + a, y + 13.817, z + 0.389), 0.247, "alum", 8)
            for i in range(13):
                box(x, y + (i - 6) * 2.226, z, 2.418, 0.184, 0.192, "plinth")
            for n in range(5):
                xx = x + (n - 2) * 5.04
                cyl(xx, y + d / 2 - 0.599, h - 0.135, 0.031, 1.425, SIL, 7, 0.015)
        for s in [-1, 1]:
            for i in range(9):
                x = PX + s * (2.49 + i * 1.711)
                grille(x, PY - 14.657, HP - 0.887, 1.274, 1.388, 1.067)
            for y in [PY - 12.77, PY - 12.27]:
                tube((PX + s * 1.32, y, HP - 0.65), (PX + s * 16.312, y, HP - 0.65), 0.191, NEUT, 9)
    with group("尚＋ | 129 块光伏组件及支架", CAT):
        n = 0
        for x, y, z, nx, ny, extra in [
            (PX, PY - 4.922, HP - 0.956, 10, 4, 0),
            (TX, TY - 6.04, H - 0.952, 8, 3, 1),
        ]:
            for sign in [-1, 1]:
                for row in range(ny):
                    yy = y + (row - (ny - 1) / 2) * 3.2
                    for i in range(nx + int(row == ny - 1 and extra and sign > 0)):
                        xx = x + sign * (2.461 + i * 1.273)

                        def v(a, b, d=0.0):
                            return (xx + a, yy + b, z + 0.691 + 0.258 * b + d)

                        p = [(-0.575, -1.059), (0.575, -1.059), (0.575, 1.059), (-0.575, 1.059)]
                        prism([v(a, b, -0.081) for a, b in p], [v(a, b, 0) for a, b in p], "尚＋ · 组件")
                        path([v(a, b, 0.015) for a, b in p + p[:1]], 0.0197, "silver", 5)
                        for j in [-0.285, 0, 0.285]:
                            tube(v(j, -1.05, 0.003), v(j, 1.05, 0.003), 0.0049, NEUT, 4)
                        for j in steps(-0.911, 0.911, 5):
                            tube(v(-0.571, j, 0.005), v(0.571, j, 0.005), 0.0054, NEUT, 4)
                        for b in [-0.823, 0.823]:
                            box(xx, yy + b, z, 0.081, 0.084, 0.625 + 0.253 * b, "steel")
                        n += 1
        assert n == 129


def site():
    with group("尚＋ | 透水砖、停车与雨水花园", CAT):
        box(-249.17, 490.13, 0.031, 99.42, 58.19, 0.144, "pavers")
        # Southern fire lane, flush curbs, tactile paving and pocket planting.
        box(-246.61, 462.071, 0.089, 107.28, 6.46, 0.103, "林荫道 | 细骨料沥青 · 两道磨痕")
        for s in [-1, 1]:
            box(-245.38, 462.071 + s * 2.97, 0.196, 102.37, 0.098, 0.0, "paint")
            box(-245.46, 462.071 + s * 3.34, 0.168, 102.49, 0.208, 0.11, "libash")
        for x in steps(-291.25, -199.44, 17):
            box(x, 462.06, 0.198, 2.429, 0.093, 0.0, "paint")
        for s in [-1, 1]:
            for y in [468.27, 508.99]:
                yy = y + 2.53 * s
                if yy > 480:
                    continue
                for x in steps(-291.2, -207.27, 12):
                    box(x, yy, 0.182, 6.899, 0.199, 0.027, "libgrey")
        for x, y, w, d in [
            (-291.75, 471.02, 10.19, 4.88),
            (-258.2, 469.93, 12.88, 3.81),
            (-214.41, 469.28, 12.79, 3.94),
            (-247.45, 516.02, 38.81, 2.93),
            (-252.28, 492.25, 7.264, 23.81),
            (-281.71, 512.218, 24.17, 2.13),
        ]:
            box(x, y, 0.167, w, d, 0.361, "tread")
            box(x, y, 0.509, w + 0.186, d + 0.185, 0.136, "libgrey")
            box(x, y, 0.635, w - 0.357, d - 0.358, 0.026, "soil")
            for i in range(round(w * d * 0.96)):
                a = U(0.38 - w / 2, w / 2 - 0.38)
                v = U(0.398 - d / 2, d / 2 - 0.398)
                plant(
                    C(["hedge_pla", "hedge_red", "hedge_cam", "hedge_bus"]),
                    x + a,
                    y + v,
                    0.643,
                    U(0.57, 1.075),
                )
            for j in range(max(1, round(w / 6.71))):
                u = (j + 0.5) * w / max(1, round(w / 6.71)) - w * 0.5
                plant(C(["young", "cam0", "pla1", "map0", "cam1"]), x + u, y, 0.643, U(0.43, 0.77))
            for j in range(int(w / 1.31)):
                x1 = x + U(-w * 0.46, w * 0.46)
                plant(C(["bed2", "bed1", "bed0"]), x1, y - d / 2 + 0.626, 0.643, U(0.432, 0.68))
        for y in [478.6, 501.237, 512.005]:
            for j in range(5):
                box(-201.36, y + 2.521 * (j - 2), 0.18, 5.11, 0.093, 0.0, "paint")
            for i in range(4):
                if R() < 0.26:
                    continue
                plant(
                    C(["sedan0", "sedan1", "sedan3", "sedan7"]),
                    -201.284,
                    y + (i - 1.5) * 2.532,
                    0.186,
                    U(0.951, 1.011),
                    C([0, pi]) + 0.024,
                )
        for x, y in [
            (-283.48, 468.31),
            (-267.87, 468.31),
            (-254.65, 467.84),
            (-235.66, 469.73),
            (-220.43, 469.96),
            (-203.7, 471.21),
            (-203.05, 485.55),
            (-203.61, 503.48),
        ]:
            plant("lampt", x, y, 0.177, 1.0)
            if x < -235:
                plant("seat", x - 0.95, y, 0.178, 1.0, pi)
        for j in range(9):
            x = U(-281.71, -216.11)
            person(x, U(466.1, 467.91), 0.18)
        for j in range(6):
            person(-276.66 + U(-4.71, 4.71), U(468.122, 470.985), 0.179)
        box(-234.62, 468.019, 0.176, 5.783, 1.28, 0.325, "libash")
        box(-234.62, 468.019, 0.499, 5.383, 1.063, 1.27, "花岗岩 · 湿面")
        glyph("尚＋", (-234.62, 467.466, 1.152), (1, 0, 0), (0, 0, 1), 0.845, 0.062, "标线 · 白色", "silver")
        # A flush rain garden walk between the two buildings.
        for y in steps(476.52, 508.23, 22):
            box(-258.07, y, 0.17, 3.727, 1.403, 0.054, "广场 · 暖石" + str(rng.randrange(4)))
        bike_row(-230.04, 471.73, 14)
        bike_row(-206.26, 498.92, 11, pi / 2)


def build():
    init()
    select_faces(get("西侧实验附楼"), lambda a, b, p, t: (p[:, 0] < -201) & (p[:, 1] > 469))
    adjust_points(lambda k, x, y, z: (x > -299.01) & (x < -198.05) & (y > 458.68) & (y < 519.55))
    tower()
    podium()
    roofs()
    site()
