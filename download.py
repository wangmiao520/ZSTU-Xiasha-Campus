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

BASE = "https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/download/v1.1.0/"
OUTPUT = "ZSTU-Xiasha.blend"
SIZE = 480536378
DIGEST = "0eb9c5b32ecc1be1874ef31dc2d103ba2fdf43ee12a4d890945433ef8f797aa6"
# Consecutive byte slices in file order.
PARTS = (
    ("ZSTU-Xiasha-v1.1.0.blend.001", 25165824, "aecee58c6dff6498b2a0081fe3343dd13ca8a93407cb9636b5a930c57bf7e678"),
    ("ZSTU-Xiasha-v1.1.0.blend.002", 25165824, "d9db8cbb638c70a0086a3577cee966833dd9c1456e6a53f3f01c3925b94d0aa6"),
    ("ZSTU-Xiasha-v1.1.0.blend.003", 25165824, "0de467b583fae4fcb13088cb9a7aab945edf6540eec2e9c0fc7b372c34490cb1"),
    ("ZSTU-Xiasha-v1.1.0.blend.004", 25165824, "425d359d20ba313f7cc5097b03be4e47c6b19f8d339d8bd6d3839377db77d272"),
    ("ZSTU-Xiasha-v1.1.0.blend.005", 25165824, "c080aaa2f3fa28f492dd5465525fddd52922cf07c53c802d7493566fb8b432c1"),
    ("ZSTU-Xiasha-v1.1.0.blend.006", 25165824, "7b7dc3b47f557272348d1626ca39d4c6c549430a997662a6b8ebfb934cc203a6"),
    ("ZSTU-Xiasha-v1.1.0.blend.007", 25165824, "d83cbe97f34c2e1598868e6b34820561cfb8c76ed545fe94b2257c22b02be49c"),
    ("ZSTU-Xiasha-v1.1.0.blend.008", 25165824, "86d5ba823fdb6fb748c2354a169ab4e3ffe15b8fa1501f3ebe2b77e50c30d355"),
    ("ZSTU-Xiasha-v1.1.0.blend.009", 25165824, "03791190e2fd6580dce2f3a7a8f6fcac37e4288a9dd820ed99cc0c35933a51be"),
    ("ZSTU-Xiasha-v1.1.0.blend.010", 25165824, "bbfa45b2452c710d73dc7db23b32d4d7af4648f630d91f7cbcfcc0be3930d3f0"),
    ("ZSTU-Xiasha-v1.1.0.blend.011", 25165824, "3dd408dfde7b9a5d644bc3eff80a80d39e5c8aa2e5135c63f278e12aa7142be0"),
    ("ZSTU-Xiasha-v1.1.0.blend.012", 25165824, "51e26dd9653f0ff8cfe87fe5f54e2b07a0786c65bf5343ee411467beb6a10892"),
    ("ZSTU-Xiasha-v1.1.0.blend.013", 25165824, "0776370893906da4b9d11a47d6cc4ab6fd9776c570742261d086a822501ce42c"),
    ("ZSTU-Xiasha-v1.1.0.blend.014", 25165824, "0b3cb0c94d6745cd8c7a91299b624da4a8e7045550894ae475d2e104155da8b2"),
    ("ZSTU-Xiasha-v1.1.0.blend.015", 25165824, "5cfe6af40244793106b3ea00737dcf1c01cf86d89b9762549bd721507d0e317d"),
    ("ZSTU-Xiasha-v1.1.0.blend.016", 25165824, "d27f8a92d87a38ec8d33f3e0da7db11ea2222764731be801b3b3b555dd2488ad"),
    ("ZSTU-Xiasha-v1.1.0.blend.017", 25165824, "d092c12d1326db52706631fd500d2ce4eae11d8672c2f419e0f7369920ab2cd3"),
    ("ZSTU-Xiasha-v1.1.0.blend.018", 25165824, "c95b1b2268aedf7c063b0e3675038e5041788065f5b32890290f638841b63e8d"),
    ("ZSTU-Xiasha-v1.1.0.blend.019", 25165824, "3d42525ac7084fb4950ae08792d6e91229094fc28f0919f0877a267f82fca5c0"),
    ("ZSTU-Xiasha-v1.1.0.blend.020", 2385722, "063c8eb256990841353c298b077237cf6cdedbb9315739b5384313ad4e86b251"),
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
    request = Request(BASE + name, headers={"User-Agent": "ZSTU-Xiasha-Campus/1.1.0"})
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
    parser = argparse.ArgumentParser(description="Get the ZSTU Xiasha Blender scene (458 MiB).")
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
