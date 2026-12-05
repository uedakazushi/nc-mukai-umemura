#!/usr/bin/env python3
"""Check restart reading budget, not mathematical completeness."""
from pathlib import Path
import argparse
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
BUDGET = {"00_research_plan.md": 8192, "AGENTS.md": 8192,
          "README.md": 4096, "notes/task_map.md": 8192}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true",
                        help="also fail on budget excess")
    args = parser.parse_args()
    excess, missing = [], []
    for name, limit in BUDGET.items():
        path = ROOT / name
        data = path.read_bytes()
        print(f"{name}: {len(data)} / {limit} bytes")
        if len(data) > limit:
            excess.append(name)
        for target in re.findall(r"\]\(([^)]+)\)", data.decode("utf-8")):
            if "://" in target or target.startswith("#"):
                continue
            if not (path.parent / unquote(target.split("#", 1)[0])).exists():
                missing.append((name, target))
    print("Required reading bytes:", sum((ROOT / n).stat().st_size for n in ("00_research_plan.md", "AGENTS.md")))
    if excess:
        print("Budget exceeded; reorganize or explain exception:", ", ".join(excess))
    if missing:
        print("Missing entry links:", missing)
    return int(bool(missing or (args.strict and excess)))

if __name__ == "__main__":
    raise SystemExit(main())
