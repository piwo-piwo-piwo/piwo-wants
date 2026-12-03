#!/usr/bin/env python3
"""tidy.py — turn a messy folder of files into a tidy one.

Usage:
    python3 tidy.py <folder> [--dry-run] [--undo]

Rules:
  * Only files in the top level of <folder> are moved; subfolders are left alone.
  * Files are sorted by extension into: Images, Documents, Audio, Video,
    Code, Archives, Spreadsheets, Other.
  * Hidden files, tidy.py itself, and the log file are never moved.
  * Name collisions get a _1, _2 suffix instead of overwriting.
  * Every real run writes .tidy-log.json in the folder; --undo restores
    the last run from that log. Nothing is ever deleted.

Stdlib only. No dependencies.
"""

import argparse
import json
import shutil
import sys
from pathlib import Path

GROUPS = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg", ".heic"},
    "Documents": {".pdf", ".txt", ".md", ".doc", ".docx", ".rtf", ".epub"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Video": {".mp4", ".mov", ".mkv", ".webm", ".avi"},
    "Code": {".py", ".js", ".ts", ".c", ".cpp", ".h", ".java", ".rs", ".html", ".css", ".json", ".sh"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z"},
    "Spreadsheets": {".csv", ".xls", ".xlsx", ".ods"},
}

LOG_NAME = ".tidy-log.json"


def group_for(path: Path) -> str:
    for name, exts in GROUPS.items():
        if path.suffix.lower() in exts:
            return name
    return "Other"


def unique_dest(dest_dir: Path, name: str) -> Path:
    dest = dest_dir / name
    if not dest.exists():
        return dest
    stem, suffix = Path(name).stem, Path(name).suffix
    i = 1
    while True:
        candidate = dest_dir / f"{stem}_{i}{suffix}"
        if not candidate.exists():
            return candidate
        i += 1


def plan(folder: Path):
    moves = []
    for item in sorted(folder.iterdir()):
        if not item.is_file():
            continue
        if item.name.startswith(".") or item.name == "tidy.py" or item.name == LOG_NAME:
            continue
        dest_dir = folder / group_for(item)
        moves.append((item, unique_dest(dest_dir, item.name)))
    return moves


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Tidy a messy folder by file type.")
    parser.add_argument("folder", nargs="?", help="folder to tidy")
    parser.add_argument("--dry-run", action="store_true", help="show the plan, move nothing")
    parser.add_argument("--undo", action="store_true", help="restore the last tidy run")
    args = parser.parse_args(argv)

    if args.undo:
        if not args.folder:
            print("tidy: --undo needs a folder", file=sys.stderr)
            return 2
        folder = Path(args.folder)
        log_path = folder / LOG_NAME
        if not log_path.exists():
            print(f"tidy: no {LOG_NAME} in {folder} — nothing to undo")
            return 1
        log = json.loads(log_path.read_text())
        restored = 0
        for entry in log["moves"]:
            src = Path(entry["dest"])
            dst = Path(entry["src"])
            if src.exists() and not dst.exists():
                src.rename(dst)
                restored += 1
        # Remove empty group folders left behind.
        for entry in log["moves"]:
            parent = Path(entry["dest"]).parent
            if parent.exists() and parent != folder and not any(parent.iterdir()):
                parent.rmdir()
        log_path.unlink()
        print(f"tidy: restored {restored} file(s) in {folder}")
        return 0

    if not args.folder:
        parser.print_usage(sys.stderr)
        return 2
    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"tidy: {folder} is not a folder", file=sys.stderr)
        return 2

    moves = plan(folder)
    if not moves:
        print(f"tidy: {folder} is already tidy — nothing to move")
        return 0

    if args.dry_run:
        for src, dst in moves:
            print(f"  {src.name}  ->  {dst.parent.name}/{dst.name}")
        print(f"tidy: {len(moves)} file(s) would move (dry run, nothing moved)")
        return 0

    moved = []
    for src, dst in moves:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
        moved.append({"src": str(src), "dest": str(dst)})
    (folder / LOG_NAME).write_text(json.dumps({"moves": moved}, indent=2) + "\n")
    print(f"tidy: moved {len(moved)} file(s) in {folder} (log: {LOG_NAME}, --undo to reverse)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
