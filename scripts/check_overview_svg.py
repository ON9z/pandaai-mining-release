#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assert that assets/overview.svg numbers match the six report files (stdlib only)."""
import re, sys, xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    raw = (ROOT / "assets" / "overview.svg").read_text(encoding="utf-8")
    ET.fromstring(raw)
    text = " ".join(t.strip() for t in re.findall(r">([^<]*)<", raw) if t.strip())
    reports = sorted((ROOT / "reports").glob("candidates*.report.md"))
    assert len(reports) == 6, len(reports)
    names = []
    for fp in reports:
        t = fp.read_text(encoding="utf-8")
        assert "Raw CLI payloads (including `raw_result` paths) were excluded from this release" in t, fp.name
        assert "in the CSV" not in t, fp.name
        rows = [l for l in t.splitlines() if l.startswith("| ") and not l.startswith("| ---") and not l.startswith("| name ")]
        names += [l.split("|")[1].strip() for l in rows]
    assert len(names) == 56 and len(set(names)) == 31, (len(names), len(set(names)))
    for s in ["PandaAI mining — a five-factor pool, beta not alpha", "Platform reports 6",
              "Candidate rows / names 56 / 31", "Submitted pool 5 factors (size + 4 value)",
              "Verdict β, not α", "348 public fields"]:
        assert s in text, s
    print("overview.svg matches reports: 6 reports, 56 rows, 31 names, 5-factor pool, beta not alpha")
    return 0

if __name__ == "__main__":
    sys.exit(main())
