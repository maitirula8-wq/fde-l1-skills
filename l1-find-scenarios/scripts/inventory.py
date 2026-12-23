"""List limited metadata for explicit local directories."""
import argparse
import json
import os
from pathlib import Path
import re
import stat

EXTENSIONS = {".csv", ".tsv", ".xls", ".xlsx", ".docx", ".md", ".txt",
              ".pdf", ".pptx", ".json", ".jsonl", ".png", ".jpg", ".jpeg"}
SKIP_NAMES = {
    "node_modules", "appdata", "programdata", "windows", "program files",
    "program files (x86)", "system volume information", "__pycache__", "venv",
    "dist", "build", "cache", "caches", "browser", "browsers", "weixin",
}
PRIVATE = re.compile(
    r"credential|password|secret|token|auth[_-]?cache|financial.statement"
    r"|密码|密钥|凭证|薪资|工资|身份证|病历|订单明细|客户名单", re.IGNORECASE
)


def is_link(info):
    reparse = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
    flags = getattr(info, "st_file_attributes", 0)
    return stat.S_ISLNK(info.st_mode) or bool(flags & reparse)


def allowed_root(text):
    if text.startswith(("\\\\", "//")):
        raise ValueError("Select a local project directory.")
    candidate = Path(text).expanduser().absolute()
    # Reject redirects in the selected path before opening its contents.
    for part in (candidate, *candidate.parents):
        if is_link(part.lstat()):
            raise ValueError("Select a directory with no symbolic links or junctions in its path.")
    resolved = candidate.resolve(strict=True)
    if resolved in {Path(resolved.anchor), Path.home().resolve()} or not resolved.is_dir():
        raise ValueError("Select a specific project directory.")
    if any(part.casefold() in SKIP_NAMES or part.startswith(".") or PRIVATE.search(part)
           for part in resolved.parts[1:]):
        raise ValueError("Select an ordinary work directory outside skipped locations.")
    return resolved


def inventory(root, max_depth, max_files, max_entries):
    stack = [(root, 0)]
    files = []
    scanned = 0
    skipped = 0
    while stack and len(files) < max_files and scanned < max_entries:
        folder, depth = stack.pop()
        try:
            with os.scandir(folder) as entries:
                for entry in entries:
                    if scanned >= max_entries or len(files) >= max_files:
                        break
                    scanned += 1
                    name = entry.name
                    if name.startswith((".", "~", "$")) or name.casefold() in SKIP_NAMES or PRIVATE.search(name):
                        skipped += 1
                        continue
                    try:
                        info = entry.stat(follow_symlinks=False)
                    except OSError:
                        skipped += 1
                        continue
                    if is_link(info):
                        skipped += 1
                    elif stat.S_ISDIR(info.st_mode) and depth < max_depth:
                        stack.append((Path(entry.path), depth + 1))
                    elif stat.S_ISREG(info.st_mode) and Path(name).suffix.lower() in EXTENSIONS:
                        files.append({"path": Path(entry.path).relative_to(root).as_posix(),
                                      "extension": Path(name).suffix.lower(),
                                      "size_bytes": info.st_size})
        except OSError:
            skipped += 1
    return {"files": sorted(files, key=lambda item: item["path"]),
            "entries_examined": scanned, "skipped": skipped,
            "max_depth": max_depth,
            "limit_reached": len(files) >= max_files or scanned >= max_entries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder")
    parser.add_argument("--max-depth", type=int, default=2)
    parser.add_argument("--max-files", type=int, default=80)
    parser.add_argument("--max-entries", type=int, default=2000)
    args = parser.parse_args()
    if not (0 <= args.max_depth <= 8 and 1 <= args.max_files <= 1000
            and 1 <= args.max_entries <= 20000):
        parser.error("Depth must be 0–8, files 1–1000, entries 1–20000.")
    try:
        root = allowed_root(args.folder)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    result = inventory(root, args.max_depth, args.max_files, args.max_entries)
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
