#!/usr/bin/env python3
"""Compile the five published Lean modules against their pinned dependencies."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request


ROOT = Path(__file__).resolve().parents[1]
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def file_matches(path, expected):
    return path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == expected


def verify_inputs(root, records):
    for record in records:
        source = root / record["path"]
        if not file_matches(source, record["sha256"]):
            raise ValueError(f"Missing file or SHA-256 mismatch: {source}")


def fetch_inputs(lock, snapshot):
    repository = urllib.parse.urlparse(lock["upstream"]).path.strip("/")
    base = f"https://raw.githubusercontent.com/{repository}/{lock['published_sha']}/"
    for record in lock["configuration"] + lock["community"]:
        source = snapshot / record["path"]
        if file_matches(source, record["sha256"]):
            continue
        url = base + urllib.parse.quote(record["path"], safe="/")
        request = urllib.request.Request(url, headers={"User-Agent": "LPF-Lean-artifact/1"})
        with urllib.request.urlopen(request, timeout=60) as response:
            payload = response.read()
        if hashlib.sha256(payload).hexdigest() != record["sha256"]:
            raise ValueError(f"Upstream SHA-256 mismatch: {record['path']}")
        source.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=source.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(payload)
        temporary.replace(source)


def run(arguments, cwd, env=None, capture=False):
    return subprocess.run(
        arguments, cwd=cwd, env=env, check=True, text=True, capture_output=capture
    ).stdout


def replay(lock, project, work, skip_cache):
    version = run(["lean", "--version"], project, capture=True).strip()
    if f"version {lock['lean_version']}" not in version or lock["lean_commit"][:12] not in version:
        raise ValueError(f"Lean does not match the release lock: {version}")
    print(version, flush=True)
    if not skip_cache:
        run(["lake", "exe", "cache", "get"], project)

    library = run(["lake", "env", "printenv", "LEAN_PATH"], project, capture=True).strip()
    artifacts = Path(tempfile.mkdtemp(prefix="olean-", dir=work))
    environment = os.environ.copy()
    environment["LEAN_PATH"] = os.pathsep.join([str(artifacts), library])
    lean = ["lean", "--threads=2", "--tstack=65536"]

    for source_root, records in ((project, lock["community"]), (ROOT / "lean", lock["proof"])):
        for record in records:
            relative = Path(record["path"]).relative_to("lean")
            output = (artifacts / relative).with_suffix(".olean")
            output.parent.mkdir(parents=True, exist_ok=True)
            print(f"Compiling {relative.as_posix()}", flush=True)
            run(lean + [f"--root={source_root}", "-o", str(output), str(source_root / relative)],
                project, environment)

    theorem = lock["theorem"]
    audit = artifacts / "Audit.lean"
    audit.write_text(f"import {theorem}\n\n#print axioms {theorem}\n", encoding="utf-8")
    report = run(lean + [f"--root={artifacts}", str(audit)], project, environment, capture=True)
    result = re.search(r"depends on axioms: \[([^\]]*)\]", report)
    if result is None or {entry.strip() for entry in result[1].split(",")} != AXIOMS:
        raise ValueError(f"Unexpected axiom report:\n{report}")
    print(report.strip())
    print(f"Replay complete. Compiled artifacts are in {artifacts}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path, help="existing Goldbach checkout to verify and reuse")
    parser.add_argument("--work-dir", type=Path, default=ROOT / ".replay",
                        help="directory for fetched inputs and compiled artifacts")
    parser.add_argument("--sources-only", action="store_true", help="verify source hashes without running Lean")
    parser.add_argument("--skip-cache", action="store_true", help="reuse locally available Mathlib artifacts")
    args = parser.parse_args()
    lock = json.loads((ROOT / "replay-lock.json").read_text(encoding="utf-8"))
    verify_inputs(ROOT, lock["proof"])
    work = args.work_dir.resolve()
    if args.upstream is not None:
        snapshot = args.upstream.resolve()
        verify_inputs(snapshot, lock["configuration"] + lock["community"])
    else:
        snapshot = work / "snapshot"
        fetch_inputs(lock, snapshot)
    print(f"Verified five proof sources and eleven community sources against {lock['published_sha']}.",
          flush=True)
    if not args.sources_only:
        work.mkdir(parents=True, exist_ok=True)
        replay(lock, snapshot / "lean", work, args.skip_cache)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
