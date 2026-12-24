#!/usr/bin/env python3
"""Buffer-Plan für Tezgel: 4 Posts pro Tag und Kanal, fertige Texte je Netzwerk.

Schreibt posting/buffer-tezgel.json (zum Einplanen) und posting/buffer-tezgel.md (zum Lesen).
Posts, die auf eine Freigabe warten (posting.holds), bleiben draußen, bis ihre ID in geprueft.txt steht.

  python3 tools/buffer_plan.py [JJJJ-MM-TT]     erster Tag, Standard 2026-12-25
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import posting as P  # noqa: E402

TZ = ZoneInfo("Europe/Berlin")
SLOTS = ["08:00", "12:00", "16:00", "19:00"]
RAW = "https://raw.githubusercontent.com/umutcantezgel-cpu/Marketing/main/Tezgel/bilder"
SITE = "https://www.tezgel.de"
ORTE = ["Wetzlar, Aßlar und Umgebung", "Gießen, Wetzlar und Umgebung", "Herborn, Aßlar und Umgebung",
        "Wetzlar, Gießen und Umgebung"]
FEST = {"TZ-111": "2027-01-01", "TZ-059": "2027-01-01", "TZ-109": "2027-01-01"}
RAUS = {"TZ-064", "TZ-110", "TZ-018"}  # TZ-064 am 24.12. gesendet, sonst Zeitfenster vorbei
# Zuerst die Posts mit klarem Anlass für eine Anfrage, dann Themenwechsel
ZUERST = """TZ-011 TZ-044 TZ-041 TZ-001 TZ-087 TZ-007 TZ-063 TZ-002 TZ-012 TZ-004 TZ-060 TZ-014 TZ-008 TZ-068 TZ-095
TZ-099 TZ-010 TZ-101 TZ-075 TZ-003 TZ-045 TZ-072 TZ-076 TZ-057""".split()
ZIEL = {
    "/fliesenreparatur": "008", "/fliesen/fugensanierung": "007 101", "/bad/badsanierung": "041 042 043 068 071 075",
    "/bad/barrierefreies-bad": "002 063 072 073 076 108", "/bad/fliesen": "044 069 070 112", "/bad": "074",
    "/balkon-terrasse/balkonsanierung": "004 095 097", "/balkon-terrasse/stelzlager": "005",
    "/balkon-terrasse/terrassenplatten": "052 094 096", "/treppen/aussentreppe": "009",
    "/treppen/innentreppe": "045 082", "/treppen/treppenhaus": "046", "/fliesen/holzoptik": "010",
    "/fliesen/auf-fussbodenheizung": "011", "/fliesen/kueche": "012", "/fliesen/neubau": "014",
    "/fliesen/flur-diele": "047", "/fliesen/verlegemuster": "048", "/fliesen/grossformat": "003 061 084 088 109",
    "/fliesen/fliesenarten": "107", "/fliesen/verlegetechnik": "062 100", "/fliesen": "085 086",
    "/fliesen/abnahme": "098", "/fliesen/konfigurator": "056", "/naturstein": "013 083 087",
    "/naturstein/marmor-kalkstein": "053", "/untergrund-abdichtung/din-18534": "015",
    "/untergrund-abdichtung/fliesen-auf-fliesen": "051", "/untergrund-abdichtung/estrich-belegreife": "054",
    "/fliesen/renovierung": "016", "/beratung": "019", "/fliesen/festpreisangebot": "001", "/termin": "099",
    "/kontakt": "057 060", "/ueber-uns": "059", "/": "064 111",
}
LINK = {f"TZ-{n}": path for path, ids in ZIEL.items() for n in ids.split()}


def ohne_bio(c):
    c = c.replace("beim Termin vor Ort, kostenfrei: Link in Bio.", "beim kostenfreien Termin vor Ort.")
    c = c.replace("Termin anfragen: Link in Bio oder 06441 / 44 83 567.", "")
    c = c.replace("einen Termin vor Ort vereinbaren, kostenfrei: Link in Bio.", "einen kostenfreien Termin vor Ort vereinbaren.")
    c = re.sub(r"\s*Termin vor Ort(, kostenfrei)?: (Link in Bio|kostenfrei)\.", "", c)
    return re.sub(r": Link in Bio\.", ".", c).strip()


def url(i, netz):
    return f"{SITE}{LINK[i]}?utm_source={netz}&utm_medium=social&utm_campaign={i.lower()}"


def texte(e, nr):
    i, kern = e["id"], ohne_bio(e["caption"])
    kopf = e["headline"]
    gruss = i in ("TZ-064", "TZ-111")
    insta = e["caption"].replace(" Termin vor Ort, kostenfrei: Link in Bio.", "") if i == "TZ-064" else e["caption"]
    if "Link in Bio" not in insta and not gruss:
        insta = re.sub(r"\s*Termin vor Ort: kostenfrei\.", "", insta) + "\n\nTermin vor Ort, kostenfrei: Link in Bio."
    mit = (lambda n: f"{kopf}\n\n{kern}") if gruss else (
        lambda n: f"{kopf}\n\n{kern}\n\nMehr dazu und kostenfreier Termin vor Ort: {url(i, n)}")
    google = kern
    if i == "TZ-057":  # keine Telefonnummern in Google-Beiträgen
        google = "Haben Sie Fragen zu Ihrem Bad, Boden oder Balkon? Schreiben Sie uns, die Nummer steht auf unserer Website."
    if not gruss and i != "TZ-060":
        google += f" Wir arbeiten in {ORTE[nr % len(ORTE)]}."
    satz = re.split(r"(?<=[.!?])\s", kern)[0]
    kurz = f"{kopf}{'' if kopf[-1] in '.?!' else '.'} {satz if len(satz) < 150 else ''}".strip()
    return {
        "instagram": f"{kopf}\n\n{insta}\n\n{e['hashtags']}",
        **{n: mit(n) for n in ("facebook", "linkedin", "threads")},
        "google": f"{kopf}{'' if kopf[-1] in '.?!' else '.'} {google}",
        "kurz": kurz if gruss else f"{kurz} {url(i, 'x')}",
    }


def main():
    start = dt.date.fromisoformat(sys.argv[1] if len(sys.argv) > 1 else "2026-12-25")
    held = P.holds(P.load_json(P.SETTINGS))
    alle = P.entries_of("tezgel")
    slides = {}
    for e in alle:
        if e["series"]:
            slides.setdefault(e["series"]["id"], []).append(e["id"])
    pool = {}
    for e in alle:
        ids = slides[e["series"]["id"]] if e["series"] else [e["id"]]
        if e["format"] == "3:4" and e["id"] == ids[0] and e["id"] not in RAUS and not any(x in held for x in ids):
            pool[e["id"]] = (e, ids)
    fest = {}
    for i, d in FEST.items():
        if i in pool:
            fest.setdefault(d, []).append(pool.pop(i))
    rest = [pool.pop(i) for i in ZUERST if i in pool]
    offen = list(pool.values())
    while offen:  # Kategorie wechseln, wo es geht
        letzte = {x[0]["category"] for x in rest[-3:]}
        k = next((n for n, x in enumerate(offen) if x[0]["category"] not in letzte), 0)
        rest.append(offen.pop(k))
    out, tag, nr = [], start, 0
    while rest or str(tag) in fest:
        heute = fest.pop(str(tag), [])
        while len(heute) < len(SLOTS) and rest:
            heute.append(rest.pop(0))
        for slot, (e, ids) in zip(SLOTS, heute):
            hh, mm = map(int, slot.split(":"))
            due = dt.datetime(tag.year, tag.month, tag.day, hh, mm, tzinfo=TZ)
            for x in ids:
                for sub in ("instagram-3x4", "facebook-linkedin-4x5"):
                    assert (P.ROOT / "Tezgel/bilder" / sub / f"{x}.jpg").exists(), x
            out.append({"id": e["id"], "titel": e["title"], "faellig": due.isoformat(), "bilder_instagram":
                        [f"{RAW}/instagram-3x4/{x}.jpg" for x in ids], "bilder_andere":
                        [f"{RAW}/facebook-linkedin-4x5/{x}.jpg" for x in ids], "google_button":
                        url(e["id"], "google"), "texte": texte(e, nr)})
            nr += 1
        tag += dt.timedelta(days=1)
    (P.POSTING / "buffer-tezgel.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md = ["# Tezgel: Buffer-Plan, 4 Posts pro Tag und Kanal", "",
          "Erzeugt mit `python3 tools/buffer_plan.py`. Was wirklich in Buffer liegt, steht nur in Buffer.", ""]
    letzter = None
    for o in out:
        d = dt.datetime.fromisoformat(o["faellig"])
        if d.date() != letzter:
            letzter = d.date()
            md += [f"## {P.WEEKDAYS[d.weekday()]} {d:%d.%m.%Y}", ""]
        md += [f"### {d:%H:%M} · {o['id']} {o['titel']}", "", f"![{o['titel']}](../Tezgel/bilder/instagram-3x4/{o['id']}.jpg)", ""]
        for n in ("instagram", "facebook", "google"):
            md += [f"**{n.capitalize()}**", "", o["texte"][n], ""]
    (P.POSTING / "buffer-tezgel.md").write_text("\n".join(md), encoding="utf-8")
    print(f"{len(out)} Posts, {out[0]['faellig'][:10]} bis {out[-1]['faellig'][:10]}")


if __name__ == "__main__":
    main()
