"""Apply the new components to an unmodified source. Use a new output filename."""

import argparse
import importlib
import sys
import time
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baseline
import checks
from campus_core import D, S, new, rng, scatter_all, setup

ap = argparse.ArgumentParser()
ap.add_argument("--parts", default="sports,shang,east,plaza,details,sites")
ap.add_argument("--out", default="")
ap.add_argument("--preview", default="")
ap.add_argument("--width", type=int, default=860)
ap.add_argument("--samples", type=int, default=5)
ap.add_argument("--target", default="")
ap.add_argument("--final", action="store_true")
ap.add_argument("--public", default="")
ap.add_argument("--snapshot", default="")
ap.add_argument("--audit", action="store_true")
args = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
start = time.time()
if not D.filepath:
    raise RuntimeError("Open ZSTU-Xiasha.blend first")
targets = [Path(x).resolve() for x in [args.out, args.public, args.snapshot] if x]
if len(set(targets)) != len(targets) or any(p.exists() for p in targets):
    raise FileExistsError("Use new and distinct output filenames")
is_release = any(o.get("版本") == baseline.VERSION for o in S.objects)
if is_release:
    if args.snapshot:
        raise ValueError("Use the supplied baseline with the release")
    if args.parts != ap.get_default("parts"):
        raise ValueError("Rebuild all components together")
    baseline.restore()
rec = baseline.Snapshot() if args.snapshot else None
bpy.context.preferences.filepaths.save_version = 0
setup()
for part in args.parts.split(","):
    current, _, fun = part.partition(".")
    if current not in ap.get_default("parts").split(",") or fun.startswith("_"):
        raise ValueError(current)
    print("BUILD", part, flush=True)
    rng.seed(100 + sum(map(ord, current)))
    getattr(importlib.import_module(current), fun or "build")()
    print("DONE", part, round(time.time() - start, 2), flush=True)
scatter_all()
import views

views.cameras()
bpy.context.view_layer.update()
print("Added", len(new), sum(len(ob.data.vertices) for ob in new), "verts", flush=True)
if rec:
    rec.save(args.snapshot)
if args.out or args.public:
    checks.label()
if args.audit:
    checks.check()


def save(path):
    path = Path(path).resolve()
    if Path(D.filepath).resolve() == path:
        raise ValueError("Use a new path")
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True, relative_remap=False)
    print("SAVED", path.name, path.stat().st_size, flush=True)


if args.out:
    save(args.out)
if args.public:
    checks.sanitize()
    save(args.public)
if args.preview:
    views.run(args)
