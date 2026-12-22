"""West lobby and two courtyards of Building 2. The through view faces along X."""

from math import cos, pi, sin

import numpy as np
from campus_core import (
    C,
    D,
    R,
    U,
    adjust_points,
    anglebox,
    bike_row,
    box,
    clone,
    collect,
    cyl,
    get,
    glyph,
    group,
    mat,
    override,
    path,
    patterned,
    person,
    plant,
    poly,
    q,
    rail,
    removeone,
    ring,
    rng,
    select_faces,
    steps,
    tint,
    tube,
)
from mathutils import Vector

CAT = "54 · 二号楼西门厅"
EXT = "54 · 二号楼与教学庭院"
BR = "陶红 · 细缝面砖"
RB = "浅砖 · 教学立面"
WH = "教学楼 · 浅石带"
ICE = "骨白 · 金属"
AL = "铝板 · 浅雾"
SS = "锌灰 · 银边"
SM = "银杏白 · 立柱"
INK = "深青 · 氟碳"
DK = "釉黑 · 嵌条"
FL = "入口 · 磨光水磨石"
MET = "门厅 · 拉丝不锈钢"
COV = "门厅 · 天棚"
TEA = "门厅 · 微青夹胶玻璃"
CLR = "门厅 · 超白玻璃"
PA = "门厅 · 浅米石"
OD = "门厅 · 安全色"
PL = "门厅 · 珍珠白"
p, b = anglebox(104.3, 273, -pi / 2)


def thinpane(name, factor, code):
    m = clone(name, "窗格 · gl3", code, 0.72, 0.121, 0.53)
    nt = m.node_tree
    pr = nt.nodes["Principled BSDF"]
    old = [a.to_socket for a in pr.outputs[0].links]
    t = nt.nodes.new("ShaderNodeBsdfTransparent")
    t.inputs[0].default_value = (0.934, 0.969, 0.986, 1)
    t.location = pr.location + Vector((2, -735))
    f = nt.nodes.new("ShaderNodeFresnel")
    f.inputs[0].default_value = 1.47
    f.location = pr.location + Vector((81, 320))
    add = nt.nodes.new("ShaderNodeMath")
    add.operation = "ADD"
    add.inputs[1].default_value = factor
    add.location = f.location + Vector((195, 0))
    n = nt.nodes.new("ShaderNodeMixShader")
    n.location = pr.location + Vector((298, 9))
    nt.links.new(f.outputs[0], add.inputs[0])
    nt.links.new(add.outputs[0], n.inputs[0])
    nt.links.new(t.outputs[0], n.inputs[1])
    nt.links.new(pr.outputs[0], n.inputs[2])
    for x in old:
        nt.links.new(n.outputs[0], x)


def setup_hall():
    thinpane(CLR, 0.076, "C6DCE1")
    thinpane(TEA, 0.485, "50616C")
    patterned(MET, "silver", "A2A8AD", "EEF1F4", 1.22, 0.196, 0.983, 0.834, 0.00008)
    patterned(COV, "steel", "B9BBC0", "DCDDDC", 0.774, 0.591, 0.98, 0.19, 0.0002)
    patterned(OD, "steel", "006349", "238361", 2.1, 0.32, 0.979, 0.29, 0.0002)
    patterned(PA, "tread", "A79F91", "C3B599", 1.8, 0.53, 0.74, 0.006, 0.0015)
    patterned(PL, "libgrey", "C5C5C5", "E6E5E3", 0.857, 0.451, 0.973, 0.023, 0.00061)
    patterned("门厅 · 细石", "libstone", "85817D", "ABA79F", 1.79, 0.672, 0.879, 0, 0.0019)
    patterned("二号楼 · 深红底牌", "slate", "3C1819", "661F23", 0.84, 0.31, 0.98, 0.41, 0.0002)
    patterned("门厅 · 套筒", "slate", "432C22", "784239", 0.62, 0.39, 0.98, 0.29, 0.0008)
    patterned("门厅 · 云石", "libash", "B0B1AF", "D8DBD9", 1.9, 0.41, 0.923, 0.07, 0.0026)
    patterned("门厅 · 夹丝玻璃", "gl3", "385461", "697982", 0.317, 0.256, 0.728, 0.337, 0.0006)
    patterned("二号楼 · 陶土饰板", "terra", "966855", "B7755D", 0.52, 0.74, 0.923, 0, 0.0029)
    for i in range(3):
        tint(
            "门厅 · 板面%d" % i,
            "门厅 · 云石",
            [(0.91, 0.90, 0.87), (0.90, 0.889, 0.853), (0.882, 0.862, 0.843)][i],
        )
        tint("门厅 · 席面%d" % i, FL, [(1.04, 1.045, 1.026), (1.005, 0.998, 0.991), (0.95, 0.975, 0.969)][i])
    for index in range(3):
        tile = mat("门厅 · 席面%d" % index)
        nt = tile.node_tree
        surf = nt.nodes["Principled BSDF"]
        for key, v in [
            ("Roughness", 0.124 + 0.009 * index),
            ("Coat Weight", 0.54),
            ("Coat Roughness", 0.108),
        ]:
            socket = surf.inputs[key]
            if socket.is_linked:
                nt.links.remove(socket.links[0])
            socket.default_value = v
        for node in nt.nodes:
            if node.type == "BUMP":
                node.inputs["Strength"].default_value = 0.079
                node.inputs["Distance"].default_value = 0.0025
    tint("门厅 · 暖白灯", "silklamp", (1.16, 1.14, 0.95))


def clr_column(u, v, z, H, r=0.49):
    cyl(*p(u, v), z, r, H, MET, 48)
    for dz in [0, 0.121, H - 0.14]:
        cyl(*p(u, v), z + dz, r + 0.021, 0.078, SS, 38)
    cyl(*p(u, v), z + 0.076, r + 0.014, 0.037, INK, 40)


def lobby():
    with group("二号楼 | 挑空门厅、地坪和主楼", CAT):
        b(0, 10.02, 0.084, 26.398, 20.36, 0.446, "花岗岩 · 湿面")
        for i in range(-11, 11):
            for j in range(17):
                b(
                    (i + 0.5) * 1.194,
                    (j + 0.5) * 1.194 - 0.151,
                    0.529,
                    1.189,
                    1.189,
                    0.006,
                    "门厅 · 席面" + str(rng.randrange(3)),
                )
        for s in [-1, 1]:
            for u, w in [(3.127, 0.331), (3.683, 0.149), (9.523, 0.146), (11.93, 0.271)]:
                b(u * s, 10.005, 0.537, w, 20.313, 0.004, DK)
            for v in [0.154, 0.406, 5.582, 16.887, 19.728] if s < 0 else []:
                b(0, v, 0.542, 25.419, 0.104, 0.002, DK)
            for u in (4.39, 10.536):
                clr_column(u * s, 7.341, 0.535, 3.738, 0.484)
                if s > 0 or u > 7:
                    clr_column(u * s, 13.053, 0.535, 3.756, 0.421)
            for v in (0.48, 9.29, 17.4):
                b(s * 12.637, v, 0.536, 0.79, 0.88, 16.54, PL)
                b(s * 12.637, v, 0.534, 0.89, 0.966, 0.127, DK)
            b(s * 16.187, 14.451, 0.12, 6.66, 11.039, 21.44, BR)
            for j in range(4):
                z = 4.33 * j
                for k in range(4):
                    u = (13.84 + k * 1.358) * s
                    b(u, 8.86, z + 1.076, 1.32, 0.209, 2.51, C(["gl1", "gl2", "gl3"]))
                    b(u + 0.66, 8.741, z + 1.046, 0.054, 0.112, 2.531, SS)
                b(s * 16.247, 8.722, z + 0.981, 5.601, 0.347, 0.136, WH)
            b(s * 16.247, 8.712, 19.126, 4.622, 0.223, 1.216, "gl2")
            for k in range(4):
                b((14.901 + k * 0.9) * s, 8.551, 19.131, 0.039, 0.152, 1.214, SS)
        b(0, 14.419, 17.116, 26.58, 11.047, 4.487, BR)
        for j in range(5):
            u = (j - 2) * 7.771
            for k in range(4):
                z = 4.422 + 4.247 * k
                b(u, 19.877, z, 7.75, 0.545, 4.239, BR)
                for r in range(5):
                    uu = u + (r - 2) * 1.388
                    b(uu, 20.215, z + 1.108, 1.362, 0.158, 2.607, C(["gl3", "gl2", "gl2", "gl1", "gl6"]))
                    b(uu + 0.684, 20.338, z + 1.117, 0.057, 0.109, 2.598, SS)
                    b(uu, 20.336, z + 2.973, 1.36, 0.099, 0.065, SS)
                b(u, 20.336, z + 0.917, 7.146, 0.336, 0.207, WH)
                b(u, 20.349, z + 3.728, 7.167, 0.441, 0.143, BR)
                b(u + 3.798, 20.181, z, 0.38, 0.699, 4.254, BR)
            b(u, 20.124, 21.52, 7.782, 0.96, 0.6, WH)
        b(0, 14.365, 21.597, 39.81, 11.598, 0.523, WH)
        b(0, 14.381, 22.119, 39.03, 10.849, 0.095, "roof")
        b(0, 14.381, 22.151, 9.26, 8.26, 2.757, "plaster")
        for j in range(7):
            b((j - 3) * 1.287, 10.182, 22.258, 1.247, 0.108, 2.49, C(["gl2", "gl4", "gl6"]))
            b((j - 3) * 1.287 - 0.631, 10.101, 22.239, 0.082, 0.171, 2.53, SS)
        b(0, 14.328, 24.851, 11.64, 9.995, 0.28, AL)
        b(0, 14.224, 25.121, 7.824, 5.987, 0.633, BR)
        for u in [-2.183, 0, 2.183]:
            b(u, 13.989, 25.754, 1.422, 2.56, 1.775, AL)
            for k in range(9):
                b(u, 12.654, 25.923 + 0.148 * k, 1.347, 0.096, 0.043, SS)
        b(0, 5.33, 16.631, 26.389, 11.303, 0.469, "plinth")
        b(0, 5.133, 17.081, 26.661, 11.318, 0.188, AL)
        for u in [-1, 1]:
            b(u * 6.165, 5.476, 17.247, 10.899, 6.761, 0.111, TEA)
            for j in range(9):
                b((1.38 + j * 1.199) * u, 5.47, 17.352, 0.068, 6.791, 0.061, SS)
            rail(p(13.176 * u, 0.061), p(13.176 * u, 9.712), 17.269, 0.943, SS, 6)
        rail(p(-13.175, 0.013), p(13.175, 0.013), 17.25, 1.011, SS, 16)
        for v in (11.89, 18.79):
            for a in (-8, -6, 6, 8):
                b(a, v, 17.14, 1.279, 0.827, 4.371, "liblight")
    with group("二号楼 | 西幕墙、肋片与采光顶", CAT):
        # Glass and framing on three sides. There is a clear opening through the entry.
        for ori in [0, 1, -1]:
            if ori == 0:
                P, B = p, b
                N = 12
                W = 26.298
            else:
                P, B = anglebox(*p(ori * 13.167, 4.356), 0 if ori == 1 else pi)
                N = 5
                W = 9.193
            pitch = W / N
            for j in range(N):
                u = (j - (N - 1) / 2) * pitch
                for k, (z, h) in enumerate(
                    [
                        (0.544, 3.79),
                        (4.347, 0.789),
                        (5.167, 2.84),
                        (8.041, 0.774),
                        (8.849, 1.298),
                        (10.185, 3.817),
                        (14.047, 2.301),
                        (16.362, 0.665),
                    ]
                ):
                    if ori == 0 and k == 0 and abs(u) < 4.39:
                        continue
                    col = CLR if k == 0 else TEA if k in [2, 5, 6] else "门厅 · 夹丝玻璃"
                    if k == 5 and ori == 0 and j in (0, 11):
                        col = TEA
                    B(u, 0.006, z, pitch - 0.025, 0.034, h, col)
                    B(u, -0.036, z - 0.026, pitch, 0.138, 0.063, AL if k in [1, 3, 6] else NEUTRAL)
                if ori or abs(u) > 4.39:
                    B(u - 0.5 * pitch, 0.071, 0.536, 0.068, 0.249, 3.811, SS)
                B(u - 0.5 * pitch, -0.123, 4.232, 0.083, 0.241, 12.727, AL)
                if ori == 0:
                    for z in [4.271, 8.226, 9.146, 14.022, 16.897]:
                        B(u, -0.149, z, pitch, 0.349, 0.086, AL)
                    for k in range(10):
                        B(u, 0.576, 10.599 + 0.299 * k, pitch - 0.092, 0.097, 0.041, NEUTRAL)
            B(W / 2, -0.104, 0.54, 0.107, 0.228, 16.503, AL)
            B(0, -0.172, 16.916, W + 0.105, 0.479, 0.254, AL)
            B(0, -0.024, 4.241, W, 0.258, 0.125, SS)
            B(0, 0.045, 0.496, W, 0.219, 0.059, INK)
        for s in (-1, 1):
            for u in [6.471, 11.394]:
                for dx in [-0.696, 0, 0.696]:
                    tube(p(s * u, -0.251, 0.595), p(s * u + dx, -0.251, 4.29), 0.045, ICE, 7)
                cyl(*p(s * u, -0.251), 0.548, 0.161, 0.37, SS, 8)
            # Folded glass doors stand to either side, out of the central flight path.
            b(3.864 * s, -0.091, 0.547, 1.193, 0.034, 3.078, CLR)
            b(4.34 * s, -0.035, 0.537, 0.186, 0.24, 3.627, AL)
            b(3.208 * s, 0.568, 0.547, 0.036, 1.327, 3.051, CLR)
            b(3.208 * s, 1.221, 0.547, 0.041, 0.048, 3.074, SS)
            for k in [-1, 1]:
                for q0 in [3.32, 4.11]:
                    cyl(*p(q0 * s, k * 0.162 - 0.097), 1.346, 0.024, 1.343, MET, 8)
                cyl(*p(3.214 * s + k * 0.082, 1.119), 1.346, 0.031, 1.343, MET, 8)
            b(3.547 * s, -0.127, 1.775, 1.084, 0.059, 0.116, "lineblue")
            for j in range(4):
                b((3.278 + j * 0.189) * s, -0.163, 1.831, 0.105, 0.014, 0.019, ICE)
            for j in range(4):
                b((5.426 + j * 2.192) * s, -0.059, 1.779, 2.1, 0.062, 0.122, "lineblue")
                for l in (-0.69, 0, 0.69):
                    b((5.426 + j * 2.192 + l) * s, -0.094, 1.846, 0.105, 0.02, 0.018, ICE)
            b(4.619 * s, -0.149, 0.539, 0.569, 0.857, 3.763, COV)
            b(4.619 * s, -0.583, 1.876, 0.611, 0.059, 0.171, SS)
            for u in (3.282, 4.106):
                for z in (0.62, 3.43):
                    b(u * s, -0.132, z, 0.14, 0.102, 0.147, NEUTRAL)
        for u in (-8.716, -6.559, -4.411, -2.183, 0, 2.183, 4.411, 6.559, 8.716):
            for z in (4.491, 8.272, 10.536, 14.37):
                b(u, -0.235, z, 0.104, 0.044, 0.208, "silver")
        b(0, -0.015, 3.661, 9.012, 0.262, 0.523, SS)
        b(0, -0.185, 3.71, 8.69, 0.125, 0.443, AL)
        for j in range(7):
            u = (j - 3) * 2.21
            b(u, -1.88, 3.85, 0.119, 3.949, 0.189, AL)
            if j in [1, 2, 4, 5]:
                tube(p(u, -0.107, 8.348), p(u, -3.61, 4.021), 0.041, SS, 7)
                tube(p(u, -0.191, 8.244), p(u, -0.436, 7.937), 0.069, AL, 8)
                tube(p(u, -3.411, 4.276), p(u, -3.678, 3.967), 0.069, AL, 8)
            if j < 6:
                for k in range(4):
                    b(u + 1.096, -0.476 - 0.96 * k, 4.04, 2.157, 0.928, 0.037, CLR)
                    b(u + 1.096, -0.966 - 0.96 * k, 3.931, 2.214, 0.067, 0.086, AL)
                b(u + 1.11, -3.898, 3.844, 2.192, 0.123, 0.207, ICE)
        for k in range(4):
            b(0, -4.677 + 0.378 * k, 0.17, 11.441, 0.382, 0.091 * (k + 1), PA)
            b(0, -4.789 + 0.378 * k, 0.259 + 0.091 * k, 11.226, 0.037, 0.008, "stepdark")
        b(0, -1.869, 0.151, 11.401, 3.661, 0.388, PA)
        for u in [-5.784, 5.784]:
            for k in range(4):
                b(u, -4.677 + 0.378 * k, 0.177, 0.257, 0.38, 0.17 + 0.091 * k, PA)
        for s in [-1, 1]:
            b(8.753 * s, -1.921, 0.117, 5.713, 2.679, 0.349, PA)
            b(8.753 * s, -1.921, 0.453, 5.833, 2.77, 0.111, WH)
            b(8.753 * s, -1.921, 0.564, 5.527, 2.573, 0.021, "soil")
            for k in range(28):
                plant(
                    C(["hedge_cam", "hedge_bus", "hedge_pla"]),
                    *p(s * U(6.26, 11.262), U(-2.827, -1.008)),
                    0.558,
                    U(0.771, 1.071),
                )


NEUTRAL = "锌灰 · 银边"


def downlight(x, y, z, w=0.083):
    cyl(x, y, z, 0.114, 0.037, "charcoal", 12)
    cyl(x, y, z - 0.006, w, 0.03, "门厅 · 暖白灯", 12)


def loc_light(name, xyz, w, h, energy, group=CAT, color=(1, 0.934, 0.843)):
    data = D.lights.new(name, "AREA")
    data.shape = "RECTANGLE"
    data.size = w
    data.size_y = h
    data.energy = energy
    data.color = color
    obj = D.objects.new(name, data)
    collect(group).objects.link(obj)
    obj.location = xyz
    obj["版本"] = "校园建筑 1.0"


def lobby_inside():
    with group("二号楼 | 弧廊、不锈钢扶手与吊顶", CAT):
        b(0, 5.169, 16.275, 26.192, 10.179, 0.402, COV)
        for x, w in [(-10.939, 4.186), (5.118, 15.827)]:
            b(x, 13.391, 4.184, w, 7.338, 0.527, COV)
            b(x, 13.391, 4.671, w, 7.326, 0.071, FL)
        b(-5.818, 10.394, 4.184, 6.064, 1.359, 0.551, COV)
        b(-4.641, 11.316, 4.181, 3.714, 0.541, 0.556, COV)
        for u in [-8.835, -2.801]:
            rail(p(u, 11.115), p(u, 17.051), 4.733, 1.062, MET, 6)
        rail(p(-6.221, 11.539), p(-2.833, 11.539), 4.733, 1.052, MET, 4)

        def arcpt(u):
            return 6.468 + 2.948 * (u / 9.152) ** 2

        for i in range(28):
            u = -9.152 + i * 0.653714286
            uu = u + 0.653714286
            a = arcpt(u)
            c = arcpt(uu)
            f = [p(u, a), p(uu, c), p(uu, 9.753), p(u, 9.753)]
            poly(f, 4.186, 0.558, COV)
            wall = [p(u, a - 0.153), p(uu, c - 0.153), p(uu, c), p(u, a)]
            poly(wall, 4.143, 1.611, "门厅 · 云石")
            for z in (4.137, 5.725):
                poly(wall, z, 0.061, SS)
            for z in (5.817, 6.126, 6.454):
                tube(p(u, a - 0.116, z), p(uu, c - 0.116, z), 0.017 if z < 6.32 else 0.041, SS, 8)
            q(
                p(u, a - 0.122, 5.774),
                p(uu, c - 0.122, 5.774),
                p(uu, c - 0.122, 6.402),
                p(u, a - 0.122, 6.402),
                CLR,
            )
            if i % 2 == 0:
                cyl(*p(u, a - 0.108), 5.499, 0.029, 1.026, MET, 7)
                b(u, a - 0.142, 4.173, 0.018, 0.041, 1.554, "slate")
        for sign in (-1, 1):
            b(sign * 11.052, 6.671, 4.186, 3.828, 6.4, 0.557, COV)
            b(sign * 11.022, 3.466, 4.141, 3.88, 0.149, 1.596, COV)
            b(sign * 9.084, 6.397, 4.141, 0.145, 5.929, 1.596, COV)
            rail(p(9.126 * sign, 3.506), p(9.126 * sign, 9.457), 5.737, 0.714, MET, 6)
            rail(p(9.126 * sign, 3.506), p(12.915 * sign, 3.506), 5.737, 0.714, MET, 4)
            b(sign * 11.119, 9.582, 0.537, 3.857, 0.778, 3.641, CLR)
            for u in (9.687, 12.366):
                b(sign * u, 9.405, 0.539, 0.194, 0.312, 3.631, SS)
            b(sign * 11.125, 9.365, 3.619, 0.912, 0.152, 0.312, OD)
            glyph("出口", p(sign * 11.125, 9.281, 3.769), (0, -1, 0), (0, 0, 1), 0.163, 0.019, "silklamp")
        for i in range(15):
            u = (i - 7) * 1.621
            a = arcpt(u) + 0.087 if abs(u) < 9 else 3.56
            ln = (10.93 if -8.7 < u < -2.77 else 16.874) - a
            b(u, a + ln / 2, 4.148, 0.13, ln, 0.059, INK)
            for k in range(4):
                v = a + ln * (k + 0.435) / 4
                for r in (-0.089, 0.089):
                    downlight(*p(u, v + r), 4.119, 0.06)
            b(u, 4.879, 16.223, 0.14, 9.79, 0.076, INK)
            for v in [1.45, 5.111, 8.76]:
                downlight(*p(u, v), 16.211)
        for u in (-9.48, 0, 7.48):
            for v in [10.27, 15.809]:
                downlight(*p(u, v), 4.083, 0.099)
        for j in range(5):
            b(0, 9.17, 6.624 + j * 1.826, 25.861, 0.441, 0.087, AL)
        for j in range(12):
            u = (j - 5.5) * 2.156
            b(u, 9.229, 5.713, 2.151, 0.129, 10.54, C(["gl1", "gl2", "gl5", "gl4"]))
            b(u - 1.06, 8.978, 5.727, 0.088, 0.339, 10.71, "libash")
        for u in (-10.922, 10.922):
            b(u, 13.679, 0.534, 3.821, 6.395, 3.654, PL)
            b(u, 13.679, 0.531, 3.939, 6.498, 0.177, DK)
            b(u, 10.43, 1.191, 1.819, 0.126, 1.478, "门厅 · 套筒")
            b(u, 10.302, 1.221, 1.666, 0.139, 1.417, "plaster")
            for j in [-1, 1]:
                b(u + j * 0.46, 10.211, 1.31, 0.663, 0.049, 1.184, C(["mint", "ivory", "pink"]))
        for u in [-7.43, 8.453]:
            b(u, 12.444, 0.53, 0.834, 1.653, 3.661, PL)
            b(u, 12.444, 0.53, 0.889, 1.713, 0.171, DK)
        for u in [-2.057, 3.374]:
            b(u, 18.11, 0.53, 0.376, 3.537, 3.728, PL)
            b(u, 18.11, 0.53, 0.419, 3.619, 0.171, DK)
        # Full height walk-through opening. The stair is offset so the original camera stays clear.
        for j in range(13):
            u = -4.591
            v = 12.381 + j * 0.315
            z = 0.541 + 0.188 * (j + 1)
            b(u, v, 0.54, 3.267, 0.318, z - 0.54, "门厅 · 细石")
            b(u, v, z, 3.291, 0.327, 0.043, "libash")
            for h in [-0.104, -0.05]:
                b(u, v + h, z + 0.044, 3.27, 0.027, 0.008, "stairgrip")
        b(-4.591, 17.087, 0.539, 3.284, 1.618, 2.451, WH)
        b(-6.841, 17.643, 2.929, 4.917, 1.032, 0.066, WH)
        for k in range(9):
            v = 16.926 - k * 0.312
            b(-7.437, v, 0.541, 2.351, 0.314, 2.445 + 0.194 * (k + 1), WH)
            b(-7.437, v, 2.983 + 0.194 * (k + 1), 2.366, 0.327, 0.054, "libash")
        for u in [-6.185, -3.012]:
            for j in (0, 4, 8, 12):
                v = 12.294 + j * 0.315
                z = 0.54 + (j + 1) * 0.188
                cyl(*p(u, v), z, 0.031, 1.032, MET, 7)
            for h in (0.426, 0.713, 1.026):
                tube(p(u, 12.222, 0.686 + h), p(u, 16.52, 3.212 + h), 0.036 if h > 0.75 else 0.017, MET, 8)
            q(p(u, 12.421, 0.938), p(u, 16.34, 3.219), p(u, 16.34, 4.036), p(u, 12.421, 1.711), CLR)
        for u in [-1.948, 5.671, 6.758]:
            red = u < 0
            k = "vermilion" if red else "plaster"
            b(u, 13.05, 0.541, 1.053, 0.971, 2.166, k)
            b(u, 13.043, 0.539, 1.081, 1.022, 0.14, DK)
            b(u, 12.535, 2.367, 0.957, 0.148, 0.299, "navy" if not red else "wine")
            b(u, 12.531, 1.271, 0.871, 0.128, 0.977, INK)
            b(u, 12.461, 1.674, 0.689, 0.036, 0.441, "silklamp")
            b(u, 12.434, 1.401, 0.42, 0.049, 0.061, AL)
            for i in range(4):
                b(u - 0.142, 12.442, 1.632 - 0.07 * i, 0.437, 0.029, 0.038, "steel")
            b(u, 12.478, 0.774, 0.872, 0.217, 0.165, SS)
            for i in range(4):
                b(u, 12.424, 2.501 + (i - 1) * 0.031, 0.421 if i % 2 else 0.522, 0.048, 0.011, "paint")
            for i in range(3):
                b(u, 12.438, 1.872 + i * 0.077, 0.318 + 0.101 * i, 0.035, 0.051, OD)
            b(u, 12.431, 1.761, 0.331, 0.034, 0.043, SS)
            b(u, 12.391, 1.314, 0.204, 0.021, 0.052, "sign")
            for k in range(5):
                b(u, 12.512, 1.012 + 0.034 * k, 0.812, 0.094, 0.021, "vent")
        b(-11.132, 18.86, 4.19, 4.153, 3.373, 0.556, COV)
        b(5.219, 18.86, 4.19, 15.891, 3.373, 0.556, COV)
        b(-5.877, 19.34, 4.19, 6.387, 1.857, 0.556, COV)
        for s in (-1, 1):
            for u in [2.916, 6.681, 11.701]:
                b(u * s, 19.693, 0.535, 0.591, 0.711, 3.728, BR)
                b(u * s, 19.693, 0.531, 0.622, 0.811, 0.199, SS)
            for k in range(6):
                b((3.862 + k * 1.541) * s, 19.629, 0.545, 1.515, 0.042, 3.623, CLR)
                b((3.095 + k * 1.541) * s, 19.634, 0.54, 0.055, 0.102, 3.66, SS)
            for k in range(4):
                b(s * (13.154 + 1.64 * k), 19.828, 0.341, 1.572, 0.112, 3.443, "gl1")
            b(s * 13.114, 19.852, 0.463, 0.677, 0.833, 3.964, BR)
        b(0, 20.329, 0.144, 7.909, 0.798, 0.377, WH)
        for k in range(4):
            b(0, 20.891 + 0.358 * k, 0.134, 7.91, 0.36, 0.093 * (4 - k), PA)
    # Reuse the original daylight fill sources and supplement them underneath the mezzanine.
    for name in ("廊下 · 顶面漫射", "连廊 · 入口光.001"):
        ob = D.objects[name]
        ob.location.z = 3.986
    for u in (-8, 0, 8):
        loc_light("门厅 · 顶灯", p(u, 11.91, 4.058), 5.37, 7.09, 191)
        loc_light("门厅 · 采光窗", p(u, 4.181, 14.168), 6.9, 4.9, 346, color=(0.86, 0.91, 1.0))


def east_walk():
    removeone("2号楼 | 架空连廊 2")
    with group("二号楼 | 东侧四层连廊与中庭梯", EXT):
        for j in range(1, 6):
            z = j * 4.33 - 0.426
            box(190, 273, z, 12.392, 39.677, 0.408, BR)
            box(190, 273, z - 0.076, 12.296, 39.361, 0.121, PL)
            box(190, 273, z + 0.399, 12.491, 39.75, 0.119, WH)
            for s in [-1, 1]:
                x = 190 + 6.115 * s
                if j < 5:
                    box(x, 273, z + 0.522, 0.266, 39.49, 0.74, "libash" if j > 1 else WH)
                    box(x, 273, z + 1.233, 0.396, 39.611, 0.115, "liblight")
                    if j > 1:
                        for i in range(32):
                            y = 273 + (i - 15.5) * 1.231
                            box(x, y, z + 1.361, 0.11, 1.185, 2.811, C([TEA, TEA, "门厅 · 夹丝玻璃", TEA]))
                            box(x + s * 0.059, y - 0.611, z + 0.504, 0.109, 0.065, 3.711, SS)
                        box(x + s * 0.075, 273, z + 3.615, 0.157, 39.426, 0.064, SS)
                        for a in range(10):
                            box(
                                x - s * 1.225,
                                273 + (a - 4.5) * 3.677,
                                z + 4.127,
                                0.23,
                                2.36,
                                0.149,
                                "fluorescent",
                            )
                else:
                    box(x, 273, z + 0.472, 0.221, 39.807, 0.631, BR)
                for i in range(6) if j == 1 else []:
                    y = 273 + (i - 2.5) * 7.88
                    box(x, y, 0.141, 0.641, 0.677, 21.856, BR)
                    box(x, y, 0.161, 0.746, 0.783, 0.327, "plinth")
        for y in [269.059, 276.941, 284.823]:
            for x in [184.344, 195.655]:
                box(x, y, 0.146, 0.58, 0.73, 3.731, WH)
                box(x, y, 0.146, 0.653, 0.842, 0.158, DK)
        for j in range(16):
            x = 186.83 + j * 0.315
            box(x, 280.137, 0.157, 0.317, 4.12, 0.226 * (j + 1), "门厅 · 细石")
            box(x, 280.137, 0.157 + 0.226 * (j + 1), 0.345, 4.188, 0.063, "tread")
        for y in (278.133, 282.141):
            for j in range(0, 16, 3):
                cyl(186.83 + j * 0.315, y, 0.157 + 0.226 * (j + 1), 0.037, 1.01, MET, 8)
            for dz in (0.351, 0.62, 1.018):
                tube((186.792, y, 0.301 + dz), (191.641, y, 3.801 + dz), 0.044 if dz > 0.8 else 0.023, SS, 7)
        for y in (257.84, 265.194, 287.26):
            box(190, y, 0.181, 11.6, 6.511, 3.672, BR)
            for s in (-1, 1):
                for k in range(4):
                    box(190 + s * 5.864, y + (k - 1.5) * 1.517, 0.78, 0.156, 1.427, 2.824, "gl1")
        for j in range(13):
            box(190, 273 + (j - 6) * 2.91, 21.723, 10.89, 2.864, 0.149, "glassroof")
        for y in (266.19, 269.9, 276.01, 279.675):
            for x in (185.311, 189.982, 194.65):
                box(x, y, 3.739, 1.486, 0.219, 0.1, "fluorescent")


def bladehall():
    removeone("2号楼 | 架空连廊 1")
    ob = get("2号楼 | 内院与楼前平台")
    select_faces(
        ob,
        lambda a, c, x, t: (
            (
                (x[:, 0] < 128.35)
                & (x[:, 0] > 76.7)
                & (abs(x[:, 1] - 273) < 18.9)
                & (t != "drive")
                & ((c[:, 0] - a[:, 0]) < 62)
            )
            | ((t == "lawn") | (t == "plinth")) & (abs(x[:, 1] - 273) > 9.41) & (x[:, 0] < 201.7)
        ),
    )
    adjust_points(lambda k, x, y, z: (x > 79.87) & (x < 199.58) & (abs(y - 273) < 17.521))
    setup_hall()
    lobby()
    lobby_inside()
    east_walk()


def yard():
    with group("二号楼 | 前庭石材分缝与坡道", EXT):
        # The forecourt is an extension of Century Square. Keep the two inlaid lines narrow.
        box(90.361, 273, 0.045, 27.841, 32.983, 0.097, "门厅 · 细石")
        for i in range(31):
            x = 76.43 + (i + 0.5) * 0.899
            for j in range(36):
                box(
                    x,
                    273 + (j - 17.5) * 0.91,
                    0.146,
                    0.891,
                    0.899,
                    0.004,
                    C(["门厅 · 板面0", "门厅 · 板面1", "门厅 · 板面1", "门厅 · 板面2"]),
                )
        for s in [-1, 1]:
            for a, bw, col in [(4.28, 0.512, "玫红 · 米石1"), (3.93, 0.058, DK), (4.61, 0.043, DK)]:
                box(87.829, 273 + a * s, 0.151, 22.815, bw, 0.003, col)
            for x in steps(78.04, 99.17, 27):
                box(x, 273 + 4.27 * s, 0.154, 0.019, 0.522, 0.002, "teal")
            box(94.26, 273 + 14.713 * s, 0.145, 15.779, 0.159, 0.009, "libgrey")
            for x, r in [(82.78, 1.21), (90.41, 1.51), (96.914, 1.19)]:
                y = 273 + s * 9.79
                cyl(x, y, 0.15, r, 0.193, "libgrey", 36)
                cyl(x, y, 0.343, r + 0.072, 0.068, PA, 36)
                cyl(x, y, 0.408, r - 0.106, 0.025, "soil", 36)
                for j in range(8):
                    a = j * pi / 4
                    plant(
                        C(["hedge_bus", "hedge_cam", "hedge_red"]),
                        x + r * 0.63 * cos(a),
                        y + r * 0.63 * sin(a),
                        0.409,
                        U(0.64, 1.136),
                    )
                plant("bcam", x, y, 0.394, U(0.981, 1.284))
                if x > 95:
                    plant(C(["pla0", "cam0"]), x, y, 0.411, 0.527)
                if x < 85:
                    plant("lampt", x, y, 0.428, 0.822)
            bike_row(86.771, 273 + s * 7.314, 10, 0, 0.951)
            bike_row(86.172, 273 + s * 12.011, 8)
            bike_row(94.004, 273 + s * 7.586, 6)
            for x in [80.2, 86.665, 96.975]:
                for k in range(3):
                    box(x + (k - 1) * 0.041, 273 + 2.579 * s, 0.155, 0.024, 0.583, 0.005, SS)
            for x in [81.39, 85.153, 87.45, 91.52, 95.47]:
                if R() < 0.403:
                    continue
                person(x, 273 + U(2.021, 5.59) * s, 0.164)
            box(89.995, 273 + s * 16.792, 0.141, 10.141, 1.714, 0.081, PA)
            for x in steps(84.964, 95.032, 11):
                plant(C(["hedge_pla", "hedge_cam"]), x, 273 + s * 16.763, 0.201, U(0.814, 1.3))
        for x in [79.016, 87.25, 95.514]:
            box(x, 273, 0.154, 0.438, 0.571, 0.003, "门厅 · 细石")
            for k in range(8):
                box(x + (k - 3.5) * 0.045, 273, 0.157, 0.017, 0.471, 0.004, "slate")
        ring(79.173, 273, 0.157, 14.535, 0.77, 0.0, "门厅 · 细石", -1.506, -0.719, 44)
        for j in range(5):
            x = 77.029 + j * 0.417
            box(x, 273, 0.156, 0.219, 13.23, 0.002, "libash")
        for x in [127.11, 180.29, 199.49, 246.38]:
            for j in range(9):
                box(x, 273 + (j - 4) * 1.811, 0.158, 0.139, 1.803, 0.003, "花岗岩 · 湿面")
        for a0, a1 in [(124.51, 184.21), (184.21, 196.31), (196.31, 252.9)]:
            dx = (a1 - a0) / round((a1 - a0) / 1.42)
            W = 18 if a1 > 185 else 31.282
            box((a0 + a1) / 2, 273, 0.113, a1 - a0, W, 0.025, "门厅 · 细石")
            N = round(W / 0.862)
            for i in range(round((a1 - a0) / 1.42)):
                x = a0 + dx * (i + 0.5)
                for j in range(N):
                    y = 273 + (j + 0.5 - N / 2) * W / N
                    k = C(["门厅 · 板面0", "门厅 · 板面1", "门厅 · 板面1", "门厅 · 板面2"])
                    box(x, y, 0.137, dx - 0.008, W / N - 0.009, 0.006, k)
            for s in [-1, 1]:
                for d0 in (2.95, 3.121, 6.601):
                    box((a0 + a1) / 2, 273 + d0 * s, 0.147, a1 - a0, 0.072, 0.005, "馆前 · 嵌条")
        for s in [-1, 1]:
            for i in range(4):
                x = 133.196 + i * 13.721
                y = 273 + 10.637 * s
                w = 10.522
                d = 7.869
                box(x, y, 0.118, w, d, 0.416, "门厅 · 细石")
                box(x, y, 0.512, w + 0.091, d + 0.116, 0.11, WH)
                box(x, y, 0.601, w - 0.59, d - 0.57, 0.04, "soil")
                for j in range(31):
                    plant(
                        C(["bcam", "bpla", "bbus", "bcam", "bcam", "bred"]),
                        x + U(-4.461, 4.461),
                        y + U(-3.23, 3.23),
                        0.626,
                        U(0.448, 0.982),
                    )
                for j in range(11):
                    plant(
                        C(["hedge_cam", "hedge_pla", "hedge_bus"]),
                        x + (j - 5) * 0.91,
                        y - s * 3.034,
                        0.62,
                        U(0.66, 0.978),
                    )
                for j in range(2):
                    plant(
                        C(["cam1", "cam2", "pla1", "hol0"]),
                        x + U(-0.67, 0.59) + (j - 0.5) * 4.5,
                        y + U(-1.26, 1.45),
                        0.619,
                        U(0.629, 1.07),
                    )
                for sign in [-1, 1]:
                    for j in range(2):
                        box(
                            x + 5 * sign,
                            y - 3.784 * s,
                            0.526,
                            0.62 + 0.109 * j,
                            0.621 + 0.111 * j,
                            0.381 - 0.245 * j,
                            "libash" if j == 0 else WH,
                        )
                if i in (0, 1, 3):
                    plant("seat", x + 0.651, 273 + s * 6.185, 0.154, 1.0, pi if s > 0 else 0)
                cyl(x - 4.12, 273 + s * 6.123, 0.146, 0.062, 4.519, SS, 8)
                cyl(x - 4.12, 273 + s * 6.123, 4.642, 0.462, 0.119, SS, 14)
                cyl(x - 4.12, 273 + s * 6.123, 4.585, 0.339, 0.07, "silklamp", 14)
                if (i + s) % 2 == 0:
                    person(x + 2.115, 273 + 5.326 * s, 0.146)
            for x in [202.1, 213.448, 225.339, 236.68]:
                bike_row(x, 273 + s * 7.437, 10, 0, 0.937)
            for j in [0, 1, 2]:
                u = 205 + j * 8.639
                box(u, 273 + 14.076 * s, 3.633, 8.643, 4.84, 0.461, "libgrey")
                box(u, 273 + 14.076 * s, 4.094, 8.692, 5.127, 0.158, "tread")
                for k in [-1, 1]:
                    box(u + k * 3.896, 273 + s * 11.994, 0.152, 0.493, 0.523, 3.516, BR)
        for x, y in [
            (140.11, 275.19),
            (140.39, 275.9),
            (161.71, 269.87),
            (209.434, 276.18),
            (232.763, 270.174),
        ]:
            person(x, y, 0.151)


def facades():
    for side in [-1, 1]:
        y = 273 + 29 * side
        w = 158 if side < 0 else 151
        cx = 167
        o = get("2号" + ("南" if side < 0 else "北") + "楼 | 传统")
        override(o, {"terra": BR, "lime": WH, "plinth": "浅玫 · 勒脚石", "steel": INK})

        # Remove the projecting upper arcade at the western entrance in order to expose the genuine classroom bays.
        def cut(a, d, p, t):
            x0, yy, z = p.T
            ey = (yy - y) * -side
            return (
                (ey >= 10.845)
                & (z > 0.13)
                & (z < 21.989)
                & (x0 > 90)
                & (x0 < 243.89)
                & (np.isin(t, [BR, "terra", "钢", "steel", "plinth", "浅玫 · 勒脚石", INK, WH, "lime"]))
            ) | ((t == "sign") & (x0 < 100))

        select_faces(o, cut)
        with group("二号楼 | " + ("南" if side < 0 else "北") + "楼窗间墙、滴水板与机架", EXT):
            for s in [-1, 1]:
                N = round((w - 4) / 4.12)
                dx = (w - 4) / N
                Y = y + s * 9.84
                for j in range(N):
                    x = cx + (j - (N - 1) / 2) * dx
                    for level in range(0 if side < 0 else 1, 5):
                        z = level * 4.33
                        # The window inset is defined by a stone drip and brick jambs.
                        box(x, Y + s * 0.159, z + 1.166, dx - 0.432, 0.436, 0.133, "馆前 · 磨面压顶")
                        box(x, Y + s * 0.187, z + 3.698, dx - 0.452, 0.367, 0.133, BR)
                        box(
                            x - dx * 0.49,
                            Y + s * 0.114,
                            z + 0.542,
                            0.877 if level < 4 else 0.469,
                            0.292,
                            3.802,
                            BR,
                        )
                        if level == 4 and j % 2 == 0:
                            for r in [-0.836, -0.522]:
                                box(x + r, Y + s * 0.391, z + 1.171, 0.11, 0.631, 2.681, AL)
                        if j % 4 == 2 and level >= 1 and ((j + level) % 6 != 3):
                            X = x - 0.919
                            box(X, Y + s * 0.493, z + 0.569, 0.971, 0.494, 0.509, "unit")
                            box(X, Y + s * 0.768, z + 0.611, 0.842, 0.064, 0.413, "vent")
                            for k in range(5):
                                box(X, Y + s * 0.814, z + 0.609 + k * 0.084, 0.876, 0.081, 0.019, AL)
                            box(X, Y + s * 0.504, z + 0.516, 1.146, 0.674, 0.061, SS)
                            tube(
                                (X + 0.451, Y + s * 0.609, z + 0.803),
                                (X + 0.716, Y + s * 0.114, z + 0.367),
                                0.032,
                                "pipe",
                                6,
                            )
                            tube(
                                (X + 0.716, Y + s * 0.136, z + 0.367),
                                (X + 1.054, Y + s * 0.112, z + 1.408),
                                0.032,
                                "pipe",
                                6,
                            )
                        if (j * 3 + level + (3 if side == 1 else 1)) % 13 == 0:
                            X = x + 0.412
                            a = (X - 0.553, Y + s * 0.438, z + 2.334)
                            b1 = (X + 0.553, Y + s * 0.438, z + 2.334)
                            c = (X + 0.553, Y + s * 0.133, z + 3.592)
                            d = (X - 0.553, Y + s * 0.133, z + 3.592)
                            q(a, b1, c, d, C(["gl2", "gl3", "gl6"]))
                            path([a, b1, c, d, a], 0.029, INK, 6)
                    for level in range(1, 5):
                        box(x, Y + s * 0.21, level * 4.33 + 0.264, dx - 0.003, 0.456, 0.233, WH)
                        box(x, Y + s * 0.21, level * 4.33 + 0.487, dx - 0.003, 0.439, 0.044, "libash")
                box(cx, Y + s * 0.214, 21.444, w + 0.18, 0.714, 0.242, "liblight")
                for j in range(12):
                    x = cx + (j - 5.5) * (w - 1.7) / 11.0
                    cyl(x, Y + s * 0.371, 0.239, 0.076, 21.26, "pipe", 8)
                    for z in steps(0.776, 20.997, 6):
                        cyl(x, Y + s * 0.371, z, 0.093, 0.079, SS, 7)
            X = cx - w / 2
            for j in range(5):
                z = j * 4.33
                box(X - 0.291, y + 3.806, z + 0.323, 0.668, 12.861, 0.159, WH)
                box(X - 0.31, y + 3.906, z + 0.48, 0.601, 12.761, 0.031, AL)
                if j in (0, 4):
                    for k in range(11):
                        yy = y - 1.271 + k * 1.032
                        box(
                            X - 0.233,
                            yy,
                            z + 0.721,
                            0.162,
                            1.008,
                            3.301,
                            C(["gl1", "gl2", "gl3"] if j > 0 else ["gl0", "gl1"]),
                        )
                        box(X - 0.363, yy + 0.512, z + 0.69, 0.146, 0.067, 3.382, "steel")
                    for k in range(4):
                        box(X - 0.383, y - 0.921 + k * 3.358, z + 0.448, 0.41, 0.301, 3.898, BR)
                elif j == 3:
                    for k in range(7):
                        yy = y + 0.157 + k * 1.338
                        box(X - 0.084, yy, z + 0.961, 0.182, 0.357, 2.605, "gl1")
                        for dy in [-0.225, 0.225]:
                            box(X - 0.269, yy + dy, z + 0.861, 0.59, 0.138, 2.842, BR)
            box(X - 0.225, y + 2.35, 11.107, 0.271, 1.696, 1.688, "二号楼 · 深红底牌")
            glyph("2", (X - 0.374, y + 2.35, 11.971), (0, -1, 0), (0, 0, 1), 1.166, 0.118, ICE, SS)
            box(X - 0.096, y + 3.991, 21.494, 0.84, 12.594, 0.231, WH)
            for j in range(5):
                z = j * 4.33
                for k in range(4):
                    yy = y - 4.929 + (k - 1.5) * 1.555
                    box(X - 2.127, yy, z + 0.513, 0.082, 1.508, 3.983, C(["gl3", "gl2", "玻璃 · 灰蓝"]))
                    box(X - 2.221, yy - 0.762, z + 0.516, 0.146, 0.065, 4.049, INK)
                    box(X - 2.184, yy, z + 2.526, 0.106, 1.588, 0.066, SS)
                box(X - 2.101, y - 4.921, z + 0.374, 0.328, 6.779, 0.278, "门厅 · 夹丝玻璃")
            for k in [-1, 1]:
                box(X - 1.153, y - 4.926 + k * 3.344, 0.124, 3.83, 0.571, 25.474, BR)
                box(X - 1.183, y - 4.926 + k * 3.344, 25.571, 4.017, 0.671, 0.126, WH)
            box(X - 1.386, y - 4.922, 23.701, 3.258, 7.09, 0.279, AL)


def build():
    bladehall()
    facades()
    yard()
