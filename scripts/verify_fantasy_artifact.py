"""Verify the exact static release inventory and print its reproducible identity."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import stat
from zipfile import ZipFile

from build_fantasy import ASSET_FILES, BROWSER_NOTICES, ENGINE_FILES, NOTICES, ROOT, TEMPLATES


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def verify(site):
    lock = json.loads((ROOT / "licenses/pyodide-runtime.json").read_bytes())
    expected = set(TEMPLATES) | {".nojekyll"}
    expected.update(Path(name).relative_to("app").as_posix() for name in ASSET_FILES)

    notices = {f"notices/{name}.txt": ROOT / source for name, source in NOTICES.items()}
    notices.update({f"notices/browser/{name}": ROOT / "licenses/browser" / name for name in BROWSER_NOTICES})
    expected.update(notices)

    runtime_dirs = list((site / "runtime").iterdir())
    check(len(runtime_dirs) == 1 and runtime_dirs[0].is_dir(), "Expected one release runtime directory")
    runtime = runtime_dirs[0]
    expected.update((runtime / name).relative_to(site).as_posix() for name in [*lock["files"], "engine.zip"])
    actual = {}
    for path in site.rglob("*"):
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            continue
        name = path.relative_to(site).as_posix()
        check(stat.S_ISREG(mode) and name in expected, f"Unexpected artifact entry: {name}")
        actual[name] = digest(path)
    check(actual.keys() == expected, f"Missing files: {sorted(expected - actual.keys())}")

    for name, source in notices.items():
        check(actual[name] == digest(source), f"Notice does not match source: {name}")
    for name, metadata in lock["files"].items():
        file = runtime / name
        check(file.stat().st_size == metadata["bytes"] and
              actual[file.relative_to(site).as_posix()] == metadata["sha256"],
              f"Runtime integrity check failed: {name}")
    with ZipFile(runtime / "engine.zip") as archive:
        check(sorted(archive.namelist()) == sorted(ENGINE_FILES), "Unexpected Python archive inventory")
        for name in ENGINE_FILES:
            check(archive.read(name) == (ROOT / name).read_bytes(), f"Engine source mismatch: {name}")

    manifest = "".join(f"{checksum}  {name}\n" for name, checksum in sorted(actual.items()))
    return {"files": len(actual), "bytes": sum((site / name).stat().st_size for name in actual),
            "sha256_manifest": sha256(manifest.encode()).hexdigest()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    print(json.dumps(verify(parser.parse_args().site), sort_keys=True))
