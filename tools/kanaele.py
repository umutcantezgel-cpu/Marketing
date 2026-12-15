#!/usr/bin/env python3
"""Coday auf X, der LinkedIn-Unternehmensseite und TikTok (zusätzlich zu den Karussells): alle freigegebenen Posts aus
dem Repo, verteilt auf feste Slots, eingeplant über Buffer (neues Konto, siehe kanaele/einstellungen.json).

Quelle sind die freigegebenen Coday-Posts der Posting-Aufgabe (Branch claude/social-media-posting-setup-b4ochg):
Bild-Posts und Karussells, Website-Showcase-Videos und Story-Bilder. "bauen" liest sie einmal mit dem Werkzeug jener
Aufgabe (tools/posting.py: Sperren, Freigaben, Zeitfenster, Texte pro Netzwerk) und schreibt kanaele/posts.json mit
fertigem Text, Medien und Metadaten pro Kanal. Für TikTok entstehen aus den 3:4-Bildern Bilder im Format 9:16
(kanaele/tiktok/). Instagram, Facebook und das LinkedIn-Profil bleiben bei der Posting-Aufgabe; dieses Werkzeug fasst
nur die drei Kanäle aus einstellungen.json an.

Plan: Jeder Kanal hat feste Uhrzeiten (werktags, Wochenende und Feiertage). Jeder Slot bekommt den nächsten Post der
Reihenfolge, der in seinem Zeitfenster liegt; endet ein Fenster in drei Tagen oder früher, geht der Post vor. Was im
Log als geplant oder veröffentlicht steht, behält seinen Slot; gescheiterte Posts kommen wieder in den Plan.

Aufruf:
  python3 tools/kanaele.py bauen --quelle DIR      posts.json und TikTok-Bilder aus einem Checkout des Posting-Branchs
  python3 tools/kanaele.py plan                    Plan neu rechnen: kanaele/plan.json und Tabelle in kanaele/README.md
  python3 tools/kanaele.py faellig [--stunden N]   Aufträge für die nächsten N Stunden (Standard 36), höchstens so viele,
                                                   wie Buffer pro Kanal geplant hält (10); fehlende Uploads stehen dabei
  python3 tools/kanaele.py asset 'URL;ID' ...      Asset-ID aus upload_asset merken ("-" liest Zeilen von stdin)
  python3 tools/kanaele.py abgleich DATEI          Antwort von list_posts (JSON oder Zeilen ID;KANAL;DUEAT;STATUS) mit dem
                                                   Log abgleichen: vorhandene Posts eintragen, veröffentlicht/gescheitert
  python3 tools/kanaele.py eintragen 'KANAL;POST;STATUS;BUFFER_ID;BEMERKUNG' ...   ("-" liest Zeilen von stdin)
  python3 tools/kanaele.py status                  Übersicht pro Kanal
"""

import argparse
import csv
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
K = ROOT / "kanaele"
POSTS = K / "posts.json"
PLAN = K / "plan.json"
LOG = K / "log.csv"
ASSETS = K / "assets.json"
SETTINGS = K / "einstellungen.json"
README = K / "README.md"
TT_LOG = ROOT / "tiktok" / "log.csv"
TT_DEF = ROOT / "tiktok" / "karussells.json"
TZ = ZoneInfo("Europe/Berlin")
BRANCH = "claude/amazing-goldberg-pf9v11"
TT_URL = f"https://raw.githubusercontent.com/umutcantezgel-cpu/Marketing/{BRANCH}/kanaele/tiktok/{{datei}}"
LOG_FIELDS = ["zeit", "kanal", "post", "datum", "status", "buffer_id", "bemerkung"]
DONE = {"geplant", "veroeffentlicht"}
FAILED = {"gescheitert", "fehler"}
MIN_VORLAUF = dt.timedelta(minutes=45)
URGENT_DAYS = 3
QUEUE_LIMIT = 10           # Buffer gratis: 10 geplante Posts pro Kanal
TIKTOK_RESERVE = 2         # Plätze in der TikTok-Warteschlange für die Karussells aus tools/tiktok.py
PLAN_DAYS = 60
LIMITS = {"linkedin": 3000, "twitter": 280, "tiktok": 2200}
CTA_SHOW = "Du willst auch eine Website, die Anfragen bringt? Ich prüfe deine Seite kostenlos."
TT_CTA = "Kostenloser Website-Check auf codayweb.de"

# TikTok-Texte für Story-Bilder, deren Story-Text auf einen Sticker zielt (Umfrage, Link, Quiz) oder fehlt.
# Nur Aussagen, die schon in freigegebenen Captions stehen; Fragen gehen in die Kommentare.
TT_STORY = {
    "CD-028": "Ich schaue mir deine Website persönlich an: PHP-Version, Updates, Ladezeit, Sichtbarkeit. Kostenlos und "
              "unverbindlich, auf codayweb.de.",
    "CD-077": "Dein Hoster meldet eine alte PHP-Version? Das Update übernehme ich. " + TT_CTA,
    "CD-078": "Ja oder nein? Schreib's in die Kommentare. Und wenn du es nicht weißt: " + TT_CTA,
    "CD-079": "Lädt deine Website auf dem Handy schnell genug? " + TT_CTA,
    "CD-080": "Ja oder nein? Schreib's in die Kommentare. Ob KI-Assistenten deinen Betrieb kennen, hängt auch davon ab, "
              "wie klar deine Website Leistungen, Ort und Kontakt beschreibt.",
    "CD-116": "Diese Woche oder keine Ahnung? Schreib's in die Kommentare. Ein aktuelles, getestetes Backup ist dein "
              "Plan B, wenn auf deiner Website etwas schiefgeht. " + TT_CTA,
    "CD-118": "Gastro, Handwerk, Praxis oder Handel? Schreib deine Branche in die Kommentare, dann gibt es mehr Tipps "
              "für deine Branche. " + TT_CTA,
    "CD-120": "Ja, Neustart oder läuft noch? Schreib's in die Kommentare. Wenn deine Website ein Update fürs neue Jahr "
              "braucht, schauen wir gemeinsam, ob Pflege reicht oder ein Neubau sinnvoll ist. " + TT_CTA,
    "CD-122": "Ich schaue mir deine Website persönlich an: PHP-Version, Updates, Ladezeit, Sichtbarkeit. Kostenlos und "
              "unverbindlich. " + TT_CTA,
}
# Story-Bilder, die auf TikTok nicht passen: Oktober-Lücke (veraltet), Fragen-Sticker mit Antwort-Versprechen.
TT_STORY_SKIP = {"CD-115": "Quiz zur Oktober-Lücke, veraltet", "CD-121": "Oktober-Lücke, Zeitfenster vorbei",
                 "CD-119": "verspricht Antworten in Stories"}


# ---------------------------------------------------------------- bauen

def _tags(text, n):
    return " ".join(list(dict.fromkeys(text.split()))[:n])


def _units(text):
    return len(text.encode("utf-16-le")) // 2


def _tiktok_text(text):
    text = re.sub(r"Link in Bio\.?", "codayweb.de", text)
    return text


def _tt_image(src, out):
    """3:4-Bild mittig auf eine 9:16-Fläche in Coday-Navy (oben Platz für die TikTok-Kopfzeile, unten für die
    Caption)."""
    from PIL import Image
    im = Image.new("RGB", (1080, 1920), (11, 18, 32))
    pic = Image.open(src).convert("RGB")
    pic = pic.resize((1080, int(pic.height * 1080 / pic.width)), Image.LANCZOS)
    im.paste(pic, (0, max(0, (1920 - pic.height) // 2 - 60)))
    im.save(out, "JPEG", quality=88, optimize=True, progressive=True)


def _interleave(groups):
    """Gewichtetes Reißverschlussverfahren: immer aus der Gruppe, die anteilig am wenigsten dran war."""
    groups = [list(g) for g in groups if g]
    total = [len(g) for g in groups]
    taken = [0] * len(groups)
    out = []
    while any(taken[i] < total[i] for i in range(len(groups))):
        i = min((i for i in range(len(groups)) if taken[i] < total[i]), key=lambda i: (taken[i] + 0.5) / total[i])
        out.append(groups[i][taken[i]])
        taken[i] += 1
    return out


def _rotate(items, key):
    """Kategorien abwechseln (größte zuerst), die Reihenfolge innerhalb einer Kategorie bleibt."""
    by = defaultdict(list)
    for it in items:
        by[key(it)].append(it)
    queues = sorted(by.values(), key=len, reverse=True)
    out = []
    while any(queues):
        for q in queues:
            if q:
                out.append(q.pop(0))
    return out


def build(source):
    src = Path(source).resolve()
    sys.path.insert(0, str(src / "tools"))
    import posting as P  # noqa: E402  (Werkzeug der Posting-Aufgabe, nur lesend)

    s = P.load_json(P.SETTINGS)
    cfg = dict(s["firmen"]["coday"])
    held = P.holds(s)
    entries = {e["id"]: e for e in P.entries_of("coday")}
    feed, stories = P.posts_of("coday")
    shows = P.showcase_posts("coday")
    today = dt.date.today().isoformat()
    used_tt = set(re.findall(r"CD-\d{3}", TT_DEF.read_text(encoding="utf-8")))
    out_dir = K / "tiktok"
    out_dir.mkdir(parents=True, exist_ok=True)
    link = cfg["link"]
    posts, skipped = {}, {}

    def ok(p):
        if p["sperre"]:
            return p["sperre"]
        if p["post"] in held or any(i in held for i in p["ids"]):
            return "wartet auf Freigabe"
        if p["fenster"] and p["fenster"][1] < today:
            return "Zeitfenster vorbei"
        return None

    def alt(i):
        e = entries[i]
        t = e["title"] + ("" if e["title"][-1:] in ".!?" else ".")
        return f"{t} Text im Bild: {e['headline']}" if e["headline"] else e["title"]

    # Bild-Posts und Karussells
    for pid, p in feed.items():
        why = ok(p)
        if why:
            skipped[pid] = why
            continue
        e = entries[p["ids"][0]]
        caption = (e["caption"] or e["headline"] or e["title"]).strip()
        tags = e["hashtags"] or ""
        head = (p["titel"] if p["typ"] == "karussell" and not e["headline"] else e["headline"] or e["title"]).strip()
        imgs = [{"art": "image", "url": P.image_url(s, "coday", i), "alt": alt(i)} for i in p["ids"]]
        li_body = P.with_link(caption, P.utm(link, "linkedin", pid))
        li_text = (li_body if caption.startswith(head.rstrip(":.!? ")) else f"{head}\n\n{li_body}")
        li_text += f"\n\n{_tags(tags, 4)}" if tags else ""
        x_text = P.short(e, P.utm(link, "x", pid), LIMITS["twitter"])
        post = {"id": pid, "typ": p["typ"], "kategorie": p["kategorie"], "fenster": p["fenster"], "titel": p["titel"],
                "kanaele": {
                    "linkedin": {"text": li_text, "medien": imgs},
                    "twitter": {"text": x_text, "medien": imgs[:4], "metadata": {"twitter": {"isAiGenerated": True}}},
                }}
        if not any(i in used_tt for i in p["ids"]):
            files = []
            for i in p["ids"]:
                name = f"{i}.jpg"
                _tt_image(src / "Coday" / "bilder" / "instagram-3x4" / name, out_dir / name)
                files.append({"art": "image", "url": TT_URL.format(datei=name), "alt": alt(i)})
            tt_text = _tiktok_text(caption)
            if "codayweb.de" not in tt_text:
                tt_text += f"\n\n{TT_CTA}"
            tt_text += f"\n\n{_tags(tags, 5)}" if tags else ""
            post["kanaele"]["tiktok"] = {"text": tt_text, "medien": files, "metadata": {"tiktok": {
                "title": head[:90], "isAiGenerated": True, "isBrandOrganic": True}}}
        posts[pid] = post

    # Website-Showcase: Video, Text aus der Case Study
    for pid, x in shows.items():
        if x["sperre"] or pid in held:
            skipped[pid] = x["sperre"] or "wartet auf Freigabe"
            continue
        d = x["daten"]
        t1, t2 = d["texte"][0], d["texte"][-1]
        tags = d["hashtags"]
        li_link = P.utm(d["case_study"], "linkedin", pid, "showcase")
        x_link = P.utm(d["case_study"], "x", pid, "showcase")
        li_text = f"{t1['zeile1']}\n\n{t1['text']}\n\n{CTA_SHOW}\n\n{li_link}\n\n{_tags(tags, 4)}"
        first = re.split(r"(?<=[.!?])\s+", t2["text"])[0]
        x_text = next(c for c in (f"{t1['zeile1']}\n\n{first}\n{x_link}", f"{t1['zeile1']}\n{x_link}", x_link)
                      if _units(c) <= LIMITS["twitter"])
        tt_text = f"{t2['zeile1']}\n\n{t2['text']}\n\n{CTA_SHOW[:-1]}: codayweb.de\n\n{_tags(tags, 5)}"
        vid = lambda f: {"art": "video", "url": P.showcase_url(s, d["medien"][f]), "alt": d["alt"]}  # noqa: E731
        posts[pid] = {"id": pid, "typ": "video", "kategorie": "Showcase", "website": d["website"],
                      "seite": d["seite"], "fenster": None, "titel": x["titel"], "kanaele": {
                          "linkedin": {"text": li_text, "medien": [vid("4x5")]},
                          "twitter": {"text": x_text, "medien": [vid("4x5")]},
                          "tiktok": {"text": tt_text, "medien": [vid("9x16")], "metadata": {"tiktok": {
                              "title": t2["zeile1"][:90], "isAiGenerated": False, "isBrandOrganic": True}}}}}

    # Story-Bilder (9:16) nur für TikTok
    for pid, p in stories.items():
        why = ok(p) or TT_STORY_SKIP.get(pid)
        if why:
            skipped[pid] = why
            continue
        e = entries[pid]
        text = TT_STORY.get(pid) or _tiktok_text((e["caption"] or "").strip())
        text = re.sub(r"Schreib „CHECK“ per DM\.?", TT_CTA + ".", text)
        if "codayweb.de" not in text:
            label = re.search(r"\s*\((?:KI-generiertes )?Symbolbild\)", text)
            text = (text[:label.start()] + f" {TT_CTA}." + text[label.start():]) if label else f"{text} {TT_CTA}."
        tags = e["hashtags"] or "#webdesign #website #wetzlar #mittelhessen #selbstständig"
        posts[pid] = {"id": pid, "typ": "story", "kategorie": e["category"], "fenster": p["fenster"],
                      "titel": e["title"], "kanaele": {"tiktok": {
                          "text": f"{text}\n\n{_tags(tags, 5)}",
                          "medien": [{"art": "image", "url": P.image_url(s, "coday", pid, True), "alt": alt(pid)}],
                          "metadata": {"tiktok": {"title": (e["headline"] or e["title"])[:90], "isAiGenerated": True,
                                                  "isBrandOrganic": True}}}}}

    # Reihenfolge pro Kanal
    images = _rotate([p for p in posts.values() if p["typ"] in ("bild", "karussell")], lambda p: p["kategorie"])
    page_rank = defaultdict(int)
    videos = []
    for pid in sorted(p for p in posts if posts[p]["typ"] == "video"):
        page_rank[posts[pid]["website"]] += 1
        videos.append((page_rank[posts[pid]["website"]], pid))
    videos = [posts[pid] for _, pid in sorted(videos)]
    story_list = [p for p in posts.values() if p["typ"] == "story"]
    order = {
        "linkedin": [p["id"] for p in _interleave([images, videos])],
        "twitter": [p["id"] for p in _interleave([images, videos])],
        "tiktok": [p["id"] for p in _interleave([videos, [p for p in images if "tiktok" in p["kanaele"]],
                                                 story_list])],
    }
    problems = []
    for p in posts.values():
        for k, c in p["kanaele"].items():
            if _units(c["text"]) > LIMITS[k]:
                problems.append(f"{p['id']} {k}: Text {_units(c['text'])} > {LIMITS[k]}")
            if k == "tiktok" and len(c["metadata"]["tiktok"]["title"]) > 90:
                problems.append(f"{p['id']} tiktok: Titel zu lang")
    if problems:
        sys.exit("Fehler:\n" + "\n".join(problems))
    POSTS.write_text(json.dumps({"stand": dt.datetime.now(TZ).isoformat(timespec="minutes"),
                                 "quelle": "posting-Branch, tools/posting.py", "reihenfolge": order,
                                 "posts": posts, "ausgelassen": skipped}, ensure_ascii=False, indent=1) + "\n",
                     encoding="utf-8")
    print(f"{len(posts)} Posts: " + ", ".join(f"{k} {len(v)}" for k, v in order.items()))
    print(f"ausgelassen: {len(skipped)}")


# ---------------------------------------------------------------- Plan

def load(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def settings():
    return load(SETTINGS)


def holidays():
    return set(load(TT_DEF, {}).get("feiertage", []))


def read_log(path=LOG):
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter=";"))


def state():
    out = {}
    for r in read_log():
        out[(r["kanal"], r["post"])] = r
    return out


def slots(cfg, channel, start):
    feiertage = holidays()
    times = cfg["kanaele"][channel]["zeiten"]
    for n in range(PLAN_DAYS):
        d = start.date() + dt.timedelta(days=n)
        kind = "wochenende" if d.weekday() >= 5 or d.isoformat() in feiertage else "werktags"
        for t in times[kind]:
            hh, mm = map(int, t.split(":"))
            when = dt.datetime.combine(d, dt.time(hh, mm), TZ)
            if when - start >= MIN_VORLAUF:
                yield when


def make_plan(now=None):
    now = now or dt.datetime.now(TZ)
    cfg, data, st = settings(), load(POSTS), state()
    plan = {}
    for channel in cfg["kanaele"]:
        fixed = {}
        for (k, pid), r in st.items():
            if k == channel and r["status"] in DONE:
                fixed[r["datum"]] = pid
        rows = [{"post": pid, "zeit": t, "status": st[(channel, pid)]["status"],
                 "buffer_id": st[(channel, pid)]["buffer_id"]} for t, pid in fixed.items()]
        done = set(fixed.values())
        pool = [pid for pid in data["reihenfolge"].get(channel, []) if pid not in done]
        missed = []
        for when in slots(cfg, channel, now):
            if not pool:
                break
            iso = when.isoformat(timespec="minutes")
            if iso in fixed:
                continue
            d = when.date().isoformat()
            win = {pid: data["posts"][pid]["fenster"] for pid in pool}
            for pid in [p for p in pool if win[p] and win[p][1] < d]:
                missed.append(pid)
                pool.remove(pid)
            eligible = [p for p in pool if not win.get(p) or win[p][0] <= d <= win[p][1]]
            if not eligible:
                continue
            urgent = [p for p in eligible if win.get(p) and
                      (dt.date.fromisoformat(win[p][1]) - when.date()).days <= URGENT_DAYS]
            pid = min(urgent, key=lambda p: win[p][1]) if urgent else eligible[0]
            pool.remove(pid)
            prev = st.get((channel, pid), {})
            rows.append({"post": pid, "zeit": iso, "status": prev.get("status", "offen"), "buffer_id": ""})
        rows.sort(key=lambda r: r["zeit"])
        plan[channel] = {"eintraege": rows, "nicht_eingeplant": pool, "verpasst": missed}
    return plan


def write_plan(plan=None):
    plan = plan or make_plan()
    data = load(POSTS)
    PLAN.write_text(json.dumps({"stand": dt.datetime.now(TZ).isoformat(timespec="minutes"), "kanaele": plan},
                               ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if README.exists():
        lines = ["", "| Kanal | Posts | erster Termin | letzter Termin | eingeplant oder veröffentlicht |",
                 "| --- | --- | --- | --- | --- |"]
        for k, p in plan.items():
            rows = p["eintraege"]
            n_done = sum(r["status"] in DONE for r in rows)
            if rows:
                lines.append(f"| {k} | {len(rows)} | {rows[0]['zeit'][:16].replace('T', ' ')} | "
                             f"{rows[-1]['zeit'][:16].replace('T', ' ')} | {n_done} |")
        lines += ["", "| Termin | Kanal | Post | Titel | Status |", "| --- | --- | --- | --- | --- |"]
        for k, p in plan.items():
            for r in p["eintraege"]:
                lines.append(f"| {r['zeit'][:16].replace('T', ' ')} | {k} | {r['post']} | "
                             f"{data['posts'][r['post']]['titel'].replace('|', '/')} | {r['status']} |")
        text = README.read_text(encoding="utf-8").split("<!-- plan -->")[0].rstrip()
        README.write_text(text + "\n\n<!-- plan -->\n" + "\n".join(lines) + "\n", encoding="utf-8")
    return plan


# ---------------------------------------------------------------- Aufträge

def queued(channel_id, now):
    """Wie viele Posts dieser Kanal laut Log noch in Buffer geplant hält (TikTok: auch die Karussells)."""
    cfg = settings()
    n = 0
    for (k, _), r in state().items():
        if cfg["kanaele"][k]["id"] == channel_id and r["status"] == "geplant" and \
                dt.datetime.fromisoformat(r["datum"]) > now:
            n += 1
    if channel_id == cfg["kanaele"].get("tiktok", {}).get("id"):
        tt = {}
        for r in read_log(TT_LOG):
            tt[r["id"]] = r
        for r in tt.values():
            if r["status"] == "geplant" and dt.date.fromisoformat(r["datum"]) >= now.date():
                n += 1
    return n


def jobs(hours, now=None):
    now = now or dt.datetime.now(TZ)
    cfg, data, cache = settings(), load(POSTS), load(ASSETS, {})
    plan = write_plan(make_plan(now))
    out = []
    for channel, p in plan.items():
        cid = cfg["kanaele"][channel]["id"]
        room = QUEUE_LIMIT - queued(cid, now) - (TIKTOK_RESERVE if channel == "tiktok" else 0)
        for r in p["eintraege"]:
            if r["status"] in DONE:
                continue
            when = dt.datetime.fromisoformat(r["zeit"])
            if when - now > dt.timedelta(hours=hours) or room <= 0:
                continue
            room -= 1
            c = data["posts"][r["post"]]["kanaele"][channel]
            assets, missing = [], []
            for m in c["medien"]:
                aid = cache.get(m["url"])
                if not aid:
                    missing.append({"organizationId": cfg["buffer_organisation"], "url": m["url"],
                                    "name": m["url"].rsplit("/", 1)[-1]})
                elif m["art"] == "image":
                    assets.append({"image": {"id": aid, "metadata": {"altText": m["alt"]}}})
                else:
                    assets.append({"video": {"id": aid, "metadata": {"thumbnailOffset": 0}}})
            args = {"channelId": cid, "schedulingType": "automatic", "mode": "customScheduled",
                    "dueAt": when.isoformat(timespec="seconds"), "text": c["text"]}
            if c.get("metadata"):
                args["metadata"] = c["metadata"]
            job = {"kanal": channel, "post": r["post"], "zeit": r["zeit"],
                   "zeit_utc": when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
            if missing:
                job["upload_asset"] = missing
            else:
                args["assets"] = assets
                job["create_post"] = args
            out.append(job)
    return out


def remember_assets(lines):
    cache = load(ASSETS, {})
    for line in lines:
        line = line.strip()
        if not line:
            continue
        url, aid = (line.rsplit(";", 1) + [""])[:2]
        if not re.fullmatch(r"[0-9a-f]{24}", aid.strip()):
            sys.exit(f"keine Asset-ID: {line}")
        cache[url.strip()] = aid.strip()
    ASSETS.write_text(json.dumps(cache, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(cache)} Assets gemerkt")


def add_log(lines):
    plan = make_plan()
    when = {(k, r["post"]): r["zeit"] for k, p in plan.items() for r in p["eintraege"]}
    cfg = settings()
    new = not LOG.exists()
    with LOG.open("a", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter=";")
        if new:
            w.writerow(LOG_FIELDS)
        for line in lines:
            line = line.strip()
            if not line:
                continue
            k, pid, status, bid, note = (line.split(";") + ["", "", "", ""])[:5]
            if k not in cfg["kanaele"] or (k, pid) not in when:
                sys.exit(f"nicht im Plan: {k} {pid}")
            if status not in DONE | FAILED:
                sys.exit(f"unbekannter Status: {status}")
            w.writerow([dt.datetime.now(TZ).isoformat(timespec="seconds"), k, pid, when[(k, pid)], status, bid, note])
            print(f"eingetragen: {k} {pid} {status}")
    write_plan()


def reconcile(source):
    """list_posts mit dem Log abgleichen. Vorhandene, nicht eingetragene Posts (gleicher Kanal und Termin) werden
    eingetragen; gesendete werden veroeffentlicht, Fehler gescheitert."""
    cfg, st = settings(), state()
    by_id = {c["id"]: k for k, c in cfg["kanaele"].items()}
    rows = []
    source = source.strip()
    if source.startswith(("{", "[")):
        data = json.loads(source)
        items = data if isinstance(data, list) else data.get("posts") or data.get("edges") or data.get("data") or []
        for it in items:
            it = it.get("node", it)
            rows.append((it.get("id"), it.get("channelId") or (it.get("channel") or {}).get("id"),
                         it.get("dueAt"), it.get("status"), (it.get("error") or "")))
    else:
        for line in source.splitlines():
            parts = (line.split(";") + ["", "", "", "", ""])[:5]
            if parts[0]:
                rows.append(tuple(parts))
    plan = make_plan()
    slot = {}
    for k, p in plan.items():
        for r in p["eintraege"]:
            t = dt.datetime.fromisoformat(r["zeit"]).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
            slot[(k, t)] = r["post"]
    out = []
    for bid, cid, due, status, err in rows:
        k = by_id.get(cid)
        if not k or not due:
            continue
        t = due[:16]
        known = [pid for (kk, pid), r in st.items() if kk == k and r["buffer_id"] == bid]
        pid = known[0] if known else slot.get((k, t))
        if not pid:
            continue
        cur = st.get((k, pid), {}).get("status")
        new = {"scheduled": "geplant", "sending": "geplant", "sent": "veroeffentlicht",
               "error": "gescheitert"}.get(status)
        if new and new != cur:
            out.append(f"{k};{pid};{new};{bid};{str(err)[:80] if new == 'gescheitert' else 'abgleich'}")
    if out:
        add_log(out)
    else:
        print("nichts abzugleichen")


def status():
    plan = make_plan()
    for k, p in plan.items():
        rows = p["eintraege"]
        done = [r for r in rows if r["status"] in DONE]
        last = rows[-1]["zeit"][:16].replace("T", " ") if rows else "-"
        print(f"{k}: {len(done)} von {len(rows)} eingeplant oder veröffentlicht, letzter Termin {last}"
              + (f", nicht eingeplant {len(p['nicht_eingeplant'])}" if p["nicht_eingeplant"] else "")
              + (f", verpasst {p['verpasst']}" if p["verpasst"] else ""))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bauen")
    b.add_argument("--quelle", required=True)
    sub.add_parser("plan")
    f = sub.add_parser("faellig")
    f.add_argument("--stunden", type=int, default=36)
    a_ = sub.add_parser("asset")
    a_.add_argument("zeilen", nargs="+")
    g = sub.add_parser("abgleich")
    g.add_argument("datei")
    e = sub.add_parser("eintragen")
    e.add_argument("zeilen", nargs="+")
    sub.add_parser("status")
    a = ap.parse_args()
    if a.cmd == "bauen":
        build(a.quelle)
        write_plan()
    elif a.cmd == "plan":
        write_plan()
        status()
    elif a.cmd == "faellig":
        js = jobs(a.stunden)
        print(json.dumps({"organizationId": settings()["buffer_organisation"],
                          "uploads_offen": sum(len(j.get("upload_asset", [])) for j in js),
                          "auftraege": js}, ensure_ascii=False, indent=1))
    elif a.cmd == "asset":
        remember_assets(sys.stdin.read().splitlines() if a.zeilen == ["-"] else a.zeilen)
    elif a.cmd == "abgleich":
        reconcile(sys.stdin.read() if a.datei == "-" else Path(a.datei).read_text(encoding="utf-8"))
    elif a.cmd == "eintragen":
        add_log(sys.stdin.read().splitlines() if a.zeilen == ["-"] else a.zeilen)
    elif a.cmd == "status":
        status()


if __name__ == "__main__":
    main()
