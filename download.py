#!/usr/bin/env python3
"""Download or assemble the Xiasha Blender model. Python 3.9+, standard library only.

Run again to resume. A completed .blend is always protected, even if modified.
The adjacent .part file belongs to this version of the downloader.
SPDX-License-Identifier: MIT
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from http.client import HTTPException
import os
from pathlib import Path
import sys
from threading import Lock
import time
from urllib.request import Request, urlopen

BASE = "https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/download/v1.2.0/"
OUTPUT = "ZSTU-Xiasha.blend"
SIZE = 489252535
DIGEST = "70442113b36f277ced6855aacc1ad0712e75caa1f1364d17cedcbdfca2bbb03c"
# Consecutive byte slices in file order.
PARTS = (
    ("ZSTU-Xiasha-v1.2.0.blend.001", 25165824, "1d89e40ccab82eda0b9f2e760b8a8528473c7ae19a49a1e6e4fbc72a5cab402f"),
    ("ZSTU-Xiasha-v1.2.0.blend.002", 25165824, "f9dc0fd29d93f6df0fa2f9bdc8eeb8be336fab5b2102d8511ebcb5de514b0d64"),
    ("ZSTU-Xiasha-v1.2.0.blend.003", 25165824, "1917f408ef5591d33f74a905af9d968b3fece820601574301ba5f74d51103417"),
    ("ZSTU-Xiasha-v1.2.0.blend.004", 25165824, "62a2b734c561f71ae646056efb6bee167275778f8b872e3af529dabc412066d1"),
    ("ZSTU-Xiasha-v1.2.0.blend.005", 25165824, "7bd7e710628a4b0ec825c1b5ee37a6f5ab30f8034c241353bbd8e4bdb212f94f"),
    ("ZSTU-Xiasha-v1.2.0.blend.006", 25165824, "cd71b77ee33e36e9ff1265a79e14e8a5db20c9cde8c45cf3eec5501b1d5a4f47"),
    ("ZSTU-Xiasha-v1.2.0.blend.007", 25165824, "b803f85391097c5c48abe9bf80b5ba774738ae69742fe692635df65803b8662b"),
    ("ZSTU-Xiasha-v1.2.0.blend.008", 25165824, "d5a1363b04e13f8e1991913380c9f22851200f55ed5c5bd2b41fa1d58e9ea35e"),
    ("ZSTU-Xiasha-v1.2.0.blend.009", 25165824, "89dad2c0c0323fbd967c9a9acb04abb960e6fe808582e9f3548334090c81cf39"),
    ("ZSTU-Xiasha-v1.2.0.blend.010", 25165824, "42240023bf3dcea5f4099f7d1a44dac4dbaad2707f275fb8c52183e2c7898060"),
    ("ZSTU-Xiasha-v1.2.0.blend.011", 25165824, "ffcfbfdd563a618c0ccc503e825009b30f3ef80c4b956bd72fd4db77a7e10236"),
    ("ZSTU-Xiasha-v1.2.0.blend.012", 25165824, "d9efbd8f76a801d62613c9324296451cea74f3d0c0809c351acbb4df3c372015"),
    ("ZSTU-Xiasha-v1.2.0.blend.013", 25165824, "784c169718b0f31548260d75015dfbb7102fde8b6af92b369e62120e3e6a703a"),
    ("ZSTU-Xiasha-v1.2.0.blend.014", 25165824, "2704775a88ef90a7cf5cacbb87eef23d6ec5b86c26289fd8b5c0449e68f21343"),
    ("ZSTU-Xiasha-v1.2.0.blend.015", 25165824, "392fb6b93590bbd2c30050230b38a505b39a945e1425cbe1a4c62af67f3e2cac"),
    ("ZSTU-Xiasha-v1.2.0.blend.016", 25165824, "abee934a442b8a9133b86211d1f537e1a2bfc97cc6d679c03f890e5e9ff72f64"),
    ("ZSTU-Xiasha-v1.2.0.blend.017", 25165824, "74f0843190989c5789810ff3ba8e38cae7c7e577660f87afca527acc381bf1c5"),
    ("ZSTU-Xiasha-v1.2.0.blend.018", 25165824, "6a375f23364d952c81159bd4197cfd6443dc256e52a286159c3fb0144bf59f5b"),
    ("ZSTU-Xiasha-v1.2.0.blend.019", 25165824, "5ba68bd1a895c6385df41a3cf7d39e2436a7e883dbe54c658f2a99bee3f3edd9"),
    ("ZSTU-Xiasha-v1.2.0.blend.020", 11101879, "e3209f8c896dddc0f181435d0b296907f2a36f1ebb2d4dea92baf370cfe8d528"),
)


def file_hash(path):
    value = sha256()
    with path.open("rb") as src:
        for chunk in iter(lambda: src.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def read_part(source, size, digest):
    data = source.read(size + 1)
    if len(data) != size or sha256(data).hexdigest() != digest:
        raise ValueError("incomplete data or SHA-256 mismatch")
    return data


def get_part(name, size, digest, folder):
    if folder is not None:
        path = folder / name
        try:
            with path.open("rb") as src:
                return read_part(src, size, digest)
        except (OSError, ValueError) as exc:
            raise RuntimeError(f"Check {path}: {exc}") from exc
    request = Request(BASE + name, headers={"User-Agent": "ZSTU-Xiasha-Campus/1.2.0"})
    for attempt in range(4):
        try:
            with urlopen(request, timeout=90) as response:
                if response.status != 200 or not response.geturl().startswith("https://"):
                    raise ValueError("unexpected download response")
                return read_part(response, size, digest)
        except (HTTPException, OSError, ValueError) as exc:
            if attempt == 3:
                raise RuntimeError(f"{name}: {exc}. Re-run to resume.") from exc
            print(f"{name}: {exc}. Retrying...", flush=True)
            time.sleep(2 ** attempt)


def assemble(directory, folder=None, jobs=3):
    directory.mkdir(parents=True, exist_ok=True)
    final = directory / OUTPUT
    if final.exists() or final.is_symlink():
        if final.is_file() and final.stat().st_size == SIZE and file_hash(final) == DIGEST:
            print(f"Already verified: {final}")
            return final
        raise FileExistsError(f"Will not overwrite {final}. Select another --output directory.")

    partial = final.with_name(OUTPUT + "." + DIGEST[:12] + ".part")
    if partial.is_symlink() or (partial.exists() and
                               (not partial.is_file() or partial.stat().st_nlink != 1 or
                                partial.stat().st_size > SIZE)):
        raise FileExistsError(f"Unexpected temporary path: {partial}")
    write_lock = Lock()
    pending = []
    count = 0
    with partial.open("r+b" if partial.exists() else "x+b") as dest:
        # Validate existing ranges before resuming. Never trust a size alone.
        offset = 0
        for name, size, digest in PARTS:
            dest.seek(offset)
            if sha256(dest.read(size)).hexdigest() == digest:
                count += 1
            else:
                pending.append((offset, name, size, digest))
            offset += size
        if offset != SIZE:
            raise ValueError("inconsistent part list")
        if count:
            print(f"Reusing {count} verified parts.", flush=True)

        def fetch(start, name, size, digest):
            data = get_part(name, size, digest, folder)
            with write_lock:
                dest.seek(start)
                dest.write(data)
                dest.flush()
            return name

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            futures = [pool.submit(fetch, *item) for item in pending]
            try:
                for task in as_completed(futures):
                    name = task.result()
                    count += 1
                    print(f"[{count:2d}/{len(PARTS)}] Verified {name}", flush=True)
            finally:
                for task in futures:
                    task.cancel()
        os.fsync(dest.fileno())

    if partial.stat().st_size != SIZE or file_hash(partial) != DIGEST:
        raise ValueError("Final SHA-256 mismatch. Re-run to check all parts.")
    # Publish the verified file without replacing any existing work.
    if os.name == "nt":
        partial.rename(final)  # Fails on Windows if the destination exists.
    else:
        os.link(partial, final)
        partial.unlink()
    print(f"SHA-256 {DIGEST}\nReady: {final}")
    return final


def main():
    parser = argparse.ArgumentParser(description="Get the ZSTU Xiasha Blender scene (467 MiB).")
    parser.add_argument("--output", type=Path, default=Path.cwd(), metavar="DIR",
                        help="output directory (default: current directory)")
    parser.add_argument("--offline", action="store_true",
                        help="use local parts only, without network access")
    parser.add_argument("--parts", type=Path, metavar="DIR",
                        help="read .001 to .020 here, implies --offline")
    parser.add_argument("--jobs", type=int, default=3, choices=range(1, 5),
                        help="parallel requests (default: 3)")
    args = parser.parse_args()
    folder = args.parts or (Path.cwd() if args.offline else None)
    try:
        assemble(args.output.absolute(), folder, args.jobs)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nInterrupted. Re-run to resume.", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
