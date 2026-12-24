"""Xiasha site-specific material and detailing vocabulary. Units in metres. MIT."""

from campus_core import *
from math import sqrt, radians

SS = "锌灰 · 银边"
AL = "铝板 · 浅雾"
DK = "深青 · 氟碳"
W = "骨白 · 金属"
RM = "檐口 · 米白水刷石"
GL = "玻璃 · 灰蓝"
GL1 = "玻璃 · 浅青"
BK = "屋面 · 沥青毡"
WH = "缟白 · 中轴石"
LIM = "浅色 · 花岗岩"
MAT = "广场 · 磨面芝麻灰"
RV = "舞台 · 红色花岗岩"
GOLD = "金霞 · 拉丝铜"
BROWN = "褐红 · 砖墙"
RED = "陶红 · 细缝面砖"
RB = "幕墙 · 立砖"
LIB = "58 · 图书馆近景"
LAB = "59 · 实验与教学楼"
LAND = "60 · 中轴园景"
WALL = "银杏 · 奶灰石材"
CAP = "银杏 · 槽口压顶"
SAT = "银杏 · 拉丝包柱"
SILT = "银杏 · 淡青镀膜"
FELT = "银杏 · SBS卷材"
B3 = "陶板 · 琥珀砂面"
B2 = "陶板 · 秋霞细缝"
P25 = "试验塔 · 杏粉陶板"
P25B = "试验塔 · 褐缝"
P25C = "试验塔 · 米黄铝镁板"
GLS = "退晕 · 清透玻璃"
ALU = "退晕 · 象牙铝框"
MIR = "退晕 · 浅青玻璃"
DGL = "退晕 · 冰青背板"
GAUZE = ["帷幕 · " + str(j) for j in range(5)]
SHEET = ["帘后 · " + str(j) for j in range(5)]
DARK = "字牌 · 墨黑铸钢"
GILT = "字牌 · 黄铜包边"
WATER = "玉泉 · 池水"
SIGN = json.loads((here / "reliefs.json").read_text("utf8"))


def clear_skin(name, colour, amount):
    # A single thin coated sheet: transmitted rays do not need to leave a glass solid.
    m = D.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    n = nt.nodes
    link = nt.links.new
    n.clear()

    def node(k, x, y):
        b = n.new("ShaderNode" + k)
        b.location = (x, y)
        return b

    out = node("OutputMaterial", 440, 40)
    t = node("BsdfTransparent", -120, 80)
    t.inputs["Color"].default_value = basecol(colour)
    g2 = node("BsdfAnisotropic", -120, -140)
    g2.inputs["Color"].default_value = basecol("E2F0EE")
    g2.inputs["Roughness"].default_value = 0.097
    f = node("Fresnel", -660, 230)
    f.inputs["IOR"].default_value = 1.51
    k = node("Math", -400, 220)
    k.operation = "ADD"
    k.inputs[1].default_value = amount
    link(f.outputs[0], k.inputs[0])
    m2 = node("MixShader", 176, 80)
    link(k.outputs[0], m2.inputs[0])
    link(t.outputs[0], m2.inputs[1])
    link(g2.outputs[0], m2.inputs[2])
    link(m2.outputs[0], out.inputs[0])
    # Keep the clay transition of the shared, animated site controller.
    src = mat("gl1").node_tree.nodes.get("白模转场")
    if src:
        show = node("Group", 257, 536)
        show.node_tree = src.node_tree
        clay = node("BsdfDiffuse", 284, 287)
        clay.inputs[0].default_value = (0.472, 0.538, 0.588, 1)
        mask = node("MixShader", 612, 151)
        link(show.outputs[0], mask.inputs[0])
        link(m2.outputs[0], mask.inputs[1])
        link(clay.outputs[0], mask.inputs[2])
        link(mask.outputs[0], out.inputs[0])
        out.location = (911, 64)
    m.diffuse_color = (*basecol(colour)[:3], 0.28)
    return m


def bounce(m, amount, colour):
    nt = m.node_tree
    p = nt.nodes.get("Principled BSDF")
    for key, v in (("Emission Color", basecol(colour)), ("Emission Strength", amount)):
        port = p.inputs[key]
        if port.is_linked:
            nt.links.remove(port.links[0])
        port.default_value = v


def materials():
    patterned(WALL, "libstone", "A99786", "E3D9CD", 1.3, 0.6, 0.63, 0, 0.002)
    patterned(CAP, "liblight", "BFB5AA", "EFE6DA", 4, 0.53, 0.6, 0, 0.0015)
    patterned(SAT, "silver", "A79480", "DAD1C6", 2, 0.34, 0.99, 0.53, 0.0007)
    patterned(FELT, "roof", "1F2122", "454644", 1.4, 0.7, 0.86, 0.012, 0.003)
    patterned(ALU, "silver", "A4A59E", "D6D4CF", 2, 0.36, 0.96, 0.59, 0.001)
    patterned(GILT, "silver", "B2803E", "FDE7A4", 4.0, 0.25, 0.98, 0.59, 0.0007)
    patterned(DARK, "steel", "141310", "29241D", 5, 0.33, 0.995, 0.69, 0.0009)
    clear_skin(GLS, "FFFEF8", 0.043)
    clear_skin(MIR, "E3EEEA", 0.149)
    clone(DGL, "gl2", "2E4A4E", 0.84, 0.234, 0.23)
    clone(SILT, "gl4", "849891", 0.83, 0.248, 0.32)
    for j, col in enumerate(["D4D7CD", "CECEC0", "BDC1B9", "E9E9DC", "A4B4AE"]):
        bounce(clone(GAUZE[j], "liblight", col, 0.93, 0.82, 0), 0.286, col)
        clone(SHEET[j], "gl1", ["303032", "353C3C", "253432", "494B47", "232727"][j], 0.815, 0.6, 0.041)
    colorbrick(B3, "A88664", "8E644A", "C3AF94", 0.224, 0.069)
    colorbrick(B2, "B88D71", "A3745E", "B4A690", 0.241, 0.072)
    patterned(P25, "libstone", "B2856A", "DFBEA0", 0.94, 0.55, 0.82, 0, 0.0029)
    patterned(P25B, "libash", "806552", "B58D7B", 3.1, 0.59, 0.74, 0, 0.0024)
    patterned(P25C, "liblight", "D6BD9D", "E6D7B5", 1.5, 0.47, 0.93, 0.09, 0.0007)
    clone(WATER, "广场 · 晴水", "25392A", 0.954, 0.124, 0.23)


def pane(p, x, y, z, w, h, m):
    q(p(x - w / 2, y, z), p(x + w / 2, y, z), p(x + w / 2, y, z + h), p(x - w / 2, y, z + h), m)


def cloth(p, x, y, z, w, h, shade=None, folds=None):
    if w < 0.075:
        return
    n = folds or max(round(w / 0.19), 2)
    matkey = shade or C(GAUZE[:4])
    taper = U(0.902, 1.031)
    offset = U(-0.06, 0.06)
    for j, u in enumerate(steps(-0.5 * w, 0.5 * w, n * 3)):
        dy = [-0.024, 0.023, 0.015][j % 3] + U(-0.009, 0.009)
        a = p(x + u, y + dy, z + U(-0.012, 0.032))
        b = p(x + u * taper + offset, y + dy * 0.74, z + h)
        if j:
            q(c, a, b, d, matkey)
        c, d = a, b


def study_window(p, b, x, y, z, w, h, part=4, pull=None, sill=True, film=GLS, frame=ALU, open_sash=False):
    # Window face -Y, interior towards +Y. Curtains use their own fluted geometry.
    b(x, y + 0.209, z, w, 0.047, h, C(SHEET))
    b(x, y + 0.074, z, w, 0.216, 0.055, frame)
    b(x, y + 0.074, z + h - 0.047, w, 0.224, 0.054, frame)
    fraction = pull if pull is not None else C([1, 0.981, 0.84, 0.65, 0.35, 0.15, 0.05, 0.02])
    wo = w * fraction
    side = U(0.26, 0.74)
    shade = C(GAUZE)
    if side > 0.61 and R() < 0.23:
        cloth(p, x - 0.5 * (w - wo), y + 0.123, z + 0.042, wo, h - 0.079, shade)
    else:
        cloth(p, x - 0.5 * (w - wo * side), y + 0.123, z + 0.042, wo * side, h - 0.079, shade)
        cloth(p, x + 0.5 * (w - wo * (1 - side)), y + 0.123, z + 0.042, wo * (1 - side), h - 0.079, shade)
    for k in range(part + 1):
        u = x + (k / part - 0.5) * w
        b(u, y - 0.022, z, 0.059 if k % 2 else 0.079, 0.108, h, frame)
    b(x, y - 0.02, z + h * 0.742, w, 0.104, 0.064, frame)
    if sill:
        b(x, y - 0.033, z - 0.051, w + 0.14, 0.36, 0.087, CAP)
    if not open_sash:
        pane(p, x, y, z, w, h, film)
    else:
        k = rng.randrange(part)
        wd = w / part
        xm = x - w * 0.5 + wd * (k + 0.5)
        for i in range(part):
            if i != k:
                pane(p, x - w * 0.5 + wd * (i + 0.5), y, z, wd, h, film)
        pane(p, xm, y, z, wd, h * 0.744, film)
        a = p(xm - wd * 0.5, y, z + h)
        aa = p(xm + wd * 0.5, y, z + h)
        c = p(xm - wd * 0.5, y - 0.24, z + h * 0.755)
        cc = p(xm + wd * 0.5, y - 0.24, z + h * 0.755)
        q(c, cc, aa, a, film)
        path((a, c, cc, aa), 0.034, frame, 5)


def fluted(x, y, z, h, r, skin, n=40):
    cyl(x, y, z, r, h, skin, n)
    for Z in steps(z + 0.035, z + h - 0.046, max(1, round(h / 1.045))):
        cyl(x, y, Z, r + 0.003, 0.013, "joint", n)
        cyl(x, y, Z + 0.013, r + 0.004, 0.012, skin, n)


def plate(p, b, x, y, z, w, h, m, seam="stonemortar", nx=5, ny=3, depth=0.092):
    b(x, y, z, w, depth, h, m)
    for j in range(1, nx):
        b(x + w * (j / nx - 0.5), y - depth * 0.5, z, 0.023, 0.01, h, seam)
    for j in range(1, ny):
        b(x, y - depth * 0.5, z + j * h / ny, w, 0.01, 0.022, seam)
