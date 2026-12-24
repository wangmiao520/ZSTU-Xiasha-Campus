"""Library north elevation and the makerspace rotunda. MIT."""

from xs_detail import *

NORTH = "61 · 众创空间与北立面"
M = json.loads((here / "makers.json").read_text("utf8"))
INK = "众创 · 古蓝"


def northwall():
    # The original solid round annex was a proxy. The main book block remains in place.
    ob = get("图书馆 | 弧面主楼")

    def region(a, b, c, t):
        x, y, z = c.T
        disk = (
            (abs(x + 23.1) < 19.2)
            & (abs(y - 377) < 19.2)
            & (b[:, 2] < 20.561)
            & (abs((x + 23.1) ** 2 + (y - 377) ** 2 - 18.3**2) < 48)
        )
        return (
            ((b[:, 2] < 22.731) & (y > 366.51) & (abs(x) < 43.3))
            | (disk & np.isin(t, ["silver", "aquadark", "plinth", "roof", WALL, "银杏 · 荔枝石2"]))
            | ((b[:, 2] < 21.052) & (b[:, 1] > 366.75) & (a[:, 1] > 357.9) & (abs(x) < 43))
        )

    select_faces(ob, region)
    with group("图书馆北 | 采光带、遮阳板与顶部透空石窗", NORTH):
        for j in range(20):
            a = -0.536 + (j + 0.5) * 1.072 / 20
            p, b = anglebox(100.94 * sin(a), 265 + 100.94 * cos(a), pi - a)
            main = 5 <= j < 15
            centre = 8 <= j < 12
            for k in range(0 if not main else 3, 11):
                z = 4.82 * k + 0.426
                b(0, -0.521, z, 5.499, 0.569, 4.817, WALL)
                if centre:
                    b(0, -1.771, z, 5.558, 1.943, 4.813, DGL)
                    study_window(p, b, 0, -3.002, z + 0.438, 5.397, 3.933, 3, U(0.151, 0.782), False, MIR)
                    b(0, -3.013, z + 0.37, 5.437, 0.137, 0.74, SILT)
                    b(0, -3.013, z + 3.357, 5.437, 0.117, 0.813, SILT)
                    rail(p(-2.67, -3.119), p(2.67, -3.119), z + 0.283, 0.98, ALU, 5)
                else:
                    study_window(
                        p,
                        b,
                        0,
                        -1.019,
                        z + 1.081,
                        4.889 if main else 4.31,
                        2.663,
                        4,
                        U(0.046, 0.566),
                        True,
                        GLS,
                        ALU,
                        R() < 0.127,
                    )
                    if main or k >= 9:
                        for h in steps(z + 1.05, z + 3.868, 8 if main else 11):
                            b(0, -1.429, h, 4.981, 0.446, 0.071, SS)
                        for x in steps(-2.354, 2.354, 4):
                            b(x, -1.504, z + 0.862, 0.044, 0.129, 3.145, ALU)
                    if R() < 0.582:
                        x = C([-1.74, 1.738])
                        y = -2.57 if main else -1.249
                        b(x, y, z + 0.365, 1.026, 0.529, 0.694, "unit")
                        b(x, y - 0.281, z + 0.41, 0.792, 0.055, 0.519, "vent")
                        b(x, y, z + 0.289, 1.234, 0.836, 0.087, SS)
                        path(
                            [
                                p(x + 0.43, y, z + 0.495),
                                p(x + 0.69, y, z + 0.711),
                                p(x + 0.69, y, z + 1.026),
                                p(x + 0.674, -0.513, z + 1.058),
                            ],
                            0.031,
                            "pipe",
                            6,
                        )
                    b(-2.643, -1.162, z, 0.386, 0.793, 4.849, CAP)
                depth = 3.512 if main else 1.817
                b(0, -depth * 0.491, z - 0.248, 5.599, depth, 0.515, CAP)
                b(0, -depth * 0.991, z - 0.252, 5.598, 0.092, 0.033, "libash")
                if main and not centre:
                    for x in [-2.359, -0.82, 0.82, 2.369]:
                        b(x, -2.27, z + 0.268, 0.125, 2.576, 0.117, ALU)
                    rail(p(-2.737, -3.301), p(2.737, -3.301), z + 0.281, 0.573, SS, 4)
            b(0, -0.812, 53.227, 5.622, 2.216, 4.231, WALL)
            b(0, -1.067, 53.056, 5.597, 2.183, 0.343, CAP)
            if main:
                b(0, 0.004, 57.142, 5.613, 1.061, 1.344, WALL)
                b(0, 0.003, 60.408, 5.588, 1.116, 1.316, WALL)
                if centre or j in (5, 14):
                    b(0, 0.001, 58.285, 5.568, 1.063, 2.294, WALL)
                else:
                    for x in steps(-2.721, 2.721, 4):
                        b(x, 0.113, 58.224, 0.09, 0.153, 2.251, SS)
                    b(0, 0.063, 59.369, 5.491, 0.149, 0.057, SS)
                b(0, 0.005, 61.692, 5.637, 1.25, 0.125, ALU)
                b(0, -0.564, 56.638, 5.576, 0.072, 0.044, "warmjoint")


def smallmark(x, y, z, r):
    tube((x, y - 0.185, z), (x, y, z), r, W, 64)
    tube((x, y, z), (x, y + 0.019, z), r * 0.881, ALU, 64)
    tube((x, y + 0.019, z), (x, y + 0.038, z), r * 0.838, W, 64)
    mesh_text(M["mark"], (x, y + 0.042, z), (-1, 0, 0), (0, 0, 1), r * 1.079, 0.027, INK, SS)


def rotunda():
    clone(INK, "gl1", "245B70", 0.98, 0.27, 0.47)
    x, y = -22.71, 376.242
    with group("浙理众创空间 | 圆形设备院、挑檐与消防楼梯", NORTH):
        cyl(x, y, 0.119, 12.961, 13.31, WALL, 96)
        cyl(x, y, 13.42, 12.709, 0.145, FELT, 96)
        ring(x, y, 13.409, 12.572, 0.781, 4.649, WALL, n=96)
        ring(x, y, 18.042, 12.599, 0.853, 0.153, CAP, n=96)
        ring(x, y, 18.157, 12.642, 0.822, 0.064, ALU, n=96)
        for j in range(16):
            z = 0.64 + 1.077 * j
            ring(x, y, z, 12.96, 0.019, 0.016, "warmjoint", 0, tau, 96)
        for j in range(76):
            a = tau * j / 76
            box(x + 12.962 * cos(a), y + 12.962 * sin(a), 0.251, 0.031, 0.019, 17.81, "warmjoint", a)
            if j % 8 == 0:
                box(x + 12.152 * cos(a), y + 12.152 * sin(a), 13.535, 0.534, 0.524, 4.606, CAP, a)
        for i in range(2):
            for j in range(4):
                X = x - 7.526 + i * 2.174
                Y = y - 4.068 + j * 2.601
                box(X, Y, 13.565, 1.735, 2.333, 2.127, "unit")
                for k in [-0.514, 0.514]:
                    cyl(X, Y + k, 15.686, 0.467, 0.094, "vent", 18)
                    cyl(X, Y + k, 15.779, 0.138, 0.057, ALU, 12)
                for h in steps(14.182, 15.304, 9):
                    box(X - 0.901, Y, h, 0.078, 1.939, 0.047, SS)
        box(x + 2.816, y + 0.217, 13.538, 7.752, 4.554, 1.052, "libash")
        box(x + 2.81, y + 0.234, 14.587, 7.477, 4.272, 0.151, SILT)
        for i in steps(-2.61, 2.61, 4):
            box(x + 2.817 + i, y + 0.239, 14.719, 0.091, 4.277, 0.047, SS)
        for i in range(3):
            box(x - 3.863 + i * 0.335, y, 13.853, 0.221, 11.633, 0.162, "pipe")
        # Three storeys outside the enclosure with an exposed half-landing on the west.
        for i in range(3):
            z = 0.161 + i * 4.482
            X = x - 15.033
            box(X, y - 4.612, z, 4.335, 2.53, 0.291, "plinth")
            box(X, y + 4.211, z + 2.22, 4.362, 2.146, 0.274, "tread")
            box(x - 17.332, y - 0.169, z, 0.379, 11.244, 4.493, WALL)
            box(X, y + 5.186, z + 2.181, 4.676, 0.222, 1.309, WALL)
            box(X, y - 5.753, z, 4.444, 0.368, 1.278, WALL)
            for side in (-1, 1):
                for j in range(15):
                    zz = z + 0.19 + 2.241 * ((j + 1) / 15 if side < 0 else 2 - (j + 1) / 15)
                    box(X + 1.046 * side, y - 3.197 + 0.413 * j, zz - 0.167, 1.972, 0.436, 0.149, "tread")
                tube(
                    (X + 0.13 * side, y - 3.486, z + 1.143 + (4.482 if side > 0 else 0)),
                    (X + 0.13 * side, y + 3.363, z + 3.386),
                    0.048,
                    SS,
                    7,
                )
        box(x - 15.065, y - 0.095, 13.611, 4.699, 11.776, 0.557, CAP)
        box(x - 15.044, y - 0.112, 14.138, 4.445, 11.426, 0.081, FELT)
        rail((x - 17.229, y - 5.657), (x - 17.229, y + 5.519), 14.172, 0.994, SS, 9)
        smallmark(x, y + 13.16, 15.93, 1.152)
        for j, k in enumerate("浙理众创空间"):
            mesh_text(
                M[k], (x, y + 12.973, 13.649 - j * 1.647), (-1, 0, 0), (0, 0, 1), 1.259, 0.174, W, DK
            )
        for a in steps(0.371, 2.812, 18):
            xx = x + 15.112 * cos(a)
            yy = y + 15.112 * sin(a)
            plant(C(["cam0", "hol0", "pla0"]), xx, yy, 0.177, U(0.565, 0.81))
            for j in range(5):
                plant(
                    C(["bcam", "bbus", "bpla"]),
                    xx + U(-1.525, 1.431),
                    yy + U(-1.216, 1.443),
                    0.148,
                    U(0.791, 1.454),
                )


def hall():
    with group("浙理众创空间 | 北楼门厅、玻璃雨篷与钢构字牌", NORTH):
        # Follow the folded entrance front with a low, curved glazed strip.
        def north(x):
            return 385.241 + 0.01413 * (min(17, abs(x - 4.213))) ** 2

        def pt(x, v=0):
            return (x, north(x) + v)

        for j in range(30):
            x = -13.831 + j * 1.39
            X = x + 1.39
            y = north(x)
            Y = north(X)
            poly([(x, 361.6), (X, 361.6), (X, Y), (x, y)], 0.152, 11.697, DGL)
            for z in [0.143, 4.261, 8.309, 11.844]:
                stripe(pt(x, 0.275), pt(X, 0.275), z, 0.799, CAP, 0.236)
            for z in [2.738, 6.392, 10.492]:
                stripe(pt(x, 0.295), pt(X, 0.295), z, 0.137, ALU, 0.089)
            stripe(pt(x, 0.433), pt(X, 0.433), 10.314, 0.176, SILT, 1.539)
            stripe(pt(x, 0.277), pt(X, 0.277), 12.103, 1.022, WALL, 2.123)
            stripe(pt(x, 0.304), pt(X, 0.304), 14.227, 1.141, CAP, 0.147)
            poly([(x, 361.601), (X, 361.601), (X, Y), (x, y)], 11.871, 0.152, FELT)
            box(x, y + 0.343, 0.243, 0.081, 0.72, 10.312, ALU)
            if j % 4 == 0:
                cyl(x, y + 0.483, 0.133, 0.342, 10.475, W, 16)
                box(x, y + 0.394, 12.105, 0.018, 0.841, 2.121, "warmjoint")
            for i in range(3):
                z = 0.335 + 4.009 * i
                q(
                    (X, Y + 0.232, z),
                    (x, y + 0.232, z),
                    (x, y + 0.232, z + 3.851),
                    (X, Y + 0.232, z + 3.851),
                    MIR,
                )
                if i == 0 and abs(x - 4.051) < 3.2:
                    stripe(pt(x, 0.754), pt(X, 0.754), z, 0.088, DGL, 2.739)
                    box(x, y + 0.754, z, 0.102, 0.139, 2.748, W)
        for x in [27.885, -13.829]:
            box(x, 375.631, 11.886, 0.618, 29.445, 2.418, WALL)
            box(x, 375.628, 14.249, 0.649, 29.502, 0.149, CAP)
            for y in steps(363.094, 388.921, 11):
                box(x + 0.06, y, 0.374, 0.276, 0.119, 11.55, ALU)
                for z in [3.885, 7.972, 10.565]:
                    box(x + 0.064, y, z, 0.284, 2.589, 0.141, SS)
        for x in [-3.336, 2.686, 14.635, 23.415]:
            box(x, 367.771, 12.028, 1.45, 1.717, 1.133, "unit")
            box(x, 367.789, 13.147, 1.55, 1.824, 0.095, ALU)
            cyl(x, 367.789, 13.222, 0.48, 0.062, "vent", 12)
        for i in range(3):
            box(8.116, 371.923 + i * 0.316, 12.27, 32.66, 0.19, 0.157, ALU)
            box(8.134, 375.72 + i * 0.23, 12.528, 0.212, 9.872, 0.224, ALU)
        for x in steps(-9.963, 25.712, 9):
            box(x, 371.91, 12.001, 0.177, 1.411, 0.248, "plinth")
        for j in range(14):
            x = -4.493 + 1.203 * j
            X = x + 1.203
            poly([pt(x, 0.606), pt(X, 0.606), pt(X, 4.727), pt(x, 4.727)], 4.439, 0.104, MIR)
            stripe(pt(x, 4.727), pt(X, 4.727), 4.354, 0.147, SS, 0.164)
            stripe(pt(x, 0.574), pt(x, 4.727), 4.346, 0.071, ALU, 0.135)
            if j % 3 == 1:
                tube((*pt(x, 0.705), 9.161), (*pt(x, 4.587), 4.514), 0.043, ALU, 7)
                cyl(*pt(x, 4.587), 4.433, 0.098, 0.137, SS, 9)
        smallmark(12.29, north(12.29) + 0.561, 16.321, 1.205)
        for j, k in enumerate("浙理众创空间"):
            x = 9.923 - j * 2.019
            mesh_text(M[k], (x, north(x) + 0.468, 16.878), (-1, 0, 0), (0, 0, 1), 1.633, 0.157, W, DK)
        en = "ZSTU GROUP MAKER SPACE"
        for j, k in enumerate(en):
            x = 10.573 - j * 0.549
            if k != " ":
                mesh_text(M[k], (x, north(x) + 0.497, 15.359), (-1, 0, 0), (0, 0, 1), 0.426, 0.081, W, SS)
        for j, k in enumerate("国家级创新创业教育实践基地"):
            x = 10.825 - j * 0.985
            mesh_text(M[k], (x, north(x) + 1.019, 13.209), (-1, 0, 0), (0, 0, 1), 0.748, 0.104, W, SS)
        for x in steps(-1.092, 12.362, 13):
            y = north(x) + 0.143
            box(x, y, 14.35, 0.054, 0.073, 3.114, SS)
            tube((x, y, 16.394), (x, y - 2.045, 12.063), 0.031, SS, 6)
            for z in [15.337, 16.498, 17.395]:
                stripe(pt(x - 0.5, 0.371), pt(x + 0.5, 0.372), z, 0.121, SS, 0.058)
                box(x, y + 0.108, z, 0.061, 0.453, 0.057, SS)


def plaza():
    adjust_points(lambda k, x, y, z: (y > 375) & (y < 418) & (abs(x) < 31) & (z >= 0))
    with group("北庭 | 菱形嵌石广场、停车位与树池", NORTH):
        box(1.541, 398.044, 0.081, 64.287, 39.368, 0.067, "libash")
        # Square field in diagonal bands, bounded strictly by the forecourt.
        for i in range(-22, 23):
            for j in range(-22, 23):
                x = 2.891 * (i + j)
                y = 398.35 + 2.891 * (i - j)
                if abs(x) > 26 or abs(y - 397) > 15.713:
                    continue
                box(x, y, 0.141, 4.063, 4.063, 0.022, MAT, pi / 4)
                box(
                    x,
                    y,
                    0.162,
                    3.604,
                    3.604,
                    0.017,
                    C(["libash", "馆前 · 暖灰花岗岩", "花岗岩 · 湿面"]),
                    pi * 0.25,
                )
                box(x, y + 2.868, 0.169, 0.394, 0.394, 0.019, "花岗岩 · 湿面", pi * 0.25)
                for s in (-1, 1):
                    box(x, y, 0.179, 3.556, 0.013, 0.002, "warmjoint", s * pi / 4)
        for i in range(16):
            t = i * 2.9 - 20.316
            yy = 397.08 + 0.00761 * t * t
            if R() > 0.064:
                plant(
                    "sedan" + str(rng.randrange(8)),
                    t,
                    yy,
                    0.181,
                    U(0.932, 1.02),
                    pi * 0.5 + 0.016 * t + C([0, pi]) + U(-0.09, 0.09),
                )
            stripe((t - 1.44, yy - 2.584), (t - 1.388 + 0.074 * t, yy + 2.648), 0.184, 0.063, W, 0.003)
        for i in range(11):
            for j in range(2):
                x = -12.881 + i * 2.923
                y = 409.412 + 5.448 * j
                stripe((x - 1.462, y - 2.619), (x - 1.462, y + 2.619), 0.184, 0.072, W, 0.003)
                if i == 10 or R() < 0.187:
                    continue
                plant(
                    "sedan" + str(rng.randrange(8)),
                    x,
                    y,
                    0.181,
                    U(0.914, 0.982),
                    pi * 0.5 + pi * j + U(-0.079, 0.074),
                )
        for i in range(3):
            for s in [-1, 1]:
                x = s * (23.35 + 2.17 * i)
                y = 405.868 + 3.925 * i
                cyl(x, y, 0.121, 1.113, 0.146, "soil", 24)
                ring(x, y, 0.254, 1.116, 0.229, 0.136, LIM, n=24)
                plant("young", x, y, 0.263, U(0.569, 0.79))
                for a in steps(0, tau, 7):
                    plant("tuft1", x + 0.689 * cos(a), y + 0.689 * sin(a), 0.266, U(0.422, 0.82))
        for s in [-1, 1]:
            x = 42.851 * s
            box(x, 408.111, 0.089, 21.889, 13.376, 0.068, WATER)
            for y in [401.368, 414.827]:
                box(x, y, 0.11, 22.127, 0.301, 0.145, "plinth")
            for X in [x - 11.082, x + 11.082]:
                box(X, 408.112, 0.114, 0.341, 13.452, 0.139, "plinth")
            for i in range(3):
                X = (34.053 + 2.192 * i) * s
                Y = 405.594 + i * 3.13
                box(X, Y, 0.117, 7.883, 2.982, 0.247, "wood")
                for k in range(16):
                    box(X + (k - 7.5) * 0.491, Y, 0.361, 0.026, 2.965, 0.009, "libash")
                rail((X + s * 3.881, Y - 1.413), (X + s * 3.881, Y + 1.421), 0.366, 0.92, DK, 3)
        for x, y in [(6.663, 389.431), (12.501, 395.374), (-5.166, 402.369), (-4.331, 402.315)]:
            person(x, y, 0.18)
        bike_row(15.883, 391.974, 9, 0, 0.903)


def build():
    northwall()
    rotunda()
    hall()
    plaza()
