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

BASE = "https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/download/v1.0.0/"
OUTPUT = "ZSTU-Xiasha.blend"
SIZE = 474580433
DIGEST = "97857f71225eda8e2e0b62bac603f5dc41f895b6bc35507eefdf8471193e34ea"
# Each tuple is a byte-exact, consecutive slice of the .blend, in file order.
PARTS = (
    ("ZSTU.blend.001", 25165824, "e66e0c058af6a0952a225d9b766bb07602d3e8e7b549a9d5b3d6367044ae85c7"),
    ("ZSTU.blend.002", 25165824, "4476e7e0ece70a48a9caa7095c21e2f94e9464338a7216e0d43ee76ddeaf5141"),
    ("ZSTU.blend.003", 25165824, "57b06a401a04c0680c468b4bd93349e5bef88af83dd96a3c83c68d78376e60f1"),
    ("ZSTU.blend.004", 25165824, "0cbee52b33fee1ab2074e80b8299386149bc1f6662f07b3cc0cdb1f5de949192"),
    ("ZSTU.blend.005", 25165824, "bd6e60b5bf56b53fb87b6724561473ecc4ccbc860f0cb1c2f91e668bf68b84a5"),
    ("ZSTU.blend.006", 25165824, "91b8f5087385517b0f954714f102646ce476c7ede9f19a4883c64a9f686972ad"),
    ("ZSTU.blend.007", 25165824, "318aafdc45088efa6a74717566e810f2983cf6a02e85469608fc17bf373d12ea"),
    ("ZSTU.blend.008", 25165824, "6bc27131ba0eb9f9cdf3a5c3f26fc60ca71911a47311473592120cc95cbf5a51"),
    ("ZSTU.blend.009", 25165824, "1aaa6ebba402da40c56b465d324ae5b55f9bc439bed7b84ed4e0f22daa0cb698"),
    ("ZSTU.blend.010", 25165824, "7a32187f93828905d9416fa7e021e45e8b348907c9a9d39d2345415a01b678d0"),
    ("ZSTU.blend.011", 25165824, "5ca881a6f0c228e1c70b6929dea0c7d24f022eace803dbe6c8203b4b20b635c5"),
    ("ZSTU.blend.012", 25165824, "33a5e22b0c771d46796dcaa1d3d7267921fc3264c941dc4a746f965732d280d9"),
    ("ZSTU.blend.013", 25165824, "9e2d708a8845cdc0210cf9448c05139d640ce34fa274b5db84f0ab22aa754b61"),
    ("ZSTU.blend.014", 25165824, "ee43a385e683401453a35cf0440d5f32ffc517bf4ca3222cf929edd9c3fea2f0"),
    ("ZSTU.blend.015", 25165824, "f4396d6d60aa3e211bee6bb28f046db05f62985c11141cf6c5faad9cadc3031a"),
    ("ZSTU.blend.016", 25165824, "da8e824897efb74108e005d53ec1e2ae9a6aff4d4eb9c13021f5aae25d2c35b7"),
    ("ZSTU.blend.017", 25165824, "43b2ca5a0296a2541878fec83ed9f1d31dc1e8c0923bcb37d1e2fb308c551c73"),
    ("ZSTU.blend.018", 25165824, "3f7a5a462c817604fda556de6e923a580f07eb06d1074c9ed34be9b46d0a916a"),
    ("ZSTU.blend.019", 21595601, "330fe1fbf3a3d6df8e6ba4ed7306c0e13955c42366b89a1f27e9997e248b74f9"),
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
    request = Request(BASE + name, headers={"User-Agent": "ZSTU-Xiasha-Campus/1.0.0"})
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
    parser = argparse.ArgumentParser(description="Get the ZSTU Xiasha Blender scene (453 MiB).")
    parser.add_argument("--output", type=Path, default=Path.cwd(), metavar="DIR",
                        help="output directory (default: current directory)")
    parser.add_argument("--offline", action="store_true",
                        help="use local parts only, without network access")
    parser.add_argument("--parts", type=Path, metavar="DIR",
                        help="read .001 to .019 here, implies --offline")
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
