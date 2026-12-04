# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Record epubveri's rule key for every message in the stored epubveri outputs.

    python3 scripts/epubveri-rules.py     write scripts/lib/epubveri-rules.json

A message id such as RSC-005 covers many rules; `--format json` names the
rule. The stored outputs are the human report, which does not. This script
runs `epubveri -u --advisory --format json` on every book, puts the findings in
the report's order (most severe first, document order within a severity) and
checks that they are the messages of the newest stored output. `release.py
index` reads the file for `epubveri.findings`.

Run it after scripts/check.py has written every book's output for the epubveri
version on PATH. It stops if the two do not agree.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import release  # noqa: E402


def findings(book: Path) -> tuple[str, list[tuple[str, str | None]]]:
    """epubveri's version and ("LEVEL ID", rule or None) per finding."""
    p = subprocess.run(["epubveri", "-i", str(book), "-u", "--advisory", "--format", "json"],
                       capture_output=True, text=True)
    data = json.loads(p.stdout)
    items = [i for i in data["inputs"][0]["items"] if i["type"] == "finding"]
    items.sort(key=lambda i: release.LEVELS.index(i["severity"].upper()))       # stable
    return data["tool_version"], [(f"{i['severity'].upper()} {i['code']}", i.get("rule") or None) for i in items]


def main() -> int:
    entries = release.library()
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 4) - 2)) as pool:
        results = list(pool.map(lambda e: findings(ROOT / e["book"]), entries))
    bad, rules = [], {}
    for e, (version, found) in zip(entries, results):
        if version != e["epubveri"]["version"]:
            bad.append(f"{e['book']}: the newest output is from {e['epubveri']['version']}, this is {version}")
        elif [m for m, _ in found] != e["epubveri"]["messages"]:
            bad.append(f"{e['book']}: json gives {[m for m, _ in found]}, the output {e['epubveri']['messages']}")
        elif found:
            rules[e["book"]] = [r for _, r in found]
    if bad:
        print("\n".join(bad), file=sys.stderr)
        return 1
    out = {"version": results[0][0], "rules": rules}
    release.RULES.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    every = [r for rs in rules.values() for r in rs]
    print(f"{release.RULES.relative_to(ROOT)}: {len(every)} messages in {len(rules)} books, "
          f"{len(set(every) - {None})} rules, {every.count(None)} messages with no rule")
    return 0


if __name__ == "__main__":
    sys.exit(main())
