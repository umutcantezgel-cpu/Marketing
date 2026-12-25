#!/usr/bin/env python3
"""Was kommt als Nächstes in Buffer? Reihenfolge und Stand für Tezgel.

  python3 tools/naechste.py 6 2026-12-26T06:30     nächste 6 Feed-Posts mit Terminen im 30-Minuten-Takt (Nachtpause 00:15 bis 06:30)
  python3 tools/naechste.py linkedin 3 2026-12-28T08:00   nächste 3 für LinkedIn (nur 5 pro Tag: 08, 11, 14, 17, 20 Uhr, mehr lehnt LinkedIn ab)
  python3 tools/naechste.py story 4                nächste 4 Stories
  python3 tools/naechste.py fertig EA-01 TZ-060    als angelegt eintragen (Feed), „story:EA-02“ für Stories, „li:EA-02“ für LinkedIn
  python3 tools/naechste.py rest                   Vorrat zählen
Der Feed-Takt gilt für Instagram und Facebook. WA-Posts haben mehrere Bilder (Reihenfolge einhalten), auf LinkedIn als PDF.
"""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "posting"
RAW = "https://raw.githubusercontent.com/umutcantezgel-cpu/Marketing/"
ZWEIG = RAW + "claude/epic-sagan-7pyosu/"
TZ = ("014 008 068 095 099 010 101 075 003 045 072 076 057 005 013 015 016 009 042 046 019 047 043 048 052 053 054 051 061 062 056 069 "
      "082 083 084 070 085 088 094 071 086 098 096 073 100 107 097 074 108 112").split()
JAHR = ["111", "109", "059"]  # erst ab 1. Januar 2027
STORY_TZ = "119 118 120 122 065 121 114 123 126 115 124 113 116 125 117".split()


def lade(n, leer):
    f = P / n
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else leer


def feed():
    d = lade("buffer-tezgel.json", [])
    d = d if isinstance(d, list) else d["posts"]
    tz, ea, alt = {p["id"]: p for p in d}, lade("echte-arbeiten.json", []), lade("alt-texte.json", {})
    a, b = [e for e in ea], [tz["TZ-" + i] for i in TZ]
    heute = datetime.now(timezone(timedelta(hours=1))).date().isoformat()
    if heute >= "2027-01-01":
        b = [tz["TZ-" + i] for i in JAHR] + b
    reihe, w = [], lade("wissen.json", [])
    while a or b or w:
        reihe += w[:1] + a[:2] + b[:2]
        a, b, w = a[2:], b[2:], w[1:]
    for p in reihe:
        t = p["texte"]
        if p["id"].startswith("WA"):
            yield {"id": p["id"], "echt": True, "instagram": t["instagram"], "andere": t["facebook"].replace("utm_source=facebook", "utm_source={netz}"),
                   "bild_ig": [ZWEIG + x for x in p["bilder"]], "bild_fl": None, "alt": p["alt"], "pdf": ZWEIG + p["pdf"], "titel": p["titel"]}
            continue
        echt = p["id"].startswith("EA")
        yield {"id": p["id"], "echt": echt, "instagram": t["instagram"], "andere": t["facebook"].replace("utm_source=facebook", "utm_source={netz}"),
               "bild_ig": [ZWEIG + p["bild"]] if echt else [RAW + "main/" + x.split("/main/")[-1] for x in p["bilder_instagram"]],
               "bild_fl": None if echt else [RAW + "main/" + x.split("/main/")[-1] for x in p["bilder_andere"]],
               "alt": p["alt"] if echt else alt[p["id"]] + ". Text im Bild: " + t["facebook"].split("\n")[0]}


def stories():
    ea = [e["id"] for e in lade("echte-arbeiten.json", []) if len(e["quellen"]) == 1]
    tit = {e["id"]: e["titel"] for e in lade("echte-arbeiten.json", [])}
    a, b = ea[:], ["TZ-" + i for i in STORY_TZ]
    while a or b:
        for i in a[:3]:
            yield {"id": i, "url": f"{ZWEIG}Tezgel/echte-arbeiten-story/{i}-story.jpg", "ki": False, "alt": f"Story: {tit[i]}. Echte Arbeit, mehr auf tezgel.de"}
        for i in b[:1]:
            yield {"id": i, "url": f"{RAW}main/Tezgel/bilder/story-9x16/{i}.jpg", "ki": True, "alt": "Story von Fliesenverlegung Tezgel"}
        a, b = a[3:], b[1:]


def main():
    stand, arg = {"feed": [], "linkedin": [], "story": [], **lade("stand.json", {})}, sys.argv[1:]
    if arg[0] == "fertig":
        for i in arg[1:]:
            art, i = ("story", i[6:]) if i.startswith("story:") else ("linkedin", i[3:]) if i.startswith("li:") else ("feed", i)
            if i not in stand[art]:
                stand[art].append(i)
        (P / "stand.json").write_text(json.dumps(stand, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return
    f, s = [x for x in feed() if x["id"] not in stand["feed"]], [x for x in stories() if x["id"] not in stand["story"]]
    if arg[0] == "rest":
        print(len(f), "Feed-Posts,", len(s), "Stories,", len([x for x in feed() if x["id"] not in stand["linkedin"]]), "für LinkedIn")
    elif arg[0] == "linkedin":
        t = datetime.fromisoformat(arg[2])
        for x in [x for x in feed() if x["id"] not in stand["linkedin"]][:int(arg[1])]:
            x["text"] = x.pop("andere").replace("{netz}", "linkedin")
            x["bild"] = x.pop("bild_fl") or x["bild_ig"]
            if "pdf" in x:
                x.pop("bild"), x.pop("alt")
            x.pop("instagram"), x.pop("bild_ig")
            print(json.dumps({"dueAt": t.isoformat() + "+01:00", **x}, ensure_ascii=False))
            t = t + timedelta(hours=3) if t.hour < 20 else (t + timedelta(days=1)).replace(hour=8)
    elif arg[0] == "story":
        for x in s[:int(arg[1])]:
            print(json.dumps(x, ensure_ascii=False))
    else:
        t = datetime.fromisoformat(arg[1]) if len(arg) > 1 else None
        for x in f[:int(arg[0])]:
            if t:
                if t.hour * 60 + t.minute > 15 and t.hour * 60 + t.minute < 390:
                    t = t.replace(hour=6, minute=30)
                x = {"dueAt": t.isoformat() + "+01:00", **x}
                t += timedelta(minutes=30)
            x["andere"] = x["andere"].replace("{netz}", "facebook")
            print(json.dumps(x, ensure_ascii=False))


if __name__ == "__main__":
    main()
