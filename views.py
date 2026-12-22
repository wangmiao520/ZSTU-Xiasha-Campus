"""Render selected architectural stills from the editable project. Blender 4.4."""

import argparse
import sys
import time
from pathlib import Path

import bpy
from mathutils import Vector

S = bpy.context.scene
D = bpy.data
# (time in the scene, camera centre in metres, point of interest, full-frame lens, shift)
shots = {
    "library": (991, (6.41, 146, 69.4), (0, 272.98, 21.47), 28.5, 0.018),
    "facade": (1044, (-29, 237, 8.36), (0, 319, 23.975), 26, 0),
    "plaza": (1063, (3, 227, 64), (0, 269, 0), 21, 0),
    "building2": (1835, (35.2, 256.34, 20.59), (111, 262.613, 9.9), 30, 0),
    "west": (1778, (68.07, 270.371, 7.141), (108.61, 273.52, 8.786), 24, 0.01),
    "lobby": (1771, (103.01, 272.95, 1.951), (119.57, 274.114, 3.243), 20, 0.019),
    "courtyard": (1764, (137.13, 273.27, 4.31), (184, 273, 8.46), 23, 0.01),
    "brick": (1713, (121, 189, 18.478), (153, 245, 12), 29, 0.015),
    "shang": (4455, (-201, 347, 44), (-250, 490, 44), 29, -0.034),
    "shang-east": (1180, (-98, 483, 57), (-251, 491, 36), 29, 0),
    "shang-entry": (650, (-276.5, 456.1, 4.05), (-277.2, 475, 5.06), 22, 0.025),
    "stands": (1695, (372, 150, 21.5), (451.5, 154, 7.32), 29, 0),
    "stadium": (1698, (343, 78.714, 37.414), (429, 166.64, 6.252), 24, 0.012),
    "courts": (1124, (422, 152, 103), (430, 354, 5.8), 25, 0),
    "shelter": (1160, (326.6, 243.6, 31.74), (377, 321, 9.468), 23.1, 0),
    "trusses": (1192, (325, 302.6, 2.8), (361, 316.02, 4.75), 19, 0.02),
    "gym": (1197, (349, 320.44, 16.61), (380, 448.66, 13.69), 30, 0),
    "track": (1220, (432, 338, 27.5), (497, 421, 4), 25, 0),
    "swimming": (1137, (458.51, 167.39, 24.02), (522, 221, 8.6), 30, 0),
    "construction": (967, (402, 22.541, 52.996), (520, 122, 22.566), 31, 0.047),
    "residence": (1184, (474, 470, 43), (414, 613, 25), 37, 0.007),
    "roof": (1030, (-107, 184, 46), (-157, 253, 21.711), 27, 0),
    "student": (894, (330, 521, 66.1), (236, 452, 18.2), 31, 0.008),
    "north": (1240, (250, 412, 53), (127, 465, 32.9), 29, 0),
    "clock": (916, (344.714, 294, 19.334), (292, 270, 10.232), 30, 0.021),
    "pond": (471, (-76.11, 169.16, 2.37), (-61.115, 189.814, 3.19), 25, 0.036),
    "gate": (714, (3.08, -5.352, 3.44), (0, 24.1, 2.61), 32, 0.03),
    "museum": (1010, (-18.149, 8.462, 7.424), (-72, 44.284, 11.994), 30, 0),
    "snow": (2364, (-6.381, 168.996, 54.78), (0, 278, 21), 26.17, 0.006),
}
labels = {
    "library": "01 · 图书馆与世纪广场",
    "facade": "02 · 图书馆南立面",
    "plaza": "03 · 世纪广场俯视",
    "building2": "04 · 二号楼西门厅与南楼",
    "west": "05 · 二号楼西门厅正面",
    "lobby": "06 · 二号楼门厅内景",
    "courtyard": "07 · 二号楼教学庭院",
    "brick": "08 · 二号楼南楼砖墙",
    "shang": "09 · 尚＋大楼与裙房",
    "shang-east": "10 · 尚＋大楼东面",
    "shang-entry": "11 · 尚＋大楼入口",
    "stands": "12 · 万人体育场东看台",
    "stadium": "13 · 万人体育场与蓝跑道",
    "courts": "14 · 东西风雨球场",
    "shelter": "15 · 风雨球场外观",
    "trusses": "16 · 风雨球场内景",
    "gym": "17 · 体育馆与露天球场",
    "track": "18 · 北田径场",
    "swimming": "19 · 游泳馆西面",
    "construction": "20 · 在建科研实验楼",
    "residence": "21 · 生活一区与在建五号楼",
    "roof": "22 · 三号楼实验屋顶",
    "student": "23 · 学生活动中心",
    "north": "24 · 北教学区与二十五号楼",
    "clock": "25 · 宝铎楼与二号楼东口",
    "pond": "26 · 睡莲池与湖岸",
    "gate": "27 · 南门中轴",
    "museum": "28 · 丝绸博物馆",
    "snow": "29 · 世纪广场雪景",
}
COLL = "57 · 建筑摄影机位"


def cameras():
    """Create named still cameras. These have no timeline bindings and never change the tour."""
    coll = D.collections.get(COLL)
    if not coll:
        coll = D.collections.new(COLL)
        S.collection.children.link(coll)
    for key, (fr, eye, aim, lens, shift) in shots.items():
        title = "定帧 " + labels[key] + " F" + str(fr)
        ob = next((o for o in coll.objects if o.get("view_id") == key), None)
        if ob is None:
            data = D.cameras.new(title)
            ob = D.objects.new(title, data)
            coll.objects.link(ob)
        ob.data.sensor_width = 36
        ob.data.clip_start = 0.075
        ob.data.clip_end = 12000
        ob.data.dof.use_dof = False
        ob.data.display_size = 0.65
        ob.data.lens = lens
        ob.data.shift_y = shift
        ob.location = eye
        ob.rotation_euler = (Vector(aim) - Vector(eye)).to_track_quat("-Z", "Y").to_euler()
        ob["view_id"] = key
        ob["推荐帧"] = fr
        ob["摄影目标"] = list(aim)
    note = D.texts.get("01_单帧机位索引") or D.texts.new("01_单帧机位索引")
    note.from_string(
        "建筑摄影机位  /  2560 × 1440\n\n在集合“57 · 建筑摄影机位”中选择对应相机，Ctrl + 小键盘 0 设为当前相机，跳到推荐帧，按 F12。\n回到主航线时选择“"
        + S.camera.name
        + "”并再按 Ctrl + 小键盘 0。也可直接运行仓库中的 views.py。\n\n"
        + "\n".join(f"{labels[key]}    F{v[0]}    {key}" for key, v in shots.items())
    )
    note.use_fake_user = True
    note.cursor_set(0)


def devices():
    e = bpy.context.preferences.addons["cycles"].preferences
    for tp in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
        try:
            e.compute_device_type = tp
            e.get_devices()
            if any(d.type == tp for d in e.devices):
                for x in e.devices:
                    x.use = x.type == tp
                S.cycles.device = "GPU"
                print("CYCLES", [(x.name, x.type) for x in e.devices if x.use], flush=True)
                return
        except (TypeError, ValueError):
            continue
    S.cycles.device = "CPU"
    print("CYCLES CPU")


def run(args):
    tgt = Path(args.target).resolve() if args.target else Path(D.filepath).parent / "stills"
    tgt.mkdir(exist_ok=True, parents=True)
    orig = S.camera
    data = D.cameras.new("建筑摄影")
    camera = D.objects.new(data.name, data)
    S.collection.objects.link(camera)
    data.sensor_width = 36
    data.clip_start = 0.075
    data.clip_end = 12000
    data.dof.use_dof = False
    S.render.engine = "CYCLES"
    devices()
    w = args.width
    h = round(w * 9 / 16)
    r = S.render
    r.resolution_x = w
    r.resolution_y = h
    r.resolution_percentage = 100
    r.pixel_aspect_x = r.pixel_aspect_y = 1
    r.use_border = False
    r.film_transparent = False
    r.use_motion_blur = False
    r.use_sequencer = False
    r.use_persistent_data = True
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.color_depth = "8"
    r.image_settings.compression = 19
    cy = S.cycles
    cy.samples = args.samples
    cy.use_denoising = True
    cy.use_adaptive_sampling = args.final
    cy.adaptive_threshold = 0.009
    cy.adaptive_min_samples = min(15, args.samples)
    cy.use_preview_denoising = True
    cy.max_bounces = 6 if args.final else 3
    cy.diffuse_bounces = 3 if args.final else 2
    cy.glossy_bounces = 3 if args.final else 2
    cy.transmission_bounces = 5
    cy.transparent_max_bounces = 10
    cy.sample_clamp_indirect = 5.0
    cy.use_light_tree = True
    if args.final:
        cy.denoiser = "OPENIMAGEDENOISE"
        cy.denoising_prefilter = "ACCURATE"
    print(
        "CAMPAIGN",
        S.view_settings.view_transform,
        S.view_settings.look,
        S.view_settings.exposure,
        cy.denoiser,
        cy.samples,
        r.use_compositing,
        flush=True,
    )
    names = list(shots) if args.preview == "all" else args.preview.split(",")
    for name in names:
        if not name or (name not in shots and not (name.startswith("frame") and name[5:].isdigit())):
            raise ValueError("Unknown still: " + name)
        if (tgt / (name + ".png")).exists():
            raise FileExistsError("Use an empty output directory or another still name")
        start = time.time()
        if name.startswith("frame"):
            S.camera = orig
            S.frame_set(int(name[5:]))
        else:
            fr, eye, aim, lens, shift = shots[name]
            S.frame_set(fr)
            S.camera = camera
            camera.location = eye
            camera.rotation_euler = (Vector(aim) - Vector(eye)).to_track_quat("-Z", "Y").to_euler()
            data.lens = lens
            data.shift_y = shift
        bpy.context.view_layer.update()
        print("SHOT", name, S.frame_current, cy.samples, S.camera.name, S.view_settings.exposure, flush=True)
        r.filepath = str(tgt / (name + ".png"))
        bpy.ops.render.render(write_still=True)
        print("OUTPUT", name, "%.3f" % (time.time() - start), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--preview", default="stands", help="Comma-separated camera IDs, frame1237 or all for the gallery"
    )
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--target", default="")
    p.add_argument("--final", action="store_true")
    run(p.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []))
