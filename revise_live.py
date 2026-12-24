"""Upgrade the public v1.0 packed model locally or render the field-study views. MIT."""

import argparse, sys, hashlib
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from xs_detail import *
import views

BASE = "97857f71225eda8e2e0b62bac603f5dc41f895b6bc35507eefdf8471193e34ea"

shots = {
    "terrace": (1039, (-34, 236.7, 43.3), (-0.2, 333.4, 27.2), 31, 0.011),
    "shelves": (991, (21.3, 272, 30.4), (-3.11, 333.66, 25.84), 46, 0.01),
    "avenue": (1044, (16.9, 137.7, 69.4), (0, 284.9, 21.3), 32, 0.013),
    "golden": (1754, (67.8, 188.3, 49.8), (-1.3, 312.7, 23.81), 33, 0.022),
    "math": (1192, (-8.12, 254.8, 37.1), (-105, 265, 13.1), 29, 0.024),
    "twin": (1771, (15.8, 254.6, 24.9), (105, 271.24, 11.9), 27.83, 0.012),
    "lawn": (1064, (1.1, 15.7, 9.37), (-0.3, 223.3, 4.77), 30, 0.011),
    "ground": (505, (-5.61, 43.763, 1.28), (-1.212, 55.98, 1.233), 25, 0.009),
    "maker": (1265, (-23.21, 468.9, 53.81), (-2.789, 384.481, 13.4), 30, 0.011),
    "lab": (1129, (62.1, 383.7, 61.43), (122, 482, 40.1), 32, 0.017),
}
labels = {
    "terrace": "30 · 图书馆南立面与弧形挑檐",
    "shelves": "31 · 馆名与阅览室外窗",
    "avenue": "32 · 中轴与馆前园景",
    "golden": "33 · 图书馆斜照",
    "math": "34 · 三号楼与理学院东门",
    "twin": "35 · 二号楼与玻璃梯间",
    "lawn": "38 · 南门草坪与图书馆中轴",
    "ground": "39 · 主景石与草茎",
    "maker": "37 · 浙理众创空间与图书馆北庭",
    "lab": "36 · 实验塔楼西南立面",
}


def check():
    files = list(D.images)
    images = [i for i in files if i.source == "FILE"]
    missing = [i.name for i in images if not i.packed_file]
    assert len(images) == 113 and not missing, (len(images), missing)
    assert not any((D.sounds, D.movieclips, D.libraries))
    paths = list(bpy.utils.blend_paths(absolute=False, packed=True, local=False))
    unsafe = [p for p in paths if p and not p.startswith("//")]
    assert not unsafe, unsafe
    assert S.frame_end == 5280
    assert all(
        i.packed_files[0].filepath.replace(chr(92), "/") == i.filepath.replace(chr(92), "/")
        for i in images
    )
    assert all(not t.use_module for t in D.texts)
    assert set(shots) <= set(o.get("view_id") for o in D.objects if o.type == "CAMERA")
    print(
        "PASS",
        len(images),
        "packed images",
        len(D.objects),
        "objects",
        len(D.materials),
        "materials",
        S.frame_end,
        "frames",
        len(paths),
        "paths",
        S.render.filepath,
        flush=True,
    )


def update(args):
    path = Path(D.filepath)
    if "field_revision" in S:
        raise ValueError("Open the original v1.0 file for this one-time upgrade")
    if args.out and Path(args.out).exists():
        raise FileExistsError(args.out)
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != BASE:
            raise ValueError("Input must match ZSTU-Xiasha v1.0 from Releases")
    rng.seed(20261224)
    S.render.filepath = "//renders/campus_"
    for im in D.images:
        if im.source == "FILE":
            f = im.packed_files[0]
            name = im.filepath.replace(chr(92), "/").rsplit("/", 1)[-1]
            im.filepath_raw = "//textures/" + name
            if f.filepath != im.filepath:
                f.filepath = im.filepath
    materials()
    import xs_library

    xs_library.frontage()
    import xs_faculty

    xs_faculty.build()
    import xs_tower

    xs_tower.build()
    import xs_north

    xs_north.build()
    import xs_garden

    xs_garden.build()
    import xs_finish

    xs_finish.build()
    scatter_all()
    views.cameras()
    for ob in new:
        ob["版本"] = "校园建筑 1.1"
    S["field_revision"] = "1.1"
    S["草坪"] = "中轴短草与三号楼庭院按独立草簇排布。近景节点包含原有两份草地纹理，白模与积雪遮罩保留。"
    S.frame_set(S.frame_current)
    doc = D.texts["使用说明"]
    doc.from_string(
        doc.as_string().replace("校园建筑 1.0", "校园建筑 1.1")
        + "\n本次校订根据下沙校区实拍重建局部，航拍时点为 2024 年 10 月。\n"
        "58 图书馆正立面与金属馆名，59 二、三、二十五号楼，60 南门中轴草坪和街景，61 浙理众创空间与北庭。\n"
        "第 30 至 39 处定帧可按单帧机位索引查看，原四季主相机、镜头曲线与帧长保留。\n"
        "建筑标牌、题字和校标仅用于表现原貌，相关权利归原权利人。实景影像未打包。\n"
    )
    doc.cursor_set(0)
    idx = D.texts["01_单帧机位索引"]
    idx.from_string(idx.as_string().replace("仓库中的 views.py", "仓库中的 revise_live.py"))
    idx.cursor_set(0)
    S["设定"] = "建筑实景校订 · 立面与园景"
    bpy.context.view_layer.update()
    print("ADDED", len(new), "objects", sum(len(o.data.polygons) for o in new), "polygons", flush=True)
    check()
    if args.out:
        path = Path(args.out).resolve()
        if path.suffix.lower() != ".blend":
            raise ValueError("Use a new .blend file")
        path.parent.mkdir(parents=True, exist_ok=True)
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True, relative_remap=False)
        print("WRITTEN", path, path.stat().st_size, flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", help="Create a new v1.1 .blend file from v1.0")
    p.add_argument(
        "--preview", default="", help="Comma separated view identifiers or all for the field views"
    )
    p.add_argument("--target", default="", help="New folder for PNGs")
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--final", action="store_true")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
    views.shots.update(shots)
    views.labels.update(labels)
    if "field_revision" not in S or args.out:
        update(args)
    else:
        check()
    if args.preview:
        if args.preview == "all":
            args.preview = ",".join(shots)
        S.cycles.denoising_use_gpu = False
        S.render.use_stamp_filename = False
        views.run(args)


if __name__ == "__main__":
    main()
