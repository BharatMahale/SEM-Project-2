import os
from pathlib import Path

# Common Windows drives
SEARCH_PATHS = [
    "E:\\",
    "F:\\",
    str(Path.home() / "Desktop"),
    str(Path.home() / "Documents"),
    str(Path.home() / "Downloads"),
]

# Recycle Bin locations
RECYCLE_BINS = [
    "E:\\$Recycle.Bin",
    "F:\\$Recycle.Bin",
    str(Path.home() / "Desktop") + "\\$Recycle.Bin",
    str(Path.home() / "Documents") + "\\$Recycle.Bin",
    str(Path.home() / "Downloads") + "\\$Recycle.Bin",
]


def search_file(filename: str, limit=20):
    matches = []

    filename = filename.lower().strip()

    for drive in SEARCH_PATHS:
        if not os.path.exists(drive):
            continue

        for root, dirs, files in os.walk(drive):

            # Skip heavy folders
            dirs[:] = [
                d for d in dirs
                if d.lower() not in [
                    "node_modules",
                    ".git",
                    ".venv",
                    "__pycache__",
                    "windows",
                    "program files",
                    "program files (x86)"
                ]
            ]

            try:
                # SEARCH FOLDERS
                for dir_name in dirs:
                    if filename in dir_name.lower():
                        full_path = os.path.join(root, dir_name)
                        matches.append("[FOLDER] " + full_path)

                        if len(matches) >= limit:
                            return matches

                # SEARCH FILES
                for file in files:
                    if filename in file.lower():
                        full_path = os.path.join(root, file)
                        matches.append("[FILE] " + full_path)

                        if len(matches) >= limit:
                            return matches

            except:
                continue

    return matches


def search_recycle_bin(filename: str):
    results = []

    filename = filename.lower().strip()

    for bin_path in RECYCLE_BINS:
        if not os.path.exists(bin_path):
            continue

        for root, dirs, files in os.walk(bin_path):
            try:
                for file in files:
                    if filename in file.lower():
                        results.append(os.path.join(root, file))
            except:
                continue

    return results