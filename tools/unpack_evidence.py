#!/usr/bin/env python3
"""Verify and safely unpack the immutable fourth-extension evidence archive.

Python >= 3.9, standard library. Existing destinations are refused. This operation
checks the archive SHA-256 and extracts evidence; it does not rerun computations.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import stat
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "A11_extension4_bundle_v2.zip"
EXPECTED = "bc4afcf7d4bdb35ac6db8f57f421c149b963c529526b5c4a178169283ddec8ec"
SIZE = 72476451
MEMBERS = 16057
PREFIX = "a11-cycle-study-20261205"


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def unpack(archive, destination):
    if archive.stat().st_size != SIZE or sha256(archive) != EXPECTED:
        raise ValueError("The frozen archive does not match its pinned SHA-256/size.")
    if destination.exists():
        raise FileExistsError("Choose a fresh extraction destination: " + str(destination))
    with zipfile.ZipFile(archive) as z:
        infos = z.infolist()
        if len(infos) != MEMBERS or len({x.filename for x in infos}) != MEMBERS:
            raise ValueError("Unexpected or duplicate archive members.")
        total = 0
        for info in infos:
            path = PurePosixPath(info.filename)
            mode = (info.external_attr >> 16) & 0xFFFF
            if (path.is_absolute() or ".." in path.parts or "\\" in info.filename
                    or not path.parts or path.parts[0] != PREFIX
                    or stat.S_ISLNK(mode) or info.is_dir()):
                raise ValueError("Unsafe or unsupported member: " + info.filename)
            total += info.file_size
        if total != 509570300:
            raise ValueError("Unexpected extracted size.")
        destination.mkdir(parents=True)
        for info in infos:
            target = destination.joinpath(*PurePosixPath(info.filename).parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(info) as source, target.open("xb") as output:
                shutil.copyfileobj(source, output, length=1024 * 1024)
    return {"status": "PASS", "archive_sha256": EXPECTED, "files": MEMBERS,
            "uncompressed_bytes": total, "research_root": str(destination / PREFIX),
            "computations_reexecuted": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=ROOT / "artifacts" / NAME)
    parser.add_argument("--destination", type=Path, default=ROOT / ".work" / "evidence")
    args = parser.parse_args()
    print(json.dumps(unpack(args.archive, args.destination), indent=2))


if __name__ == "__main__":
    main()
