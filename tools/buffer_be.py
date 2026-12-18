#!/usr/bin/env python3
"""Bad & Energie: alle freigegebenen Posts bis zur Frist über Buffer auf Instagram (bad_u._energie_gmbh).

Verteilt die freigegebenen Feed-Posts (Einzelbilder und Karussells) gleichmäßig auf die Tage bis zur Frist
(buffer-bad-energie/einstellungen.json), dazu die Stories ohne Sticker. Der Takt passt sich bei jedem Aufruf an:
Was nicht rechtzeitig in Buffer lag, rückt nach, und die übrigen Posts verteilen sich neu auf die verbleibenden Tage.
Was schon in Buffer liegt (log.csv), behält seinen Termin.

Freigaben gelten wie beim Metricool-Weg: Posts mit Faktencheck (⚠️ in prompts.md), mit offener Frage in
offene-fragen.md oder unter „zurueckhalten“ in posting/einstellungen.json gehen erst raus, wenn ihre ID in
posting/geprueft.txt steht. Stories mit Sticker (Umfrage, Quiz, Link) gehen nicht automatisch: Sticker lassen sich
über Buffer nicht setzen.

Buffer gratis plant höchstens 10 Posts pro Kanal im Voraus. Deshalb füllt jeder Lauf nur bis zu diesem Limit auf,
Ablauf in buffer-bad-energie/ANLEITUNG.md.

Aufruf:
  python3 tools/buffer_be.py plan                 Plan neu bauen: plan.json und README.md
  python3 tools/buffer_be.py faellig --frei N     die nächsten N Aufträge für Buffer (JSON): Bild-Links für
                                                  upload_asset und Argumente für create_post
  python3 tools/buffer_be.py eintragen ZEILE ...  Ergebnis ins Log; ZEILE = post;status;buffer_id;bemerkung
                                                  (status: geplant, veroeffentlicht, fehler)
  python3 tools/buffer_be.py status               Überblick: eingeplant, offen, wartet, Takt
Optional bei allen Befehlen: --jetzt 2026-12-18T12:00 (Zeitpunkt für Tests).
"""

import argparse
import csv
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import posting as P  # noqa: E402

KEY = "bad-energie"
DIR = P.ROOT / "buffer-bad-energie"
SETTINGS = DIR / "einstellungen.json"
PLAN = DIR / "plan.json"
LOG = DIR / "log.csv"
README = DIR / "README.md"
LOG_FIELDS = ["zeit", "post", "art", "termin", "status", "buffer_id", "bemerkung"]
DONE = {"geplant", "veroeffentlicht"}
BUFFER_ID = re.compile(r"^[0-9a-f]{24}$")
CAPTION_MAX = 2200   # Instagram, in UTF-16-Einheiten (so zählt Buffer)
HASHTAG_MAX = 30
IMAGES_MAX = 10

# Uhrzeiten je nach Anzahl Feed-Posts pro Tag
ZEITEN = {
    "werktags": {1: ["18:00"], 2: ["12:00", "18:00"], 3: ["08:00", "13:00", "18:00"],
                 4: ["08:00", "12:00", "16:00", "19:00"], 5: ["07:30", "10:30", "13:30", "16:30", "19:00"],
                 6: ["07:30", "09:30", "12:00", "14:30", "17:00", "19:30"]},
    "wochenende": {1: ["11:00"], 2: ["11:00", "17:00"], 3: ["10:00", "14:00", "18:00"],
                   4: ["09:30", "12:30", "15:30", "18:30"], 5: ["09:00", "11:30", "14:00", "16:30", "19:00"],
                   6: ["09:00", "11:00", "13:00", "15:00", "17:00", "19:00"]},
}


def settings():
    return P.load_json(SETTINGS)


def now_of(s, text=None):
    tz = ZoneInfo(s["zeitzone"])
    if text:
        t = dt.datetime.fromisoformat(text)
        return t if t.tzinfo else t.replace(tzinfo=tz)
    return dt.datetime.now(tz)


def read_log():
    if not LOG.exists():
        return []
    with LOG.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter=";"))


def done_posts(log):
    """Posts, die in Buffer liegen: {post: letzte Zeile}."""
    last = {}
    for r in log:
        last[r["post"]] = r
    return {p: r for p, r in last.items() if r["status"] in DONE}


def errors(log):
    count = {}
    for r in log:
        if r["status"] == "fehler":
            count[r["post"]] = count.get(r["post"], 0) + 1
    return count


def utf16(text):
    return len(text.encode("utf-16-le")) // 2


# ---------------------------------------------------------------- Plan

def sorted_pools(s, today):
    """Feed-Posts und Stories nach Status: frei, wartet (mit Grund), gesperrt, abgelaufen, manuell (Sticker)."""
    held = P.holds(P.load_json(P.SETTINGS))
    feed, stories = P.posts_of(KEY)
    out = {"feed": [], "story": [], "wartet": [], "gesperrt": [], "abgelaufen": [], "manuell": []}
    for p in list(feed.values()) + list(stories.values()):
        waits = [i for i in p["ids"] if i in held]
        if p["sperre"]:
            out["gesperrt"].append({**p, "grund": p["sperre"]})
        elif waits:
            out["wartet"].append({**p, "grund": held[waits[0]][0]})
        elif p["fenster"] and P.window(p)[1] < today:
            out["abgelaufen"].append({**p, "grund": f"Zeitfenster bis {p['fenster'][1]}"})
        elif p["art"] == "story" and p["sticker"]:
            out["manuell"].append({**p, "grund": "Story mit Sticker: über Buffer nicht automatisch"})
        elif p["art"] == "story":
            if s.get("stories", "ohne_sticker") != "aus":
                out["story"].append(p)
        else:
            out["feed"].append(p)
    out["feed"] = P.rotate(sorted(out["feed"], key=lambda p: p["post"]))
    out["story"].sort(key=lambda p: p["post"])
    return out


def day_kind(s, d):
    return "wochenende" if d.weekday() >= 5 or d.isoformat() in s.get("feiertage", []) else "werktags"


def times_for(s, d, k, taken):
    """k Uhrzeiten für den Tag; für jeden schon belegten Termin fällt die nächstgelegene Vorlage weg."""
    tmpl = [dt.time.fromisoformat(t) for t in ZEITEN[day_kind(s, d)][k]]
    for t in taken:
        if tmpl:
            mins = lambda x: abs(x.hour * 60 + x.minute - t.hour * 60 - t.minute)  # noqa: E731
            tmpl.remove(min(tmpl, key=mins))
    return tmpl


def take(pool, when):
    """Saison-Post mit bald endendem Zeitfenster zuerst, sonst der nächste im Wechsel der Kategorien."""
    open_now = [p for p in pool if not p["fenster"] or P.window(p)[0] <= when]
    urgent = [p for p in open_now if p["fenster"] and (P.window(p)[1] - when).days < P.URGENT_DAYS]
    p = min(urgent, key=lambda p: P.window(p)[1]) if urgent else (open_now[0] if open_now else None)
    if p:
        pool.remove(p)
    return p


def build(s, now):
    tz = ZoneInfo(s["zeitzone"])
    margin = dt.timedelta(minutes=s.get("vorlauf_minuten", 20))
    today, frist = now.date(), P.day(s["frist"])
    pause = set(s.get("pause", []))
    log = read_log()
    done = done_posts(log)
    pools = sorted_pools(s, today)
    rows = []

    # Was in Buffer liegt, behält seinen Termin
    by_id = {p["post"]: p for k in ("feed", "story", "wartet", "abgelaufen", "manuell", "gesperrt") for p in pools[k]}
    for post, r in done.items():
        p = by_id.get(post, {"post": post, "art": r["art"], "ids": [post], "titel": "", "kategorie": ""})
        rows.append({"termin": r["termin"], "art": r["art"], "post": post, "ids": p["ids"], "titel": p["titel"],
                     "kategorie": p.get("kategorie", ""), "status": r["status"], "buffer_id": r["buffer_id"]})
    feed = [p for p in pools["feed"] if p["post"] not in done]
    stories = [p for p in pools["story"] if p["post"] not in done]
    for k in ("wartet", "abgelaufen", "manuell", "gesperrt"):
        pools[k] = [p for p in pools[k] if p["post"] not in done]

    # Takt: verbleibende Feed-Posts gleichmäßig auf die Tage bis zur Frist
    taken = {}
    for r in rows:
        t = dt.datetime.fromisoformat(r["termin"])
        if r["art"] != "story" and t > now:
            taken.setdefault(t.date(), []).append(t.time())
    days = []
    d = today
    while d <= frist:
        if d.isoformat() not in pause:
            days.append(d)
        d += dt.timedelta(days=1)
    future_taken = sum(len(v) for v in taken.values())
    k = max(1, min(s.get("max_pro_tag", 6), math.ceil((len(feed) + future_taken) / max(1, len(days)))))

    slots = []
    for d in days:
        for t in times_for(s, d, k, taken.get(d, [])):
            when = dt.datetime.combine(d, t, tzinfo=tz)
            if when > now + margin:
                slots.append(when)
    # Reicht es bis zur Frist nicht (Saison-Fenster, später freigegebene Posts): danach im ruhigeren Takt weiter
    d, after = frist + dt.timedelta(days=1), s.get("nach_frist_pro_tag", 1)
    while len(slots) < len(feed) and d < frist + dt.timedelta(days=180):
        if d.isoformat() not in pause:
            slots += [dt.datetime.combine(d, t, tzinfo=tz) for t in times_for(s, d, after, [])
                      if dt.datetime.combine(d, t, tzinfo=tz) > now + margin]
        d += dt.timedelta(days=1)

    pool = list(feed)
    for when in slots:
        for p in [p for p in pool if p["fenster"] and P.window(p)[1] < when.date()]:
            pool.remove(p)
            pools["abgelaufen"].append({**p, "grund": f"kein Termin im Zeitfenster bis {p['fenster'][1]}"})
        p = take(pool, when.date())
        if p:
            rows.append({"termin": when.isoformat(), "art": "feed", "post": p["post"], "ids": p["ids"],
                         "titel": p["titel"], "kategorie": p["kategorie"], "status": "offen", "buffer_id": ""})
        if not pool:
            break

    # Stories ohne Sticker: eine alle paar Tage zur Story-Zeit, ab dem ersten Tag mit freier Story-Zeit
    st = dt.time.fromisoformat(s.get("story_zeit", "12:15"))
    d = today
    for p in stories:
        while d.isoformat() in pause or dt.datetime.combine(d, st, tzinfo=tz) <= now + margin:
            d += dt.timedelta(days=1)
        rows.append({"termin": dt.datetime.combine(d, st, tzinfo=tz).isoformat(), "art": "story", "post": p["post"],
                     "ids": p["ids"], "titel": p["titel"], "kategorie": p["kategorie"], "status": "offen",
                     "buffer_id": ""})
        d += dt.timedelta(days=s.get("story_abstand_tage", 3))

    rows.sort(key=lambda r: r["termin"])
    slim = lambda ps: [{"post": p["post"], "art": p["art"], "titel": p["titel"], "grund": p["grund"]}  # noqa: E731
                       for p in sorted(ps, key=lambda p: p["post"])]
    return {"stand": now.isoformat(timespec="minutes"), "frist": s["frist"], "feed_pro_tag": k,
            "eintraege": rows, "nicht_untergebracht": [p["post"] for p in pool],
            "wartet": slim(pools["wartet"]), "manuell": slim(pools["manuell"]),
            "abgelaufen": slim(pools["abgelaufen"]), "gesperrt": slim(pools["gesperrt"])}


def write_plan(plan):
    PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rows = plan["eintraege"]
    count = lambda st: sum(1 for r in rows if r["status"] in st)  # noqa: E731
    last = max((r["termin"] for r in rows if r["art"] == "feed"), default="")
    lines = [
        "# Bad & Energie: Instagram über Buffer",
        "",
        "Alle freigegebenen Posts von Bad & Energie gehen über Buffer auf Instagram (`bad_u._energie_gmbh`), "
        f"verteilt bis zur Frist am {P.day(plan['frist']).strftime('%d.%m.%Y')}. Ablauf: [ANLEITUNG.md](ANLEITUNG.md), "
        "Werkzeug: [tools/buffer_be.py](../tools/buffer_be.py).",
        "",
        f"**Stand {plan['stand'][:16].replace('T', ' ')}:** {count({'geplant'})} in Buffer eingeplant, "
        f"{count({'veroeffentlicht'})} veröffentlicht, {count({'offen'})} noch anzulegen "
        f"(Takt: {plan['feed_pro_tag']} Feed-Posts pro Tag, letzter Termin {last[:16].replace('T', ' ')}). "
        f"{len(plan['wartet'])} Posts warten auf Freigabe, {len(plan['manuell'])} Stories mit Sticker gehen nur "
        "von Hand.",
        "",
        "Buffer gratis plant höchstens 10 Posts im Voraus. Jeder Lauf füllt bis zu diesem Limit auf.",
        "",
        "| Termin | Art | Post | Titel | Status |",
        "| --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        t = dt.datetime.fromisoformat(r["termin"])
        lines.append(f"| {P.WEEKDAYS[t.weekday()]} {t.strftime('%d.%m. %H:%M')} | {r['art']} | "
                     f"[{r['post']}](../Bad-und-Energie/prompts.md#{r['ids'][0].lower()}) | {P.md_cell(r['titel'])} | "
                     f"{r['status']} |")
    for key, head, note in (
            ("wartet", "Wartet auf Freigabe",
             "Erst klären, dann die ID in [posting/geprueft.txt](../posting/geprueft.txt) eintragen. Der nächste Lauf "
             "nimmt den Post dann in den Plan auf."),
            ("manuell", "Stories mit Sticker (nur von Hand)",
             "Umfrage, Quiz und Link-Sticker lassen sich über Buffer nicht setzen. In der Instagram-App posten: Bild "
             "aus `Bad-und-Energie/bilder/story-9x16/`, Sticker dazu, „KI-Info“ einschalten."),
            ("abgelaufen", "Zeitfenster vorbei", "Saisonale Posts, deren Zeitraum vorbei ist."),
            ("gesperrt", "Gesperrt", "")):
        if plan[key]:
            lines += ["", f"## {head}", ""] + ([note, ""] if note else [])
            lines += [f"- **{p['post']}** {p['titel']}: {p['grund'][:200]}" for p in plan[key]]
    if plan["nicht_untergebracht"]:
        lines += ["", "## Ohne Termin", "", ", ".join(plan["nicht_untergebracht"])]
    README.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- Aufträge

def request(s, r, entries):
    """Fertiger Auftrag: Bilder für upload_asset und Argumente für create_post (ohne assets)."""
    e = entries[r["ids"][0]]
    story = r["art"] == "story"
    sub = "story-9x16" if story else "instagram-3x4"
    uploads = []
    for i in r["ids"]:
        x = entries[i]
        alt = f"{x['title']}. Text im Bild: {x['headline']}" if x.get("headline") else x["title"]
        path = f"Bad-und-Energie/bilder/{sub}/{i}.jpg"
        if not (P.ROOT / path).exists():
            sys.exit(f"Fehler: Bild fehlt: {path}")
        uploads.append({"id": i, "url": s["bild_url"].format(pfad=path), "name": f"{i}.jpg", "alt": alt[:1000]})
    text = ""
    if not story:
        caption = (e["caption"] or e.get("headline") or e["title"]).strip()
        tags = (e["hashtags"] or "").split()
        text = caption + ("\n\n" + " ".join(tags) if tags else "")
    problems = []
    if utf16(text) > CAPTION_MAX:
        problems.append(f"Text zu lang ({utf16(text)} von {CAPTION_MAX} Zeichen)")
    if text.count("#") > HASHTAG_MAX:
        problems.append(f"zu viele Hashtags ({text.count('#')} von {HASHTAG_MAX})")
    if len(uploads) > IMAGES_MAX:
        problems.append(f"zu viele Bilder ({len(uploads)} von {IMAGES_MAX})")
    ig = {"type": "story" if story else "post", "shouldShareToFeed": not story,
          "isAiGenerated": bool(s.get("ki_kennzeichnung", True))}
    args = {"channelId": s["kanal"]["id"], "schedulingType": "automatic", "mode": "customScheduled",
            "dueAt": r["termin"], "metadata": {"instagram": ig}}
    if text:
        args["text"] = text
    return {"post": r["post"], "art": r["art"], "titel": r["titel"], "termin": r["termin"], "uploads": uploads,
            "create_post": args, "probleme": problems}


def cmd_faellig(s, now, n):
    plan = build(s, now)
    write_plan(plan)
    entries = {e["id"]: e for e in P.entries_of(KEY)}
    errs = errors(read_log())
    margin = dt.timedelta(minutes=s.get("vorlauf_minuten", 20))
    todo = [r for r in plan["eintraege"] if r["status"] == "offen"
            and dt.datetime.fromisoformat(r["termin"]) > now + margin and errs.get(r["post"], 0) < P.MAX_ERRORS]
    out = {"organisation": s["organisation"], "kanal": s["kanal"], "feed_pro_tag": plan["feed_pro_tag"],
           "offen_gesamt": len(todo), "auftraege": [request(s, r, entries) for r in todo[:max(0, n)]]}
    print(json.dumps(out, ensure_ascii=False, indent=1))


def cmd_eintragen(s, now, lines):
    if lines == ["-"]:
        lines = [x.strip() for x in sys.stdin if x.strip()]
    plan = P.load_json(PLAN) if PLAN.exists() else build(s, now)
    by_post = {r["post"]: r for r in plan["eintraege"]}
    new = not LOG.exists()
    with LOG.open("a", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter=";", lineterminator="\n")
        if new:
            w.writerow(LOG_FIELDS)
        for line in lines:
            parts = (line.split(";") + ["", "", "", ""])[:4]
            post, status, bid, note = (x.strip() for x in parts)
            if status not in DONE | {"fehler"}:
                sys.exit(f"Fehler: Status {status!r} unbekannt (geplant, veroeffentlicht, fehler)")
            if status in DONE and not BUFFER_ID.match(bid):
                sys.exit(f"Fehler: {bid!r} ist keine Buffer-ID")
            r = by_post.get(post)
            if not r:
                sys.exit(f"Fehler: {post} steht nicht im Plan")
            w.writerow([now.isoformat(timespec="seconds"), post, r["art"], r["termin"], status, bid, note])
            print(f"eingetragen: {post} {status} {bid}")
    write_plan(build(s, now))


def cmd_status(s, now):
    plan = build(s, now)
    write_plan(plan)
    rows = plan["eintraege"]
    c = {st: sum(1 for r in rows if r["status"] == st) for st in ("geplant", "veroeffentlicht", "offen")}
    queued = [r for r in rows if r["status"] == "geplant" and dt.datetime.fromisoformat(r["termin"]) > now]
    print(f"Takt: {plan['feed_pro_tag']} Feed-Posts pro Tag bis {plan['frist']}")
    print(f"In Buffer eingeplant (noch nicht fällig): {len(queued)} von {s.get('queue_limit', 10)} möglichen")
    print(f"Veröffentlicht laut Log: {c['veroeffentlicht']}, noch anzulegen: {c['offen']}")
    nxt = [r for r in rows if r["status"] == "offen"][:5]
    for r in nxt:
        print(f"  nächster: {r['termin'][:16]} {r['art']} {r['post']} {r['titel']}")
    print(f"Wartet auf Freigabe: {', '.join(p['post'] for p in plan['wartet']) or '-'}")
    print(f"Stories mit Sticker (von Hand): {', '.join(p['post'] for p in plan['manuell']) or '-'}")
    if plan["nicht_untergebracht"]:
        print(f"Ohne Termin: {', '.join(plan['nicht_untergebracht'])}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jetzt")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("plan")
    f = sub.add_parser("faellig")
    f.add_argument("--frei", type=int, default=10)
    e = sub.add_parser("eintragen")
    e.add_argument("zeilen", nargs="+")
    sub.add_parser("status")
    a = ap.parse_args()
    s = settings()
    now = now_of(s, a.jetzt)
    if a.cmd == "plan":
        plan = build(s, now)
        write_plan(plan)
        print(f"Plan: {len(plan['eintraege'])} Einträge, {plan['feed_pro_tag']} Feed-Posts pro Tag, "
              f"{len(plan['wartet'])} warten auf Freigabe")
    elif a.cmd == "faellig":
        cmd_faellig(s, now, a.frei)
    elif a.cmd == "eintragen":
        cmd_eintragen(s, now, a.zeilen)
    else:
        cmd_status(s, now)


if __name__ == "__main__":
    main()
