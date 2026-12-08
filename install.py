#!/usr/bin/env python3
"""Install a verified Aner agent kit in one application project. Python 3.8+."""
import argparse
import hashlib
import json
from pathlib import Path, PureWindowsPath
import re
import shutil
import stat
import subprocess
import sys

KIT = ".aner-adk"
RECEIPT = ".install-receipt.json"
TRANSACTION = ".aner-adk-transaction"
SKILL = "skills/aner-language/SKILL.md"
SHARED = ".agents/" + SKILL
CLAUDE = ".claude/" + SKILL
ADAPTERS = {SHARED, CLAUDE, "AGENTS.md", "CLAUDE.md"}
ADAPTER_DIRS = {p.as_posix() for name in ADAPTERS for p in Path(name).parents if p != Path(".")}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fail(message):
    raise ValueError(message)


def safe_name(name):
    if not isinstance(name, str) or not name:
        fail("Invalid empty path in manifest")
    for component in name.split("/"):
        if (component in ("", ".", "..") or component.endswith((".", " "))
                or re.search(r'[\\:<>"|?*\x00-\x1f]', component)
                or PureWindowsPath(component).is_reserved()):
            fail(f"Invalid kit path: {name}")


def reject_link(path):
    if path.is_symlink() or (path.exists() and getattr(path.lstat(), "st_file_attributes", 0)
                             & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)):
        fail(f"Link in managed path: {path}")


def guarded(root, name):
    path = root
    for part in name.split("/"):
        path = path / part
        reject_link(path)
        if path != root / name and path.exists() and not path.is_dir():
            fail(f"Expected directory: {path}")
    return path


def load_kit(root):
    manifest_path = guarded(root, "manifest.json")
    raw = manifest_path.read_bytes()
    manifest = json.loads(raw)
    if not isinstance(manifest, dict) or type(manifest.get("schemaVersion")) is not int or manifest["schemaVersion"] != 1:
        fail("Unsupported kit manifest schemaVersion; expected 1")
    hashes = manifest.get("files")
    if not isinstance(hashes, dict) or not {SKILL, "AGENTS.md"} <= hashes.keys():
        fail("Kit manifest is missing required application instructions")
    if not all(isinstance(manifest.get(k), str) and manifest[k] for k in ("anerVersion", "kitVersion")):
        fail("Invalid Aner version or kit version in manifest")
    files = {"manifest.json": raw}
    names = {"manifest.json", RECEIPT}
    for name, value in hashes.items():
        safe_name(name)
        if name.casefold() in names or name.split("/")[0].casefold() in {"manifest.json", RECEIPT}:
            fail(f"Reserved or duplicate kit path: {name}")
        names.add(name.casefold())
        path = guarded(root, name)
        if not path.is_file():
            fail(f"Expected a regular file: {name}")
        data = path.read_bytes()
        if digest(data) != value:
            fail(f"Hash mismatch: {name}")
        files[name] = data
    return manifest, files


def verify_runtime(executable, version):
    result = subprocess.run([executable, "--version"], capture_output=True, text=True, timeout=15)
    if result.returncode or result.stdout.strip() != f"Aner {version}":
        observed = result.stdout.strip() or result.stderr.strip() or f"exit {result.returncode}"
        fail(f"Kit requires Aner {version}; {executable} --version reported {observed!r}.")


def installed(project):
    directory = guarded(project, KIT)
    if not directory.exists():
        return {}, set(), {}
    receipt_path = guarded(directory, RECEIPT)
    if not receipt_path.is_file():
        fail(f"Reserved directory already exists without an install receipt: {directory}")
    receipt = json.loads(receipt_path.read_bytes())
    adapters, dirs = receipt["adapters"], receipt["createdDirectories"]
    if (receipt.get("schemaVersion") != 1 or not isinstance(adapters, dict)
            or not adapters.keys() <= ADAPTERS or not isinstance(dirs, list)
            or not set(dirs) <= ADAPTER_DIRS):
        fail("Invalid project install receipt")
    _, files = load_kit(directory)
    if digest(files["manifest.json"]) != receipt["manifestHash"]:
        fail("Installed manifest was edited")
    known_files = set(files) | {RECEIPT}
    known_dirs = {p.as_posix() for name in known_files for p in Path(name).parents}
    for path in directory.rglob("*"):
        reject_link(path)
        relative = path.relative_to(directory).as_posix()
        if relative not in (known_dirs if path.is_dir() else known_files):
            fail(f"Preserve your additional file or directory outside the managed kit: {path}")
    for name, value in adapters.items():
        path = guarded(project, name)
        if not path.is_file() or digest(path.read_bytes()) != value:
            fail(f"Installed adapter was changed. Save your edits and restore the installed file: {name}")
    for name in dirs:
        guarded(project, name)
    return adapters, set(dirs), files


def projections(project, agents, owned, files):
    mappings = set()
    if agents.intersection({"codex", "opencode"}):
        mappings.update((SHARED, "AGENTS.md"))
    if "claude" in agents:
        mappings.update((CLAUDE, "CLAUDE.md"))
    projected = {}
    for name in sorted(mappings):
        path = guarded(project, name)
        if path.exists() and name not in owned:
            if name in ("AGENTS.md", "CLAUDE.md") and path.is_file():
                print(f"Keeping existing {name}; Aner is available through its project skill.")
                continue
            fail(f"Adapter already exists and is outside kit ownership: {name}")
        if name in (SHARED, CLAUDE):
            # Preserve skill discovery metadata. Load the body from its real directory
            # so examples and relative reference links resolve for every client.
            lines = files[SKILL].decode("utf-8").splitlines()
            if not lines or lines[0] != "---" or "---" not in lines[1:]:
                fail("The application skill needs a frontmatter header")
            header = "\n".join(lines[:lines.index("---", 1) + 1])
            target = f"../../../{KIT}/{SKILL}"
            projected[name] = (header + "\n\nRead the "
                               f"[Aner application skill]({target}) in the project. "
                               "Resolve its reference links from that file's directory.\n").encode()
        else:
            projected[name] = (f"# Aner applications\n\nFor native Aner work, read the "
                               f"[project instructions]({KIT}/AGENTS.md).\n").encode()
    return projected


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def apply(project, work, old, previous_dirs, new, files):
    desired_dirs = {p.as_posix() for name in new for p in Path(name).parents if p != Path(".")}
    missing_dirs = {name for name in desired_dirs if not (project / name).exists()}
    keep_dirs = (previous_dirs & desired_dirs) | missing_dirs

    stage = work / "new"
    if files:
        for name, data in files.items():
            put(stage / KIT / name, data)
        receipt = {"schemaVersion": 1, "manifestHash": digest(files["manifest.json"]),
                   "adapters": {name: digest(data) for name, data in new.items()},
                   "createdDirectories": sorted(keep_dirs)}
        put(stage / KIT / RECEIPT, (json.dumps(receipt, sort_keys=True, indent=2) + "\n").encode())
    for name, data in new.items():
        put(stage / name, data)

    # Stage and commit by rename on the project filesystem. Each entry is either
    # a single adapter file or the complete canonical kit directory.
    entries = sorted(old.keys() | new.keys()) + [KIT]
    backups, additions, created = [], [], []
    try:
        for name in sorted(missing_dirs, key=lambda p: p.count("/")):
            (project / name).mkdir()
            created.append(project / name)
        for name in entries:
            target = project / name
            if target.exists():
                backup = work / "old" / name
                backup.parent.mkdir(parents=True, exist_ok=True)
                target.rename(backup)
                backups.append((target, backup))
            if (stage / name).exists():
                (stage / name).rename(target)
                additions.append((target, stage / name))
    except BaseException:
        try:
            for target, staged in reversed(additions):
                target.rename(staged)
            for target, backup in reversed(backups):
                backup.rename(target)
            for path in reversed(created):
                path.rmdir()
        except OSError as error:
            # Retain backups for recovery on storage failure.
            (work / "KEEP").touch()
            raise RuntimeError(f"Rollback interrupted; recover original files from {work}/old") from error
        raise
    for name in sorted(previous_dirs - keep_dirs, key=lambda p: -p.count("/")):
        path = project / name
        if path.is_dir() and not any(path.iterdir()):
            path.rmdir()


def run(args, source):
    project = Path(args.project).expanduser().resolve(strict=True)
    if not project.is_dir():
        fail(f"Project must be an existing directory: {project}")
    files, agents = {}, set()
    if args.command == "install":
        if project == source or source in project.parents or project / KIT in source.parents:
            fail("Choose an application project separate from the unpacked kit")
        manifest, files = load_kit(source)
        verify_runtime(args.aner, manifest["anerVersion"])
        agents = set(args.agent)
        if "manual" in agents and len(agents) > 1:
            fail("Use manual alone, or select one or more named agents")
    work = project / TRANSACTION
    try:
        work.mkdir()
    except FileExistsError:
        fail(f"Another installation is active or was interrupted; inspect {work}")
    try:
        old, dirs, prior = installed(project)
        new = projections(project, agents, old, files) if files else {}
        if prior == files and old == {name: digest(data) for name, data in new.items()}:
            print("Project kit already matches the requested state.")
            return
        apply(project, work, old, dirs, new, files)
    finally:
        if not (work / "KEEP").exists():
            shutil.rmtree(work)
    print(f"Installed Aner {manifest['anerVersion']} kit in {project}" if files
          else f"Uninstalled Aner kit from {project}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    install = commands.add_parser("install", help="Install or update a matching kit")
    install.add_argument("--agent", choices=("codex", "claude", "opencode", "manual"),
                         action="append", required=True, help="Repeat for each desired adapter")
    install.add_argument("--aner", default="aner", help="Aner executable on PATH or explicit path")
    remove = commands.add_parser("uninstall", help="Remove the managed kit and its adapters")
    for command in (install, remove):
        command.add_argument("--project", required=True, help="Existing application directory")
    try:
        run(parser.parse_args(), Path(__file__).resolve().parent)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.SubprocessError) as error:
        parser.exit(1, f"aner-adk: {error}\n")


if __name__ == "__main__":
    main()
