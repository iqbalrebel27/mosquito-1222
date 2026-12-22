#!/usr/bin/env python3
"""Single Tonight - one line, in the mosquito's own voice."""

import os

ENTRY = (
    "3:18. your ring's on the dresser, so i bit the pale stripe "
    "it left on your finger. single tonight."
)


def candidate_paths():
    """Output locations in priority order, deduplicated by absolute path
    so an env dir that aliases output/ is never written twice."""
    raw = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        raw.append(os.path.join(env_dir, "entry.txt"))
    raw.append("/output/entry.txt")
    raw.append(os.path.join("output", "entry.txt"))
    raw.append("entry.txt")
    seen = set()
    paths = []
    for path in raw:
        key = os.path.abspath(path)
        if key not in seen:
            seen.add(key)
            paths.append(path)
    return paths


def main():
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(ENTRY.strip() + "\n")
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
