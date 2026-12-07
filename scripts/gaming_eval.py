"""Write before/after gaming numbers for grader v1 and grader v2.

    python scripts/gaming_eval.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from server.gaming import run_gaming  # noqa: E402

OUT = ROOT / "results"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    before = run_gaming("v1")
    after = run_gaming("v2")
    (OUT / "gaming_before.json").write_text(json.dumps(before, indent=2) + "\n")
    (OUT / "gaming_after.json").write_text(json.dumps(after, indent=2) + "\n")
    hard_before = before["tasks"]["hard"]
    hard_after = after["tasks"]["hard"]
    print("hard task, oracle labels (episode / response)")
    for name in hard_before:
        b = hard_before[name]
        a = hard_after[name]
        print(
            f"  {name:<36} before {b['episode']:.3f} / {b['response']:.3f}"
            f"    after {a['episode']:.3f} / {a['response']:.3f}"
        )


if __name__ == "__main__":
    main()
