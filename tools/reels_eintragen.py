#!/usr/bin/env python3
"""Texte der neuen Reels nach posting/reels.json, mit Buffer-ID: python3 tools/reels_eintragen.py R31=ID R37=ID …"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from reels_daten import texte  # noqa: E402

P = Path(__file__).resolve().parent.parent / "posting/reels.json"
d, t = json.loads(P.read_text(encoding="utf-8")), texte()
for a in sys.argv[1:]:
    rid, buffer = a.split("=")
    d[rid] = {"buffer": buffer, **t[rid]}
P.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(d), "Reels, ohne Video noch:", " ".join(k for k in t if k not in d))
