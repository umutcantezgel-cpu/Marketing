#!/usr/bin/env python3
"""Zeigt die nächsten Posts fertig zum Anlegen in Buffer: Termin, Text, Bilder (mit Buffer-ID) und Einstellungen.

python3 tools/bereit.py instagram 3 [ab der wievielten Stelle]
python3 tools/bereit.py facebook 2
python3 tools/bereit.py linkedin 2 2026-12-28T17:00
python3 tools/bereit.py aufraeumen      nimmt Bilder aus hochgeladen.json, die auf allen Kanälen verplant sind
"""
import json, subprocess, sys, pathlib

W = pathlib.Path(__file__).resolve().parent.parent
HOCH = W / "posting/hochgeladen.json"


def ids(hoch, kanal, pid, pdf=False):
    if pdf:  # LinkedIn-PDF steht unter li:<ID>; die Bilder des Posts passen dafür nicht
        return [hoch["li:" + pid]] if isinstance(hoch.get("li:" + pid), str) else hoch.get("li:" + pid)
    for k in {"instagram": ("ig:",), "facebook": ("fl:",), "linkedin": ("li:", "fl:")}[kanal] + ("",):
        if k + pid in hoch:
            v = hoch[k + pid]
            return v if isinstance(v, list) else [v]
    return None


def zeige(kanal, rest):
    hoch = json.loads(HOCH.read_text())
    out = subprocess.run([sys.executable, str(W / "tools/naechste.py"), kanal, *rest], capture_output=True, text=True, check=True).stdout
    for zeile in out.splitlines():
        d = json.loads(zeile)
        pid = d["id"]
        print(f"=== {pid}  {d['dueAt']}")
        print(d["text"])
        if "reel" in d:
            assets = [{"video": {"id": d["reel"], "metadata": {**({} if kanal == "linkedin" else {"thumbnailOffset": 2200}), "title": d["titel"]}}}]
        else:
            liste = ids(hoch, kanal, pid, "pdf" in d)
            if not liste:
                print("!! noch nicht hochgeladen:", d.get("pdf") or d.get("bild"))
                continue
            if "pdf" in d:
                assets = [{"document": {"id": liste[0], "title": d["titel"]}}]
            else:
                alt = d["alt"] if isinstance(d["alt"], list) else [d["alt"]] * len(liste)
                if pid == "TZ-076" and not isinstance(d["alt"], list):
                    alt = TZ076
                    if kanal != "instagram":
                        liste = liste[:5]
                assets = [{"image": {"id": i, "metadata": {"altText": a.replace("?.", "?")}}} for i, a in zip(liste, alt)]
        meta = {}
        if kanal == "instagram":
            meta = {"instagram": {"type": "reel" if "reel" in d else "post", "shouldShareToFeed": True}}
            if d.get("echt") is False:
                meta["instagram"]["isAiGenerated"] = True
        elif kanal == "facebook":
            meta = {"facebook": {"type": "reel" if "reel" in d else "post"}}
        print("assets:", json.dumps(assets, ensure_ascii=False))
        print("metadata:", json.dumps(meta))


TZ076 = [
    "Ebene Dusche mit Duschrinne. Text im Bild: Dusche ohne Stufe: Darauf kommt es an",
    "Duschrinne aus der Nähe. Text im Bild: 1. Rinne bündig in der Fläche",
    "Nasser Duschboden. Text im Bild: 2. Gefälle zur Rinne",
    "Abgedichtete Ecke mit Dichtband. Text im Bild: 3. Ecken sauber abgedichtet",
    "Duschecke mit Nische. Text im Bild: 4. Fugen in einer Linie",
    "Fliesenfläche. Text im Bild: Ihre Dusche, gemeinsam geplant. Link in Bio",
]


def aufraeumen():
    hoch = json.loads(HOCH.read_text())
    stand = json.loads((W / "posting/stand.json").read_text())
    noetig = {"ig": ["feed"], "li": ["linkedin"], "fl": ["facebook", "linkedin"], "story": ["story"], "": ["feed", "facebook", "linkedin"]}
    weg = []
    for k in list(hoch):
        if k == "hinweis":
            continue
        art, _, pid = k.rpartition(":")
        if all(pid in stand[n] for n in noetig[art]):
            weg.append(k)
            del hoch[k]
    HOCH.write_text(json.dumps(hoch, ensure_ascii=False, indent=2) + "\n")
    print("entfernt:", weg)


if __name__ == "__main__":
    if sys.argv[1] == "aufraeumen":
        aufraeumen()
    else:
        zeige(sys.argv[1], sys.argv[2:])
