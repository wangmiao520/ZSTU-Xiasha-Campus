"""Small-scale environmental details and safety checks, Xiasha 1.1. MIT."""

from xs_detail import *
from xs_garden import TURF, FLAGSTONE, PATH
from xs_north import NORTH


def roofs():
    with group("教学楼前庭 | 水洗石、树穴与丛植", LAB):
        for s in (-1, 1):
            y = 273 + s * 13.962
            bike_row(96.173, y, 13, 0, 0.948)
            for x in [80.486, 84.779, 90.146]:
                if x < 83.1:
                    plant("bbus", x, 273 + s * 11.806, 0.154, U(0.94, 1.53))
            # The circular court turns into the walkway between #2 and #3.
            for i in range(16):
                Y = 273 + s * (9.891 + i * 1.427)
                for X0, side in [(81.9, 1), (-82.28, -1)]:
                    x = X0 + side * U(-1.414, 1.681)
                    if abs(Y - 273) < 17.62:
                        continue
                    plant(C(["bcam", "bbus", "bpla"]), x, Y, 0.141, U(0.723, 1.221))
                    for k in range(6):
                        plant("tuft1", x + U(-0.822, 0.948), Y + U(-1.029, 1.094), 0.141, U(0.527, 1.014))
            # Smaller planted islands either side of the gate lawn.
            for y in (273 + 18.426 * s, 273 + 24.293 * s, 273 + 31.512 * s):
                x = 79.491
                cyl(x, y, 0.117, 1.922, 0.26, "plinth", 32)
                cyl(x, y, 0.372, 1.769, 0.046, "soil", 32)
                ring(x, y, 0.383, 1.831, 0.236, 0.107, CAP, n=36)
                plant(C(["hol0", "cam0"]), x, y, 0.419, U(0.784, 0.926))
                for a in steps(0, tau - 0.715, 9):
                    plant(
                        C(["bpla", "bcam", "bbus"]),
                        x + 1.191 * cos(a),
                        y + 1.201 * sin(a),
                        0.413,
                        U(0.65, 0.858),
                    )
            plant("sedan0", 75.922, 273 + 22.554 * s, 0.112, 0.94, pi * 0.5)
            for i in range(8):
                x = -73.193
                Y = 273 + s * U(15.227, 30.69)
                plant(C(["bcam", "bbus", "bpla"]), x + U(-2.811, 2.771), Y, 0.132, U(1.062, 1.907))
        for k in ["门厅 · 板面0", "门厅 · 板面1", "门厅 · 板面2"]:
            name = "学院西庭 · " + k[-1]
            patterned(name, k, "8B7D76", "BBADA2", 0.891, 0.62, 0.585, 0, 0.0026)
            override(get("二号楼 | 前庭石材"), {k: name})
        for i in range(8):
            cyl(76.394, 273 + (i - 3.5) * 1.932, 0.155, 0.266, 0.591, "libgrey", 12, 0.212)
    with group("二号楼 | 西门顶部窗带与维护平台", LAB):
        p, b = anglebox(104.3, 273, -pi * 0.5)
        for x in [-8.06, 0, 8.06]:
            study_window(p, b, x, 8.52, 18.925, 3.937, 1.396, 3, 0.197, False, GLS, DK)
        for x in steps(-12.3, 12.3, 6):
            b(x, 6.43, 17.446, 0.168, 3.617, 0.121, SS)
        for s in [-1, 1]:
            for y in [-8.674, -3.044, 3.044, 8.674]:
                if y * s < 0:
                    continue
                study_window(p, b, y, 1.005, 10.621, 5.356, 3.187, 4, U(0.247, 0.983), False, GLS, ALU)
        for u in [-10.21, -6.748, 6.748, 10.21]:
            b(u, 13.336, 22.185, 1.858, 1.418, 1.059, "unit")
            for j in [-0.417, 0.417]:
                cyl(*p(u + j, 13.36), 23.218, 0.421, 0.08, "vent", 12)
        # Keep the tour axis through the dark ground-floor lobby completely clear.
        for x in steps(-12.81, 12.81, 12):
            b(x, -0.671, 10.149, 0.057, 0.061, 4.193, ALU)
    with group("教学楼 | 屋面卷材、伸缩缝及雨水沟", LAB):
        for num in [2, 3]:
            for s in [-1, 1]:
                y = 273 + (29 if num == 2 else 30.5) * s
                X = 167 * (1 if num == 2 else -1)
                w = 154.8 if s < 0 else 146.8
                box(X, y, 22.274, w, 18.862, 0.022, FELT)
                for dy in steps(-9.14, 9.14, 17):
                    box(X, y + dy, 22.296, w, 0.033, 0.009, "charcoal")
                for x in steps(X - 0.49 * w, X + 0.49 * w, 15):
                    box(x, y, 22.299, 0.033, 18.64, 0.007, DK)
                for dy in [-9.374, 9.374]:
                    box(X, y + dy, 22.281, w, 0.195, 0.11, "libash")
        p, b = anglebox(-109.741, 273, pi * 0.5)
        for x in steps(-13.804, 13.804, 6):
            b(x, 4.262, 21.786, 1.66, 1.246, 1.179, "unit")
            b(x, 4.261, 22.965, 1.699, 1.28, 0.075, ALU)
            cyl(*p(x, 4.262), 23.039, 0.489, 0.065, "vent", 14)
        b(0, 3.304, 22.014, 28.019, 0.17, 0.184, SS)
        for y in steps(1.224, 12.15, 11):
            b(0, y, 21.742, 37.73, 0.021, 0.029, "joint")


def makers():
    with group("众创北庭 | 等候区与水岸绿地", NORTH):
        for x in [-21.23, 20.01]:
            for j in range(6):
                X = x + j * 1.136 * (1 if x > 0 else -1)
                Y = 392.901 if x < 0 else 392.942
                plant("bcam", X, Y, 0.197, U(0.881, 1.331))
                if j % 2:
                    plant(C(["hol0", "cam1"]), X, Y, 0.18, U(0.597, 0.79))
                for k in range(4):
                    plant(
                        "FERN_" + str(rng.randrange(4)),
                        X + U(-0.466, 0.72),
                        Y + U(-0.888, 0.874),
                        0.169,
                        U(0.381, 0.815),
                    )

        for j in range(8):
            X = 30.257
            Y = 370.837 + j * 3.399
            plant(C(["hol0", "cam0"]), X, Y, 0.151, U(0.692, 0.883))
            for i in range(4):
                plant(
                    C(["bcam", "bbus", "bpla"]),
                    X + U(-1.417, 1.122),
                    Y + U(-1.415, 1.481),
                    0.132,
                    U(0.871, 1.322),
                )
        for s in [-1, 1]:
            for i in range(4):
                X = s * (28.471 + 4.027 * i)
                Y = 416.291
                plant("willow" if i in (2, 3) else C(["cam0", "hol0"]), X, Y, 0.064, U(0.776, 0.926))
                for j in range(8):
                    plant(
                        C(["bpla", "bbus", "bcam"]),
                        X + U(-1.881, 1.827),
                        Y + U(-0.931, 0.977),
                        0.069,
                        U(0.651, 0.928),
                    )
        box(0.216, 419.762, 0.031, 48.22, 10.062, 0.061, "drive")
        box(0, 415.652, 0.075, 33.764, 0.267, 0.029, "granite")
        for j in range(14):
            box((j - 6.5) * 2.17, 415.821, 0.094, 0.117, 0.517, 0.026, "libash")

        for x in [-9.413, -2.075, 6.675, 21.117]:
            box(x, 376.817, 12.015, 1.818, 1.696, 0.445, SS)
            box(x, 376.819, 12.429, 1.691, 1.692, 0.436, "unit")
            box(x, 376.82, 12.853, 1.822, 1.807, 0.034, AL)
            cyl(x, 376.817, 12.879, 0.523, 0.082, "vent", 18)
        for X in [-1.641, 14.148]:
            box(X, 381.119, 12.026, 2.531, 3.758, 1.861, DK)
            box(X, 381.117, 13.884, 2.78, 3.931, 0.217, SS)
            for h in steps(12.409, 13.677, 12):
                box(X, 383.049, h, 2.119, 0.144, 0.055, AL)
            box(X, 377.663, 12.131, 1.566, 3.432, 0.708, SS)
        for y in steps(364.745, 384.408, 17):
            box(6.617, y, 12.025, 40.411, 0.041, 0.009, "slate")
        for x in range(-11, 28, 3):
            box(x, 374.52, 12.025, 0.021, 19.909, 0.012, "slate")


def build():
    roofs()
    makers()
