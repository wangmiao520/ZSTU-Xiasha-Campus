"""Southern campus axis. Seasonal turf retains the original project shader graph. MIT."""

from xs_detail import *

TURF = "庭草 · 低剪草坪与林下青草"
BANNER = "院旗 · 玫红织物"
FLAGSTONE = "园路 · 芝麻灰荔枝面"
PATH = "园路 · 淡褐石板"


def garden_surface():
    # Preserve the spatial, animated snow and opening clay masks from the original lawn.
    # Feed just the diffuse, height and roughness branches from the two ground scans.
    turf = mat("草坪 | 秋季短草和浅层腐殖质").copy()
    turf.name = TURF
    nt = turf.node_tree
    nodes = nt.nodes
    link = nt.links.new
    p = nodes.get("Principled BSDF")
    port = p.inputs["Base Color"]
    ctrl = mat("lawn").node_tree.nodes
    out = next(n for n in nodes if n.type == "OUTPUT_MATERIAL")

    def make(t, x, y):
        n = nodes.new("ShaderNode" + t)
        n.location = (x, y)
        return n

    P = make("NewGeometry", -1650, 1710)
    grad = make("TexNoise", -1304, 1710)
    grad.inputs["Scale"].default_value = 0.122
    grad.inputs["Detail"].default_value = 5.03
    grad.inputs["Roughness"].default_value = 0.719
    link(P.outputs["Position"], grad.inputs["Vector"])
    mul = make("MixRGB", -1000, 1710)
    mul.inputs[1].default_value = (0.5, 0.612, 0.481, 1)
    mul.inputs[2].default_value = (1.23, 1.18, 0.876, 1)
    link(grad.outputs["Fac"], mul.inputs[0])
    tint = make("MixRGB", 912, 1104)
    tint.blend_type = "MULTIPLY"
    tint.inputs[0].default_value = 0.91
    link(port.links[0].from_socket, tint.inputs[1])
    link(mul.outputs[0], tint.inputs[2])
    link(tint.outputs[0], port)
    for n in nodes:
        if n.type == "BUMP":
            n.inputs["Distance"].default_value = 0.0274
    snow = make("Group", 1460, 815)
    snow.node_tree = ctrl["迎风积雪"].node_tree
    snow.label = "迎风积雪"
    for i, num in enumerate([0, 0.281, 0.903, 0.998]):
        snow.inputs[i].default_value = num
    coat = make("MixShader", 1736, 461)
    link(snow.outputs[1], coat.inputs[0])
    link(p.outputs[0], coat.inputs[1])
    link(snow.outputs[0], coat.inputs[2])
    white = make("Group", 1680, 1183)
    white.node_tree = ctrl["白模转场"].node_tree
    base = make("BsdfDiffuse", 1753, 214)
    base.inputs[0].default_value = (0.49, 0.51, 0.532, 1)
    mix = make("MixShader", 2077, 527)
    link(white.outputs[0], mix.inputs[0])
    link(coat.outputs[0], mix.inputs[1])
    link(base.outputs[0], mix.inputs[2])
    out.location = (2355, 476)
    link(mix.outputs[0], out.inputs["Surface"])
    patterned(BANNER, "ivory", "96294B", "D95871", 3.26, 0.78, 0.992, 0, 0.0016)
    patterned(FLAGSTONE, "libash", "75716A", "BBB6AB", 1.63, 0.63, 0.593, 0, 0.0022)
    patterned(PATH, "pavers", "7E7972", "BEB6A5", 1.19, 0.7, 0.448, 0, 0.0031)
    override(get("中轴 | 草坪"), {"lawn": TURF, "aqua": WATER, "pavers": PATH, "lime": CAP})
    override(get("3号楼 | 内院"), {"lawn": TURF})
    override(get("2号楼 | 内院"), {"lawn": TURF})
    override(get("世纪广场 | 同心铺装"), {"广场 · 晴水": WATER, "lawn": TURF})
    override(get("世纪广场 | 环形水池"), {"广场 · 晴水": WATER})
    # Furrows and broad weathering break up the pale stone grid.
    change = {}
    for j, k in enumerate(["A59789", "A09081", "897F71", "BAA594", "928D89"]):
        key = "广场 · 拼石" + str(j)
        name = "广场 · 火烧面石板" + str(j)
        patterned(name, key, k, "D1C7BC", 1.146, 0.588, 0.463, 0, 0.0029)
        change[key] = name
    override(get("世纪广场 | 暖彩"), change)


def grass():
    # Reuse the site's own six detailed grass assemblages, made of jointed and tapered
    # blade meshes. One point per clump keeps the .blend small and fully editable.
    scat = [[] for k in range(6)]

    def sprout(x, y, z, scale, kind=-1):
        a = U(0, tau)
        i = kind if kind >= 0 else C([0, 1, 2, 0, 1, 2, 0, 1, 2, 3, 4])
        sc = (scale * U(0.77, 1.135), scale * U(0.677, 1.086), scale * U(0.634, 0.897))
        scat[i].append(((x, y, z), (0.0, 0.0, a), sc))

    for i in range(217):
        y = 32.156 + i * 0.277
        for j in range(145):
            x = -19.867 + j * 0.2757 + U(-0.101, 0.101)
            yy = y + U(-0.128, 0.128)
            if yy > 91.926 or abs(x) > 19.956:
                continue
            if (yy < 36.022 and abs(x) < 8.073 + (36.022 - yy) * 0.515) or (
                yy > 77.907 and abs(x) < 4.04 + (yy - 77.907) * 0.221
            ):
                continue
            if 55.638 < yy < 56.46 and abs(x) < 3.871:
                continue
            wind = 0.957 + 0.121 * sin(y * 1.24 + sin(0.914 * x)) + 0.093 * sin(x * 0.44 + yy * 0.31)
            if R() < 0.963:
                sprout(x, yy, 0.289, U(0.824, 1.412) * wind)
    for i in range(21317):
        x = U(-19.872, 19.872)
        y = U(36.163, 77.842)
        if 55.42 < y < 56.73 and abs(x) < 3.611:
            continue
        sprout(x, y, 0.288, U(0.839, 1.186), C([0, 1, 2]))
    for s in [-1, 1]:
        for i in range(687):
            sprout(s * U(19.678, 19.923), U(32.192, 91.894), 0.289, U(0.529, 0.901))
        for i in range(486):
            a = U(0, tau)
            xx = 6.449 * s + 2.756 * cos(a)
            yy = 54.641 + 1.841 * sin(a)
            sprout(xx, yy, 0.29, U(0.89, 1.494), C([3, 4, 5, 5]))
        for i in range(2156):
            xx = U(-100.923, -84.82)
            yy = 273 + s * U(9.89, 15.931)
            if abs(xx + 95.874) < 4.431 or abs(xx + 84.575) < 4.091:
                sprout(xx, yy, 0.391, U(0.85, 1.551))
    for j, items in enumerate(scat):
        if not items:
            continue
        key = "grass_" + str(j) if j < 5 else "bristle"
        prototype = get("近景 · " + key + " ×")
        name = "中轴草坪 | " + key + " × " + str(len(items))
        m = D.meshes.new(name)
        pts, angles, scales = zip(*items)
        m.vertices.add(len(items))
        m.vertices.foreach_set("co", np.asarray(pts, "f").ravel())
        m.update()
        for key2, vals in [("angles", angles), ("scales", scales)]:
            attr = m.attributes.new(key2, "FLOAT_VECTOR", "POINT")
            attr.data.foreach_set("vector", np.asarray(vals, "f").ravel())
        m.update()
        ob = D.objects.new(name, m)
        collect(LAND).objects.link(ob)
        # Reduce the deckle of broad grass blades and re-instance a finer taper.
        group = prototype.modifiers[0].node_group.copy()
        group.name = "短草 · " + key
        old = group.nodes["source"].inputs["Object"].default_value
        stock = old.copy()
        stock.name = "草茎原型 · " + key
        stock.data = old.data.copy()
        stock.data.name = stock.name
        old.users_collection[0].objects.link(stock)
        me = stock.data
        ids = [62, 81, 73, 51, 63, 26][j]
        co = np.empty(len(me.vertices) * 3, "f")
        me.vertices.foreach_get("co", co)
        blades = co[: ids * 21].reshape(ids, 7, 3)
        for a, b in [(0, 1), (2, 3), (4, 5)]:
            center = (blades[:, a] + blades[:, b]) * 0.5
            for t in (a, b):
                blades[:, t] = center + (blades[:, t] - center) * 0.598
        me.vertices.foreach_set("co", co)
        me.update()
        group.nodes["source"].inputs["Object"].default_value = stock
        ob.modifiers.new("随形排布", "NODES").node_group = group
        ob["来源"] = "分蘖草株 · " + key
        ob["实拍校订"] = "图书馆中轴 · 立体草簇"
        # The base material takes over when the animated snow layer covers the blades.
        for f, val in [
            (1, True),
            (196, True),
            (197, False),
            (2210, False),
            (2211, True),
            (2722, True),
            (2723, False),
            (5170, False),
            (5171, True),
        ]:
            ob.hide_render = val
            ob.keyframe_insert(data_path="hide_render", frame=f)
        ob.hide_render = False
        new.append(ob)
    print("BLADE_CLUMPS", sum(map(len, scat)), flush=True)


def stone():
    # Axis boulder, longitudinal veins and fractured weathering on its exposed face.
    k = "叠翠 · 风化石英脉"
    m = mat("greystone").copy()
    m.name = k
    n = m.node_tree.nodes
    link = m.node_tree.links.new
    bs = n.get("Principled BSDF")

    def node(key, x, y):
        v = n.new("ShaderNode" + key)
        v.location = (x, y)
        return v

    pos = node("NewGeometry", -1540, -1781)
    vec = node("VectorMath", -1303, -1740)
    vec.operation = "MULTIPLY"
    link(pos.outputs["Position"], vec.inputs[0])
    vec.inputs[1].default_value = (2.276, 1.209, 0.556)
    texture = node("TexNoise", -1100, -1689)
    link(vec.outputs[0], texture.inputs["Vector"])
    texture.inputs["Scale"].default_value = 1.721
    texture.inputs["Detail"].default_value = 5.7
    texture.inputs["Roughness"].default_value = 0.67
    texture.inputs["Distortion"].default_value = 0.233
    pat = node("ValToRGB", -840, -1753)
    link(texture.outputs[0], pat.inputs[0])
    ramp = pat.color_ramp
    ramp.elements[0].position = 0.161
    ramp.elements[0].color = (0.18, 0.172, 0.158, 1)
    ramp.elements[1].position = 0.825
    ramp.elements[1].color = (1.491, 1.47, 1.448, 1)
    for t, v in [
        (0.31, 0.597),
        (0.349, 0.361),
        (0.458, 0.731),
        (0.471, 0.281),
        (0.52, 0.881),
        (0.6, 1.13),
        (0.64, 1.361),
        (0.65, 0.683),
        (0.691, 0.79),
    ]:
        ramp.elements.new(t).color = (v * 1.039, v, v * 0.923, 1)
    mix = node("MixRGB", -444, -1646)
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 0.871
    col = bs.inputs["Base Color"]
    link(col.links[0].from_socket, mix.inputs[1])
    link(pat.outputs[0], mix.inputs[2])
    link(mix.outputs[0], col)
    bump = node("Bump", -158, -1732)
    bump.inputs["Distance"].default_value = 0.043
    bump.inputs["Strength"].default_value = 0.394
    norm = bs.inputs["Normal"]
    if norm.is_linked:
        link(norm.links[0].from_socket, bump.inputs["Normal"])
    link(pat.outputs[0], bump.inputs["Height"])
    link(bump.outputs["Normal"], norm)
    ob = get("南门草坪 | 主景石")
    me = ob.data
    verts = np.empty(len(me.vertices) * 3, "f")
    me.vertices.foreach_get("co", verts)
    p = verts.reshape(-1, 3)
    idx = np.empty(len(me.polygons), "i")
    me.polygons.foreach_get("material_index", idx)
    starts = np.empty(len(me.polygons), "i")
    me.polygons.foreach_get("loop_start", starts)
    ids = np.empty(len(me.loops), "i")
    me.loops.foreach_get("vertex_index", ids)
    sel = np.unique(ids[starts[idx == me.materials.find("stone")][:, None] + np.arange(4)])
    x, y, z = p[sel].T
    outcrop = (
        0.91 * np.sin(3.28 * x + 0.37 * z)
        + 0.62 * np.sin(5.83 * x - 0.71 * z)
        + 0.88 * np.sin(8.39 * x + 0.48 * np.cos(3 * z))
        + 0.32 * np.cos(23 * x + 1.911 * z)
    )
    p[sel, 1] = 56 + (y - 56) * 0.72 + 0.047 * outcrop
    p[sel, 2] = z - 0.116 * np.sin(4.643 + x * 0.62) + 0.039 * np.sin(x * 2.167) * np.sin(y)
    me.vertices.foreach_set("co", verts)
    me.update()
    override(ob, {"stone": k})
    for s in (-1, 1):
        for i in range(41):
            x = U(-4.382, 4.391)
            y = U(54.561, 54.995) if s < 0 else U(57.011, 57.364)
            plant(C(["tuft0", "tuft1", "tuft2"]), x, y, 0.282, U(0.212, 0.613))
        for i in range(19):
            x = U(-4.531, 4.082)
            y = U(54.58, 55.062) if s < 0 else U(56.967, 57.192)
            plant(
                "MOSS_" + str(rng.randrange(7)),
                x,
                y,
                0.23,
                (U(0.125, 0.416), U(0.129, 0.373), U(0.081, 0.215)),
            )


def grounds():
    with group("园景 | 灯杆旗、树支架与庭园灯", LAND):
        for s in [-1, 1]:
            for Y in [118, 141, 155, 182, 201.5, 39.1, 53.3, 67.5, 81.7]:
                x = s * (15.47 if Y > 110 else 24.16)
                if Y < 110:
                    plant("lamps", x, Y, 0.104)
                for z in (2.343, 3.737):
                    tube((x - 0.754, Y, z), (x + 0.754, Y, z), 0.023, SS, 6)
                for side in [-1, 1]:
                    for j in range(6):
                        u0 = 0.147 + j * 0.097
                        u1 = u0 + 0.097

                        def v(u, z):
                            return (x + side * u, Y + 0.049 * sin(16 * u + 0.713 * z + 0.257 * Y), z)

                        q(v(u0, 2.351), v(u1, 2.351), v(u1, 3.729), v(u0, 3.729), BANNER)
                    for z in [2.444, 3.633]:
                        tube(v(0.168, z), v(0.686, z), 0.008, "sunflower", 5)
                    # Crest motif woven as two fine ivory threads.
                    for z in [2.573, 2.699, 2.834, 2.975, 3.107, 3.239, 3.376, 3.511]:
                        tube(v(0.338, z), v(0.487, z + 0.052), 0.012, WH, 5)
            for j in range(9):
                y = 34.5 + 7.1 * j
                x = s * 22.4
                for a in [pi * 0.11, pi * 0.785, pi * 1.481]:
                    tube(
                        (x + 1.1 * cos(a), y + 1.032 * sin(a), 0.318),
                        (x + 0.221 * cos(a), y + 0.221 * sin(a), 2.204),
                        0.041,
                        "wood",
                        7,
                    )
                ring(x, y, 2.146, 0.261, 0.064, 0.079, "iron", n=18)
                for k in range(22):
                    a = U(0, tau)
                    r = U(0.445, 1.118)
                    plant(
                        C(["tuft0", "tuft1", "tuft2"]),
                        x + r * cos(a),
                        y + r * sin(a),
                        0.309,
                        U(0.392, 0.893),
                    )
                X = 19.28 * s
                Y = y + 0.491
                box(X, Y, 0.292, 0.53, 0.471, 0.528, WALL)
                box(X, Y, 0.815, 0.553, 0.504, 0.061, CAP)
                for side in [-1, 1]:
                    tube((X, Y + side * 0.21, 0.584), (X, Y + side * 0.249, 0.584), 0.134, DK, 12)
                    tube((X, Y + side * 0.244, 0.584), (X, Y + side * 0.258, 0.584), 0.092, "lamp", 12)
            for j in range(10):
                Y = 118 + j * 9.9
                X = s * 17.66
                for a in [pi * 0.233, pi * 0.851, pi * 1.575]:
                    tube(
                        (X + 0.981 * cos(a), Y + 0.959 * sin(a), 0.306),
                        (X + 0.136 * cos(a), Y + 0.136 * sin(a), 1.978),
                        0.044,
                        "wood",
                        7,
                    )
                for k in range(17):
                    a = U(0, tau)
                    r = U(0.357, 0.93)
                    plant("tuft1", X + r * cos(a), Y + r * sin(a), 0.288, U(0.366, 0.736))
        # Slab joints are set into the pedestrian axis clear of the pools.
        for s in [-1, 1]:
            for x in steps(8.713, 19.27, 12):
                box(s * x, 166.774, 0.108, 0.015, 95.398, 0.002, "warmjoint")
            for y in steps(119.07, 214.466, 80):
                box(14 * s, y, 0.108, 10.669, 0.016, 0.003, "warmjoint")
            for i in range(5):
                y = 125 + i * 18
                for j in range(3):
                    r = U(0.528, 0.779)
                    plant("bbus", s * 4.575, y - 5.16 + 5.114 * j, 0.679, (1.414, 1.179, r))
                for j in range(11):
                    for k in range(3):
                        plant(
                            "hedge_pla",
                            s * (2.803 + 0.897 * k),
                            y - 6.792 + j * 1.36,
                            0.314,
                            (1.03, 1.371, U(0.621, 0.743)),
                            0,
                        )
            for i in range(14):
                x = 27.718 + s * U(0.064, 0.784)
                y = 25 + i * 5.838
                if R() < 0.174:
                    continue
                plant(
                    "sedan" + str(rng.randrange(8)),
                    s * x,
                    y,
                    0.112,
                    U(0.94, 1.011),
                    pi * 0.5 + C([0, pi]) + U(-0.044, 0.047),
                )
    with group("园景 | 花坛与旗台侧花池", LAND):
        for s in [-1, 1]:
            x = s * 9.955
            y = 296.256
            box(x, y, 0.746, 4.772, 3.682, 0.307, "中轴 · 花箱")
            box(x, y, 1.039, 4.183, 3.321, 0.017, "soil")
            for i in range(7):
                for k in range(6):
                    plant(
                        "bed2",
                        x + (i - 3) * 0.604 + U(-0.06, 0.06),
                        y + (k - 2.5) * 0.549 + U(-0.048, 0.048),
                        1.044,
                        (0.834, 0.777, U(0.622, 0.85)),
                    )
            for j in range(14):
                plant(
                    "BLOOM_" + str(rng.randrange(8)),
                    x + U(-1.844, 1.838),
                    y + U(-1.464, 1.478),
                    1.088,
                    U(0.262, 0.421),
                )
            for i in range(17):
                a = 0.233 + i * 0.068
                x = s * (31.13 * cos(a))
                y = 269 + 31.13 * sin(a)
                plant("bed2", x, y, 0.651, (0.975, 0.972, 0.988))
            for k in range(19):
                Y = 305.536 + U(-0.529, 0.476)
                plant(
                    "ride" + str(rng.randrange(8)),
                    s * (24.512 + k * 0.738),
                    Y,
                    0.148,
                    U(0.872, 0.973),
                    pi * 0.5 + C([0, pi]) + U(-0.283, 0.311),
                )
            for k in range(13):
                Y = 308.536 + U(-0.224, 0.321)
                plant(
                    "ride" + str(rng.randrange(8)),
                    s * (25.212 + k * 0.796),
                    Y,
                    0.148,
                    U(0.889, 0.973),
                    pi * 0.5 + C([0, pi]) + U(-0.183, 0.281),
                )
            for i in range(24):
                x = s * U(18.476, 20.261)
                y = U(35.037, 88.334)
                plant("tuft1", x, y, 0.283, U(0.163, 0.509))
            for i in range(11):
                x = s * U(4.336, 10.951)
                y = U(52.117, 56.226)
                plant("FERN_" + str(rng.randrange(4)), x, y, 0.284, U(0.287, 0.739))
            for i in range(8):
                x = s * U(4.336, 10.951)
                y = U(52.117, 56.226)
                plant(
                    "MOSS_" + str(rng.randrange(7)),
                    x,
                    y,
                    0.171,
                    (U(0.326, 0.829), U(0.246, 0.717), U(0.211, 0.523)),
                )
    # Darker scooters are common here. Keep the pedestrians and parked pairs scattered.
    for s in [-1, 1]:
        for j in range(3):
            for i in range(6):
                x = s * (14.643 + 2.858 * i + U(-0.133, 0.128))
                if (j + i + s) % 6 == 0:
                    continue
                if j == 0:
                    plant(
                        "sedan" + str(C([0, 0, 2, 3, 2, 6, 1])),
                        x,
                        102.511 + U(-0.209, 0.286),
                        0.108,
                        U(0.913, 1.025),
                        pi * 0.5 + C([0, pi]) + U(-0.101, 0.106),
                    )
                if j == 1:
                    for k in range(4):
                        plant("tuft1", s * U(24.661, 25.838), U(115.509, 194.031), 0.107, U(0.499, 0.821))
                if j == 2 and i == 0:
                    for X in [84.596, 87.427, 90.79]:
                        plant("bbus", X, 273 + 13.637 * s, 0.147, U(0.83, 1.441))
    for key in list(scatterers):
        if key[1] == "55 · 街景和园艺" and key[0] not in {"plaza_hedge"}:
            scatterers[(key[0], LAND)].extend(scatterers.pop(key))


def build():
    garden_surface()
    grass()
    stone()
    grounds()
