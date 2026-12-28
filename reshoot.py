"""Additional architectural camera positions for Xiasha v1.2.0. Blender 4.4."""

import sys, argparse, bpy
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import views

S = bpy.context.scene
D = bpy.data
shots = {
    "causeway": (1106, (-102, 134, 37), (-55.2, 170, 0.15), 33, 0),
    "lilies": (1790, (-72.8, 170.2, 3.2), (-60.1, 189.25, 2.64), 29, 0.012),
    "courtside": (1763, (282.6, 396.1, 18.62), (329.7, 452.1, 12.91), 28, 0),
    "colonnade": (1788, (326.37, 421.32, 1.92), (326.3, 437, 7.24), 22, 0.01),
    "rill": (1072, (4.6, 95.1, 24.34), (0, 181, 13.66), 30, 0),
    "jade": (1201, (-50, 213.1, 22.5), (-38.4, 229.82, 1.01), 27, 0.01),
    "study": (1746, (5.1, 329.67, 27.03), (0.2, 341.1, 27.24), 34, 0),
    "terraces": (1132, (-66, 128, 107), (0, 244, 0), 31, 0),
    "portico": (1765, (328.2, 472.71, 9.006), (324.85, 450.17, 11.1), 22, 0.016),
    "northcourt": (1170, (-44.11, 387.22, 19.51), (-34.12, 408.24, 1.67), 36, 0),
    "pines": (1656, (321.5, 394.52, 18.33), (373.5, 412.44, 3.7), 32, 0),
    "bridge": (1086, (-51, 150, 3.68), (-59.3, 178.71, 1.891), 27, 0.015),
    "ferns": (1050, (1.36, 114.22, 3.82), (0.6, 143.6, 3.17), 31, 0),
    "path": (1122, (53.2, 151.04, 1.92), (67.01, 168.08, 1.18), 29, 0),
    "winterpond": (2498, (-102, 134, 37), (-55.2, 170, 0.15), 33, 0),
    "wing": (1777, (259.3, 413.25, 29.45), (334.3, 453.9, 12.8), 29, 0.005),
}
labels = dict(
    zip(
        shots,
        (
            "40 · 睡莲池与折桥",
            "41 · 莲叶间的喷泉",
            "42 · 健盛体育馆西立面",
            "43 · 入口台阶",
            "44 · 中轴水渠",
            "45 · 世纪广场西池",
            "46 · 阅览室",
            "47 · 中轴全景",
            "48 · 西侧柱廊",
            "49 · 北庭临水石台",
            "50 · 体育馆南侧",
            "51 · 折桥近景",
            "52 · 中轴池畔",
            "53 · 林间石径",
            "54 · 雪后曲桥",
            "55 · 健盛体育馆全景",
        ),
    )
)


def render(args):
    # New positions are also usable on 1.1 for like-for-like comparison.
    for camera in S.objects:
        key = camera.get("view_id")
        if camera.type == "CAMERA" and key and key not in views.shots and "摄影目标" in camera:
            views.shots[key] = (
                int(camera["推荐帧"]),
                tuple(camera.location),
                tuple(camera["摄影目标"]),
                camera.data.lens,
                camera.data.shift_y,
            )
    views.shots.update(shots)
    if args.preview == "all":
        args.preview = ",".join(shots)
    S.cycles.denoising_use_gpu = False
    views.run(args)


def shoot():
    p = argparse.ArgumentParser()
    p.add_argument("--preview", default=",".join(shots))
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--samples", type=int, default=24)
    p.add_argument("--target", required=True)
    p.add_argument("--final", action="store_true")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    render(args)


if __name__ == "__main__":
    shoot()
