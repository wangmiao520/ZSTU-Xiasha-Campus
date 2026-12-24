"""Faculty buildings framing the plaza. Site survey, autumn/winter. MIT."""

from xs_detail import *


def latin(p, u, v, z, scale=0.343):
    # Single-stroke letter forms for the small English caption.
    form = {
        "S": [
            (0.84, 0.89),
            (0.67, 1),
            (0.16, 0.99),
            (0.03, 0.78),
            (0.13, 0.6),
            (0.68, 0.445),
            (0.83, 0.316),
            (0.78, 0.124),
            (0.63, 0.018),
            (0.22, 0.004),
            (0.012, 0.106),
        ],
        "C": [
            (0.79, 0.832),
            (0.598, 1),
            (0.244, 0.983),
            (0.037, 0.778),
            (0.018, 0.269),
            (0.215, 0.048),
            (0.59, 0.0),
            (0.826, 0.147),
        ],
        "H": [(0.01, 1), (0.01, 0), None, (0.813, 1), (0.813, 0), None, (0.017, 0.49), (0.813, 0.49)],
        "O": [
            (0.228, 1),
            (0.568, 1),
            (0.802, 0.769),
            (0.801, 0.245),
            (0.608, 0.018),
            (0.226, 0.008),
            (0.02, 0.232),
            (0.01, 0.776),
            (0.228, 1),
        ],
        "L": [(0.025, 1), (0.026, 0), (0.82, 0)],
        "F": [(0.014, 0), (0.014, 1), (0.817, 1), None, (0.02, 0.565), (0.648, 0.565)],
        "E": [(0.84, 1), (0.026, 1), (0.026, 0), (0.84, 0), None, (0.012, 0.544), (0.624, 0.544)],
        "I": [(0.412, 0), (0.412, 1)],
        "N": [(0.014, 0.013), (0.014, 1), (0.815, 0.012), (0.815, 1)],
    }
    for j, c in enumerate("SCHOOL OF SCIENCE"):
        if c == " ":
            continue
        prev = None
        for pt in form[c]:
            if pt:
                a = p(u + scale * pt[1], v, z - scale * (j * 1.112 + pt[0]))
                if prev:
                    tube(prev, a, scale * 0.076, DARK, 7)
                prev = a
            else:
                prev = None


def stairs(p, b, xc, wall, reverse, side):
    # Full-height stair enclosures with flights, visible landings, railings and glass.
    width = 5.62
    D = 4.098
    y = -D
    for k in (-1, 1):
        t = k == reverse
        h = 28.06 if t and side == -1 else 25.93 if t else 23.33
        b(xc + k * 3.061, -1.125, 0.13, 0.507, 6.162, h, wall)
        b(xc + k * 3.061, -1.125, h + 0.101, 0.553, 6.247, 0.128, CAP)
        for j in range(5):
            b(xc + k * 3.061, -1.153, j * 4.33 + 0.23, 0.532, 6.209, 0.307, CAP)
        if t:
            for j in range(6):
                x = xc + k * 3.333
                v = -3.635 + 0.744 * j
                b(x, v, h - 4.512, 0.101, 0.112, 2.341, SS)
                b(x, v, h - 4.492, 0.237, 0.247, 0.144, AL)
            cx, cy = p(xc + k * 3.085, -0.41)
            cyl(cx, cy, h + 0.073, 0.047, 5.881, DK, 8)
            cyl(cx, cy, h + 5.917, 0.027, 1.2, SS, 6)
    b(xc, -0.345, 0.08, 5.626, 0.211, 22.088, CAP)
    b(xc, y + 0.52, 22.494, 5.713, 2.919, 0.692, WALL)
    b(xc, y - 0.04, 23.173, 5.81, 0.264, 0.11, SS)
    b(xc, y + 0.686, 0.086, width, 2.311, 0.232, "plinth")
    for j in range(5):
        z = 0.302 + 4.33 * j
        b(xc, y + 0.589, z + 2.014, width, 1.028, 0.221, "tread")
        b(xc, -0.858, z - 0.01, width, 0.78, 0.233, "tread")
        b(xc, -0.562, z + 0.256, 2.222, 0.167, 3.189, DK)
        b(xc, -0.656, z + 0.3, 1.97, 0.057, 2.918, "gl1")
        for sign in [-1, 1]:
            x = xc + sign * 1.353
            for i in range(12):
                v = -1.116 - (i + 0.5) * 0.17
                z1 = z + 0.088 + 2.165 * ((i + 1) / 12 if sign < 0 else 2 - (i + 1) / 12)
                b(x, v, z1 - 0.17, 2.434, 0.174, 0.171, "pavers")
                b(x, v - 0.07, z1 - 0.021, 2.435, 0.043, 0.029, AL)
                if i % 3 == 0:
                    cx, cy = p(xc + 0.175 * sign, v)
                    cyl(cx, cy, z1 - 0.057, 0.032, 0.985, SS, 6)
            Z1 = z + 0.975 + (0 if sign < 0 else 4.33)
            Z2 = z + 3.141
            for h in (0, -0.34, -0.671):
                tube(
                    p(xc + 0.175 * sign, -1.116, Z1 + h),
                    p(xc + 0.175 * sign, -3.153, Z2 + h),
                    0.034,
                    SS,
                    7,
                )
        rail(p(xc - 2.724, y + 0.196), p(xc + 2.724, y + 0.196), z + 2.207, 0.927, SS, 6)
        b(xc, y + 0.107, z + 2.022, width, 0.216, 0.449, W)
    for x in steps(xc - 0.5 * width, xc + 0.5 * width, 3):
        b(x, y, 0.21, 0.071, 0.17, 22.32, DK)
    for z in steps(0.32, 22.47, 16):
        b(xc, y - 0.016, z, width, 0.126, 0.059, DK)
    pane(p, xc, y - 0.014, 0.313, width, 22.109, MIR)
    b(xc, -1.633, 22.391, 5.933, 4.975, 0.267, CAP)
    b(xc, -1.636, 22.648, 5.801, 4.751, 0.059, FELT)
    for z in (22.99, 23.138):
        b(xc, y - 0.04, z, width + 0.138, 0.147, 0.035, SS)


def flank(number, side):
    south = side < 0
    sign = -1 if number == 2 else 1
    y = 273 + (29 if number == 2 else 30.5) * side
    X = (-88 if south else -91.5) * sign
    p, b = anglebox(X, y, sign * pi / 2)
    sm = "南楼" if south else "北楼"
    ob = get(str(number) + "号" + sm + " | 传统")
    m = B2 if number == 2 else B3

    def trim(a, d, c, t):
        P = c[:, 0] * sign - X * sign
        L = np.minimum(a[:, 0] * sign, d[:, 0] * sign) - X * sign
        G = (c[:, 1] - y) * -side
        # Only the old end cap is retired. Keep the main box, roof plane and return channels.
        oldcap = (L > -0.98) & (P > -0.18) & (c[:, 2] <= 25.85)
        oldcap |= (
            (L > -1.881)
            & (abs((c[:, 1] - y) - sign * 4.92) < 4.1)
            & (c[:, 2] <= 25.56)
            & (a[:, 2] < 0.6)
            & (d[:, 2] > 21.92)
        )
        oldglass = (L > -0.974) & np.isin(
            t, ["aquadark", "tint", "sign", "钢", "silver", "gl7", "gl6", "窗格 · gl7", "窗格 · gl6"]
        )
        oldcorridor = (
            (G >= 10.84)
            & (c[:, 2] > 0.13)
            & (c[:, 2] < 21.989)
            & (c[:, 0] < -90)
            & (c[:, 0] > -243.89)
            & np.isin(t, [BROWN, RED, RM, "steel", "plinth"])
        )
        return oldcap | oldglass | (oldcorridor if number == 3 else False)

    select_faces(ob, trim)
    override(ob, {BROWN: m, RED: m, RM: CAP, "plinth": "浅玫 · 勒脚石", "steel": DK})
    if number == 2:
        obj = get("二号楼 | " + sm + "窗间")
        select_faces(
            obj,
            lambda a, d, c, t: (
                (d[:, 0] < X - 0.83)
                | ((a[:, 0] < X - 1.2) & (c[:, 2] > 10) & (abs(c[:, 1] - y + 4.9) < 3.91))
            ),
        )
        override(obj, {RED: m})
    xc = (side * sign) * (10.647 if south else 6.592)
    outer = sign * side
    with group(str(number) + "号" + sm + " | 玻璃梯塔、平台与天线", LAB):
        stairs(p, b, xc, m, outer, side)
    with group(str(number) + "号" + sm + " | 端墙、窗洞与顶部露台", LAB):
        # xi is measured inward from the outside corner.
        def u(xi):
            return outer * (9.82 - xi)

        def section(k1, k2, z, h, v=-0.783, depth=0.677, finish=m):
            b(u((k1 + k2) * 0.5), v, z, k2 - k1, depth, h, finish)

        k0 = 2.49 if south else 6.6
        end = 19.66
        if south:
            section(0, k0, 0.068, 21.514, -0.293, 0.293, "gl1")
            for i in range(5):
                z = i * 4.33 + 0.17
                b(u(1.17), -0.662, z, 2.818, 1.275, 0.176, WALL)
                section(0, 2.575, z + 0.22, 0.421, -0.954, 0.46, AL)
                b(u(0.825), -0.882, z + 1.96, 0.81, 0.57, 0.8, "unit")
                b(u(0.825), -1.169, z + 2.076, 0.657, 0.065, 0.535, "vent")
                for j in range(6):
                    b(u(0.825), -1.215, z + 2.103 + j * 0.091, 0.678, 0.036, 0.021, W)
                rail(p(u(0.077), -1.211), p(u(2.426), -1.211), z + 0.154, 0.82, SS, 3)
        for i in range(5):
            z = i * 4.33
            section(k0, end, z + 0.219, 0.319, -0.645, 1.254, CAP)
            section(k0, end, z + 0.518, 0.036, -1.211, 0.226, SS)
            section(k0, end, z + 0.535, 3.998, -0.121, 0.254, "gl1")
            if i == 4 and not south:
                section(k0, end, z + 0.516, 3.996, -0.813, 0.79, m)
                section(k0, end, z + 3.621, 0.451, -1.18, 0.942, CAP)
                continue
            if i in [0, 4]:
                nn = 3 if south else 2
                for j in range(nn):
                    span = (end - k0) / nn
                    x = u(k0 + span * (j + 0.5))
                    study_window(
                        p,
                        b,
                        x,
                        -0.58,
                        z + 0.611,
                        span - 0.154,
                        3.364,
                        4,
                        (C([0.137, 0.748, 0.89]) if i else 0.138),
                        False,
                        GLS,
                        DK,
                    )
                for xi in steps(k0 + 0.251, end - 0.251, nn):
                    b(u(xi), -0.905, z + 0.473, 0.471, 1.964, 3.943, m)
                if i:
                    section(k0, end, z + 0.297, 0.265, -1.034, 2.391, CAP)
                    rail(p(u(k0 + 0.187), -1.883), p(u(end - 0.187), -1.883), z + 0.527, 0.976, SS, 14)
                    for t in [21.241, 21.277, 21.324]:
                        section(k0, end, t, 0.026, -1.393, 2.44, SS)
                continue
            left = k0 + 2.967
            section(k0, k0 + 0.429, z + 0.513, 4.083)
            study_window(
                p,
                b,
                u(k0 + 1.688),
                -0.699,
                z + 0.569,
                2.453,
                3.808,
                3,
                C([0.013, 0.076, 0.712, 0.901]),
                False,
                GLS,
                DK,
            )
            section(k0 + 0.43, left, z + 0.569, 0.547, -0.707, 0.147, W)
            rail(p(u(k0 + 0.396), -1.052), p(u(left), -1.052), z + 0.59, 0.874, SS)
            if number == 3 and south:
                section(left, 10.061, z + 0.52, 4.052)
                section(11.892, end, z + 0.52, 4.052)
                study_window(p, b, u(10.977), -0.499, z + 0.68, 1.849, 3.546, 2, 0.03, False, GLS, DK)
                section(10.061, 11.892, z + 3.762, 0.733, -0.81, 0.651, CAP)
                rail(p(u(10.073), -0.962), p(u(11.876), -0.962), z + 0.608, 0.828, SS)
            elif i == 3 and south:
                for k in range(6):
                    xi = left + 1.631 + k * 1.72
                    section(left if k == 0 else xi - 1.521, xi - 0.197, z + 0.518, 4.056)
                    section(xi - 0.211, xi + 0.211, z + 0.516, 0.621)
                    section(xi - 0.211, xi + 0.211, z + 3.751, 0.833)
                    b(u(xi), -0.534, z + 1.13, 0.361, 0.055, 2.625, GL)
                    b(u(xi), -1.019, z + 1.138, 0.478, 0.525, 0.032, SS)
                section(xi + 0.197, end, z + 0.518, 4.055)
            elif i == 3 and not south:
                section(left, end, z + 0.522, 0.932)
                section(left, end, z + 3.48, 1.087)
                section(end - 1.31, end, z + 1.441, 2.101)
                study_window(
                    p,
                    b,
                    u((left + end - 1.31) / 2),
                    -0.607,
                    z + 1.461,
                    end - left - 1.32,
                    2.022,
                    6,
                    0.184,
                    False,
                    GLS,
                    DK,
                )
                rail(p(u(left), -1.09), p(u(end - 1.32), -1.09), z + 1.497, 0.622, SS, 7)
                section(k0, end, 17.127, 0.303, -1.147, 1.779, CAP)
                section(k0, end, 17.418, 0.054, -1.136, 1.781, FELT)
            else:
                section(left, end, z + 0.522, 4.051)
        section(k0, end, 21.412, 0.461, -0.927, 2.955, CAP)
        section(k0, end, 21.855, 0.242, -0.981, 2.994, "libash")
        section(k0, end, 22.091, 0.071, -0.986, 2.988, FELT)
        # Paired number plaques, title on the south end only.
        xp = u(12.926 if number == 3 and south else 12.238)
        b(xp, -1.208, 11.984, 1.404, 0.129, 1.411, "二号楼 · 深红底牌")
        if number == 3:
            mesh_text(SIGN["3"], p(xp, -1.284, 12.144), (0, 0.733, 0), (0, 0, 1.113), 1, 0.073, W, SS)
            if south:
                latin(p, 14.34 - 9.82, -1.29, 15.912, 0.298)
                for j, k in enumerate("理學院"):
                    mesh_text(
                        SIGN[k],
                        p(u(15.814), -1.286, 14.663 - j * 1.985),
                        (0, 1.414, 0),
                        (0, 0, 1.639),
                        1,
                        0.116,
                        DARK,
                        DK,
                    )
        else:
            glyph("2", p(xp, -1.291, 12.686), (0, -1, 0), (0, 0, 1), 1.051, 0.074, W, SS)
        for i in range(12):
            x = u(k0 + 0.83 + i * 1.186)
            b(x, -0.563, 22.226, 0.215, 0.28, 0.094, SS)
            tube(p(x, -0.575, 22.297), p(x, -0.575, 22.594), 0.046, SS, 7)
            tube(p(x, -0.575, 22.59), p(x, 0.175, 22.59), 0.052, SS, 7)
        for i in range(5):
            x = u(4.98 + 2.63 * i)
            b(x, 4.365, 22.249, 0.829, 0.683, 0.221, "plinth")
            tube(p(x, 4.365, 22.433), p(x, 4.365, 22.802), 0.139, ALU, 12)
            tube(p(x, 4.365, 22.749), p(x, 4.365, 22.855), 0.254, SS, 12)
    if number == 3:
        with group("三号" + sm + " | 内立面砖柱和窗台", LAB):
            length = 158 if south else 151
            Y = y - 9.84 * side
            nn = round((length - 4) / 4.12)
            dx = (length - 4) / nn
            for j in range(nn):
                x = -167 + (0.5 + j - 0.5 * nn) * dx
                box(
                    x - dx * 0.487,
                    Y - 0.129 * side,
                    0.175 if south else 4.38,
                    0.524,
                    0.36,
                    21.291 if south else 17.106,
                    m,
                )
                for level in range(0 if south else 1, 5):
                    z = level * 4.33
                    box(x, Y - 0.202 * side, z + 1.183, dx - 0.496, 0.405, 0.131, WM2)
                    box(x, Y - 0.23 * side, z + 3.688, dx - 0.522, 0.383, 0.113, m)
                    box(x, Y - 0.241 * side, z + 0.223, dx - 0.012, 0.46, 0.309, CAP)
                    if (level + j) % 7 == 2:
                        box(x + 0.577, Y - 0.433 * side, z + 0.504, 0.955, 0.452, 0.587, "unit")
                        box(x + 0.577, Y - 0.675 * side, z + 0.582, 0.775, 0.039, 0.414, "vent")
            for x in steps(-239, -93.5, 10):
                cyl(x, Y - side * 0.376, 0.221, 0.074, 21.46, "pipe", 8)
                for z in steps(0.641, 21.33, 6):
                    cyl(x, Y - side * 0.376, z, 0.088, 0.071, SS, 7)


WM2 = "馆前 · 磨面压顶"


def hall():
    override(get("3号楼 | 架空连廊 1"), {BROWN: B3, "warmbrick": B3, RM: CAP})
    override(get("3号楼 | 架空连廊 2"), {BROWN: B3, "warmbrick": B3, RM: CAP})
    with group("理学院 | 连廊砖框、通高中庭与门厅", LAB):
        p, b = anglebox(-109.601, 273, pi * 0.5)
        for u in steps(-16.5, 16.5, 6):
            b(u, -0.237, 4.122, 0.842, 1.394, 17.842, B3)
        for z in [4.162, 8.503, 12.843, 17.568, 21.624]:
            b(0, -0.316, z - 0.392, 34.609, 1.299, 0.901, B3)
        b(0, -0.33, 21.868, 34.631, 1.341, 0.126, CAP)
        for u in steps(-14.5, 14.5, 5):
            rail(p(u - 2.41, -1.022), p(u + 2.41, -1.022), 17.879, 0.768, SS, 5)
        b(0, -4.085, 0.092, 24.64, 8.444, 0.497, WM2)
        for j in range(3):
            b(0, -8.328 - 0.406 * j, 0.12, 12.791, 0.463, 0.457 - j * 0.148, "tread")
        for j in range(3):
            z = 0.592 + j * 5.21
            b(0, -4.094, z - 0.065, 24.773, 8.29, 0.269, "tread")
            b(0, -8.111, z + 0.216, 24.633, 0.199, 0.501, SILT)
            b(0, -8.113, z + 4.489, 24.643, 0.187, 0.698, SILT)
            for x in [-11.659, -5.986, 0, 5.986, 11.659]:
                cyl(*p(x, -3.72), z + 0.146, 0.288, 5.016, CAP, 16)
                if x:
                    cyl(*p(x, -7.376), z + 0.149, 0.264, 5.026, "liblight", 16)
            for x in [-8.98, -3, 3, 8.98]:
                b(x, -5.091, z + 4.872, 1.13, 0.272, 0.076, "fluorescent")
                if j == 2:
                    study_window(p, b, x, -5.629, z + 0.49, 5.814, 3.787, 5, U(0.08, 0.65), False, GLS, DK)
            if j == 2:
                rail(p(-11.855, -7.515), p(11.855, -7.515), z + 0.24, 1.023, SS, 20)
        for s in [-1, 1]:
            for u in steps(-8.176, 0, 5):
                b(12.166 * s, u, 0.583, 0.126, 0.058, 15.69, ALU)
            for z in steps(0.731, 16.236, 9):
                b(12.167 * s, -4.128, z, 0.124, 8.269, 0.051, DK)
            q(
                p(s * 12.176, -8.189, 0.696),
                p(s * 12.176, 0, 0.696),
                p(s * 12.176, 0, 16.261),
                p(s * 12.176, -8.189, 16.261),
                MIR,
            )
        for x in steps(-12.2, 12.2, 14):
            b(x, -8.245, 0.562, 0.079, 0.192, 15.813, ALU)
            b(x, -8.128, 0.567, 0.041, 0.288, 15.806, SS)
            b(x, -8.276, 0.595, 0.123, 0.191, 0.219, SS)
        for z in [0.69, 3.361, 5.873, 6.664, 9.051, 10.313, 11.263, 14.148, 15.473, 16.204]:
            b(0, -8.253, z, 24.593, 0.151, 0.066, SS)
        for s in [-1, 1]:
            pane(p, s * 7.84, -8.231, 0.571, 8.754, 3.221, MIR)
            for j in range(3):
                x = s * (j + 0.5) * 1.143
                pane(p, x, -8.207, 0.57, 1.128, 2.812, DGL)
                for f in [-0.558, 0.558]:
                    b(x + f, -8.282, 0.57, 0.044, 0.075, 2.832, ALU)
                tube(p(x + s * 0.399, -8.364, 1.512), p(x + s * 0.399, -8.364, 2.432), 0.029, ALU, 8)
        pane(p, 0, -8.226, 3.354, 24.384, 12.935, MIR)
        b(0, -4.098, 16.231, 24.723, 8.491, 0.312, CAP)
        b(0, -4.06, 16.541, 24.583, 8.272, 0.079, FELT)
        for x in steps(-11.207, 11.207, 7):
            b(x, -4.52, 16.626, 1.327, 2.176, 0.127, SS)
            b(x, -4.52, 16.753, 1.193, 1.975, 0.045, SILT)
        # Cantilevered glass visor hung off the curtain-wall transoms.
        b(0, -10.037, 4.153, 13.881, 3.636, 0.058, MIR)
        for x in steps(-6.779, 6.779, 12):
            b(x, -10.074, 4.027, 0.082, 3.755, 0.12, SS)
        for y in steps(-11.911, -8.259, 4):
            b(0, y, 4.033, 13.812, 0.094, 0.142, SS)
        for x in steps(-6.778, 6.778, 6):
            tube(p(x, -11.669, 4.14), p(x, -8.302, 8.204), 0.029, ALU, 7)
            b(x, -8.336, 8.091, 0.181, 0.179, 0.186, SS)
            b(x, -11.623, 4.14, 0.158, 0.159, 0.105, ALU)
    with group("理学院 | 铺装、挡车柱与停车带", LAB):
        for k in range(33):
            x = -101.265 + k * 0.647
            for j in range(25):
                y = 273 + (j - 12) * 0.652
                box(
                    x,
                    y,
                    0.131,
                    0.637,
                    0.641,
                    0.013,
                    C([MAT, LIM, MAT, "馆前 · 暖灰花岗岩"]) if j != 12 else "浅玫 · 勒脚石",
                )
        for y in [-6.07, -4.01, 4.01, 6.07]:
            box(-90.774, 273 + y, 0.144, 21.052, 0.096, 0.004, "libash")
        for s in [-1, 1]:
            for x in [-98.906, -90.46, -85.01]:
                for i in range(6):
                    a = tau * i / 6
                    plant(
                        C(["bcam", "bpla", "bbus"]),
                        x + 0.791 * cos(a),
                        273 + 12.965 * s + 0.791 * sin(a),
                        0.37,
                        (1.041, 1.041, U(0.799, 1.009)),
                    )
            bike_row(-92.666, 273 + 6.711 * s, 21, 0, 0.907)
            bike_row(-91.641, 273 + 8.44 * s, 19, pi, 0.909)
            for dx in [-98.45, -92.111, -85.74]:
                plant("bbus", dx, 273 + s * 9.291, 0.144, 1.331)
            for dx in [-81.771, -83.925]:
                bike_row(dx, 273 + 14.475 * s, 9, pi * 0.5, 0.973)
        for x, y in [
            (-89.927, 268.119),
            (-97, 272.987),
            (-94.731, 274.01),
            (-87.024, 274.986),
            (-82.81, 267.701),
        ]:
            person(x, y, 0.149)
        for x, y in [(-85.771, 268.014), (-86.449, 268.936), (-93.108, 276.94), (-92.696, 277.76)]:
            plant("ride" + str(rng.randrange(8)), x, y, 0.15, 0.986, U(-0.4, 0.61))


def build():
    def clear(k, x, y, z):
        return ((x > -111) & (x < -101.658) & (abs(y - 273) < 12.28)) | (
            (x > -87) & (x < -71) & (abs(y - 273) < 28.92) & (not k.startswith("ped"))
        )

    adjust_points(clear)
    for n in [2, 3]:
        for s in [-1, 1]:
            flank(n, s)
    for ob in D.objects:
        if ob.name.startswith(("二号楼 |", "二号楼 ·")):
            override(ob, {RED: B2, BROWN: B2, "陶红 · 转角阴面": B2})
    hall()
    for x, y in [(-83.66, 249.1), (-82.07, 256.681), (-84.177, 295.1), (-82.671, 304.113)]:
        plant(C(["cam0", "hol0"]), x, y, 0.123, (0.657, 0.657, 0.605))
        for j in range(4):
            plant("bbus", x + 1.21 * cos(j * pi * 0.5), y + 1.212 * sin(j * pi * 0.5), 0.129, 1.261)
