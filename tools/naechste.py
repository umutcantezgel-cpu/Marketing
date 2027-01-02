#!/usr/bin/env python3
"""Was kommt als Nächstes in Buffer? Reihenfolge und Stand für Tezgel.

  python3 tools/naechste.py instagram 4            nächste 4 Feed-Posts für Instagram, Termine frei gerechnet (30-Minuten-Takt, Nachtpause, Tageslimit)
  python3 tools/naechste.py facebook 4             dasselbe für Facebook (eigener Stand, eigenes Limit)
  python3 tools/naechste.py linkedin 3 2026-12-28T08:00   nächste 3 für LinkedIn (nur 5 pro Tag: 08, 11, 14, 17, 20 Uhr, mehr lehnt LinkedIn ab)
  python3 tools/naechste.py story 4                nächste 4 Stories
  python3 tools/naechste.py frei                   wie viele Sofort-Posts (Story, Reel, WA) jetzt je Kanal noch gehen, ohne das Limit zu reißen
  python3 tools/naechste.py fertig ig:EA-06@2026-12-26T09:30 fb:EA-06@2026-12-26T19:40   geplant eintragen (ohne @Termin = eben sofort gepostet)
                            weitere: „story:EA-02“ (beide Kanäle), „story-ig:EA-02“ (nur Instagram), „li:EA-02“ (LinkedIn), „reel:ig“ und „reel:fb“
  python3 tools/naechste.py rest                   Vorrat zählen
Buffer lässt in 24 Stunden höchstens 35 Posts auf Facebook und 50 auf Instagram zu, Stories und Reels zählen mit. Wir bleiben darunter (GRENZE).
Steht statt „bild“ ein „reel“ da, ist es die Buffer-ID eines Videos: als Reel posten (Instagram, Facebook), auf LinkedIn als normales Video. Eintragen wie jeden Post (ig:R4@…).
posting/termine.json hält alle gesendeten und geplanten Zeiten je Kanal. WA- und OR-Posts (Wissen, Orte) haben mehrere Bilder (Reihenfolge einhalten), auf LinkedIn als PDF.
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
GRENZE = {"instagram": 45, "facebook": 34}
TAG, TAKT = timedelta(hours=24), timedelta(minutes=30)
JAHR = ["111", "109", "059"]  # nur auf Termine ab 1. Januar 2027
REELS = ["R" + i for i in ("4 5 37 31 6 24 7 30 9 19 8 18 42 10 17 43 11 22 39 12 20 85 38 97 13 101 21 95 34 99 14 88 25 90 44 107 15 86 23 103 40 96 16 89 27 92 41 98 35 94 45 87 33 102 46 93 36 100 47 104 29 106 48 26 91 49 28 50 32").split()]
REELS[20:20] = ["R" + i for i in ("68 51 70 72 76 74 67 62 54 78 83 52 69 63 53 82 56 65 73 58 84 64 59").split()]
NEU = ("108 132 111 109 113 133 110 112 116 135 114 124 134 118 117 127 137 115 120 136 125 119 140 121 122 139 123 126 138 128 129 141 130 131 142 143 144").split()
REELS = REELS[:REELS.index("R13")] + [x for a, b in zip(REELS[REELS.index("R13"):], ["R" + i for i in NEU]) for x in (b, a)] + REELS[REELS.index("R13") + len(NEU):]  # ab R13 abwechselnd neu und alt
# R145 bis R192 (30.12.): je Ort ein Video zu Bad (145+), Balkon und Terrasse (158+) und Böden (171+), dazu Mitmach-Reels (184+). Ab R88 abwechselnd eingemischt.
_O = [0, 1, 3, 2, 4, 7, 6, 10, 5, 8, 9, 11, 12]  # große und nahe Orte zuerst
NEU2 = [f"R{x}" for n in range(13) for x in ([145 + _O[n]] + ([184 + n] if n < 9 else []) + [158 + _O[(n + 4) % 13], 171 + _O[(n + 8) % 13]])]
_I = REELS.index("R88")
REELS = REELS[:_I] + [x for a, b in zip(NEU2, REELS[_I:]) for x in (a, b)] + REELS[_I + len(NEU2):] + NEU2[len(REELS) - _I:]
# R201 bis R240 (31.12.): Reihe „Häufige Frage“, ab R186 jedes zweite Reel, wichtige Fragen (Geld, Dauer, Dusche) zuerst.
FRAGEN = [f"R{x}" for x in "205 216 222 238 208 201 221 213 212 239 206 224 233 236 204 225 202 217 215 207 234 235 223 211 227 240 219 209 214 231 220 226 203 237 229 218 230 210 232 228".split()]
_I = REELS.index("R186")
REELS = REELS[:_I] + [x for a, b in zip(FRAGEN, REELS[_I:]) for x in (a, b)] + REELS[_I + len(FRAGEN):] + FRAGEN[len(REELS) - _I:]
STORY_TZ = "119 118 120 122 065 121 114 123 126 115 124 113 116 125 117".split()


def lade(n, leer):
    f = P / n
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else leer


def feed():
    d = lade("buffer-tezgel.json", [])
    d = d if isinstance(d, list) else d["posts"]
    tz, ea, alt = {p["id"]: p for p in d}, lade("echte-arbeiten.json", []), lade("alt-texte.json", {})
    a, b = [e for e in ea], [tz["TZ-" + i] for i in TZ]
    reihe, w, o, runde = [], lade("wissen.json", []), lade("orte.json", []), 0
    while a or b or w or o:
        runde += 1
        reihe += w[:1] + a[:2] + b[:2]
        a, b, w = a[2:], b[2:], w[1:]
        if runde >= 4 and not runde % 2:  # ab der vierten Runde alle zehn Posts ein Ort
            reihe, o = reihe + o[:1], o[1:]
    reels = [{"id": k, **v} for k, v in lade("reels.json", {}).items() if "instagram" in v and "buffer" in v]
    reels.sort(key=lambda r: (REELS + [r["id"]]).index(r["id"]))
    kurzvideos = lade("kurzvideos.json", {})
    kv = [{"id": i, "reel": kurzvideos[i], "echt": True, "bild_ig": None, "bild_fl": None, **t} for i, t in lade("kurzvideo-texte.json", {}).items() if i in kurzvideos]
    reihe += reels + [tz["TZ-" + i] for i in JAHR]
    for x, r in enumerate(kv):  # neue Kurzvideos gleichmäßig zwischen die Reels
        reihe.insert(len(reihe) - len(JAHR) - len(reels) + min(2 * x + 1, len(reels) + x), r)
    for p in reihe:
        if p["id"].startswith("KV"):
            yield p
            continue
        if p["id"].startswith("R"):
            yield {"id": p["id"], "echt": True, "reel": p["buffer"], "titel": p["titel"], "instagram": p["instagram"],
                   "andere": p["facebook"].replace("utm_source=facebook", "utm_source={netz}"), "bild_ig": None, "bild_fl": None}
            continue
        t = p["texte"]
        if p["id"].startswith(("WA", "OR")):
            yield {"id": p["id"], "echt": True, "instagram": t["instagram"], "andere": t["facebook"].replace("utm_source=facebook", "utm_source={netz}"),
                   "bild_ig": [ZWEIG + x for x in p["bilder"]], "bild_fl": None, "alt": p["alt"], "pdf": ZWEIG + p["pdf"], "titel": p["titel"]}
            continue
        echt = p["id"].startswith("EA")
        yield {"id": p["id"], "echt": echt, "instagram": t["instagram"], "andere": t["facebook"].replace("utm_source=facebook", "utm_source={netz}"),
               "bild_ig": [ZWEIG + p["bild"]] if echt else [RAW + "main/" + x.split("/main/")[-1] for x in p["bilder_instagram"]],
               "bild_fl": None if echt else [RAW + "main/" + x.split("/main/")[-1] for x in p["bilder_andere"]],
               "alt": p["alt"] if echt else alt[p["id"]] + ". Text im Bild: " + t["facebook"].split("\n")[0]}


def kurz(x, k):
    """Fotopost als Kurzvideo (tools/kurzvideos.py): gleicher Text, aber „links/rechts“ wird zu „zuerst/danach“."""
    if x["id"] not in k:
        return x
    x = {**x, "reel": k[x["id"]], "titel": x["instagram"].split("\n")[0]}
    for n in ("instagram", "andere"):
        for alt, neu in (("Links liegen", "Zuerst liegen"), ("Rechts das Ergebnis", "Danach das Ergebnis"), ("Links die Gewebebahnen", "Zuerst die Gewebebahnen"), (", rechts der neue Boden", ", danach der neue Boden")):
            x[n] = x[n].replace(alt, neu)
    x.pop("alt", None)
    return x


def offen(erledigt, videos=1):
    """Offene Posts für einen Kanal. „videos“ = so viele Videos kommen auf einen Bildpost.

    LinkedIn 1 zu 1. Instagram und Facebook seit 31.12. 4 zu 1, dazu Fotoposts als Kurzvideo: Bis dahin hatten Videos auf Instagram
    in der Mitte 114 Aufrufe, Karussells 30, Einzelbilder 18.
    Instagram seit 2.1.2027 nur noch Videos, Bildposts erst danach: Videos lagen in der Mitte bei 120 Aufrufen, Bilder bei 7.
    """
    k = lade("kurzvideos.json", {}) if videos > 1 else {}
    alle = [kurz(x, k) for x in feed() if x["id"] not in erledigt and x["id"][3:] not in JAHR]
    r, p, seit = [x for x in alle if "reel" in x], [x for x in alle if "reel" not in x], 0
    if k:  # lange und kurze Videos abwechselnd, neue Kurzvideos (KV) erst nach den alten Fotoposts (EA)
        lang, kurze = [x for x in r if x["id"].startswith("R")], sorted((x for x in r if not x["id"].startswith("R")), key=lambda x: x["id"][:2])
        r = [x for paar in zip(lang, kurze) for x in paar] + lang[len(kurze):] + kurze[len(lang):]
    else:  # LinkedIn: dort laufen dieselben Fotos noch als Bild, die Kurzvideos dazu kommen ganz am Schluss
        r.sort(key=lambda x: x["id"].startswith("KV"))
    for i in reversed(erledigt):
        if not i.startswith(("R", "KV")) and i not in k:
            break
        seit += 1
    while r or p:
        if r and (seit < videos or not p):
            yield r.pop(0)
            seit += 1
        else:
            yield p.pop(0)
            seit = 0


def auswahl(erledigt, anzahl, naechster, videos=1):
    """Paare aus Post und Termin. Neujahrsposts kommen erst dran, wenn der Termin selbst im neuen Jahr liegt, dann vor allen anderen Bildposts."""
    f, jahr = list(offen(erledigt, videos)), [x for x in feed() if x["id"][3:] in JAHR and x["id"] not in erledigt]
    for _ in range(anzahl):
        if not f and not jahr:
            return
        t = naechster()
        if jahr and t.year >= 2027 and jahr[0]["id"] == "TZ-111":  # Neujahrsgruß als allererster Post im neuen Jahr
            f.insert(0, jahr.pop(0))
        elif jahr and t.year >= 2027 and not (f and "reel" in f[0]):
            posts = [jahr.pop(0)] + [y for y in f if "reel" not in y]  # die übrigen Bildposts rücken einen Platz weiter, der Wechsel mit den Reels bleibt
            f = [y if "reel" in y else posts.pop(0) for y in f] + posts
        if f:
            yield f.pop(0), t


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


def jetzt():
    return datetime.now(timezone(timedelta(hours=1))).replace(tzinfo=None, microsecond=0)


def passt(zeiten, t, kanal):
    """Bleibt jedes 24-Stunden-Fenster unter der Grenze, wenn t dazukommt?"""
    alle = sorted(zeiten + [t])
    return all(sum(e - TAG < x <= e for x in alle) <= GRENZE[kanal] for e in alle if t <= e < t + TAG)


def termin(zeiten, ab, kanal):
    t = ab
    while True:
        m = t.hour * 60 + t.minute
        if 15 < m < 390:
            t = t.replace(hour=6, minute=30)
        if passt(zeiten, t, kanal) and all(abs(t - x) >= timedelta(minutes=25) for x in zeiten if x > jetzt()):
            return t
        t += timedelta(minutes=10)


def main():
    stand, arg = {"feed": [], "facebook": [], "linkedin": [], "story": [], **lade("stand.json", {})}, sys.argv[1:]
    zeit = {k: [datetime.fromisoformat(x) for x in v] for k, v in lade("termine.json", {"instagram": [], "facebook": []}).items()}
    if arg[0] == "fertig":
        ziel = {"ig": ("feed", ["instagram"]), "fb": ("facebook", ["facebook"]), "li": ("linkedin", []), "story": ("story", ["instagram", "facebook"]),
                "story-ig": ("story", ["instagram"]), "reel": (None, None)}
        for i in arg[1:]:
            art, i = i.split(":", 1)
            i, _, wann = i.partition("@")
            liste, kanaele = ziel[art]
            if art == "reel":
                kanaele = [{"ig": "instagram", "fb": "facebook"}[i]]
            elif i not in stand[liste]:
                stand[liste].append(i)
            for k in kanaele:
                zeit[k].append(datetime.fromisoformat(wann) if wann else jetzt())
        alt = jetzt() - timedelta(hours=30)
        zeit = {k: [x.isoformat(timespec="minutes") for x in sorted(v) if x > alt] for k, v in zeit.items()}
        (P / "stand.json").write_text(json.dumps(stand, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (P / "termine.json").write_text(json.dumps(zeit, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return
    if arg[0] == "frei":
        for k, v in zeit.items():
            n, v = 0, list(v)
            while n < 20 and passt(v, jetzt(), k):
                n, v = n + 1, v + [jetzt()]
            print(k, n, "sofort möglich,", sum(x > jetzt() - TAG and x <= jetzt() for x in zeit[k]), "in den letzten 24 Stunden,", sum(x > jetzt() for x in zeit[k]), "geplant")
        return
    f, s = list(offen(stand["feed"])), [x for x in stories() if x["id"] not in stand["story"]]
    if arg[0] == "rest":
        print(len(f), "für Instagram,", len([x for x in feed() if x["id"] not in stand["facebook"]]), "für Facebook,", len(s), "Stories,", len([x for x in feed() if x["id"] not in stand["linkedin"]]), "für LinkedIn")
    elif arg[0] == "linkedin":
        t = datetime.fromisoformat(arg[2])
        zeiten = [t]
        while len(zeiten) < int(arg[1]):
            t = t + timedelta(hours=3) if t.hour < 20 else (t + timedelta(days=1)).replace(hour=8)
            zeiten.append(t)
        for x, t in auswahl(stand["linkedin"], int(arg[1]), lambda i=iter(zeiten): next(i)):
            x["text"] = x.pop("andere").replace("{netz}", "linkedin")
            x["bild"] = x.pop("bild_fl") or x["bild_ig"]
            if "pdf" in x:
                x.pop("bild"), x.pop("alt")
            if "reel" in x:
                x.pop("bild")
            x.pop("instagram"), x.pop("bild_ig")
            print(json.dumps({"dueAt": t.isoformat() + "+01:00", **x}, ensure_ascii=False))
    elif arg[0] == "story":
        for x in s[:int(arg[1])]:
            print(json.dumps(x, ensure_ascii=False))
    else:
        k = arg[0]
        v = zeit[k]

        def naechster():
            v.append(termin(v, max([y + TAKT for y in v if y > jetzt()] + [jetzt() + timedelta(minutes=10)]), k))
            return v[-1]

        for x, t in auswahl(stand["feed" if k == "instagram" else "facebook"], int(arg[1]), naechster, 1000 if k == "instagram" else 4):
            x["text"] = x["instagram"] if k == "instagram" else x["andere"].replace("{netz}", "facebook")
            x["bild"] = x["bild_ig"] if k == "instagram" else x["bild_fl"] or x["bild_ig"]
            for y in ("instagram", "andere", "bild_ig", "bild_fl", "pdf"):
                x.pop(y, None)
            if "reel" in x:
                x.pop("bild")
            print(json.dumps({"dueAt": t.isoformat(timespec="seconds") + "+01:00", **x}, ensure_ascii=False))


if __name__ == "__main__":
    main()
