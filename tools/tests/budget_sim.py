"""Simuliert die täglichen Läufe gegen ein nachgebautes Buffer (Standard) oder Metricool (alter Weg mit Monatslimit).

Aufruf: python3 budget_sim.py SIM_DIR ERSTER_TAG LETZTER_TAG [Optionen]
  SIM_DIR       schlanke Kopie des Repos (wird verändert, siehe lean_copy.py); log.csv darin ist der Ausgangsstand

Buffer (--weg buffer, Standard): Lauf um 6:30 (--spaet TAG:HH:MM verschiebt ihn). Buffer veröffentlicht alles, was
fällig ist; Metricool veröffentlicht die Posts, die laut Log noch dort liegen (CD-100). Dann wie ANLEITUNG: get_account,
list_channels, kontrolle → list_posts → auswerten → eintragen, plan, faellig, je Datum list_posts → auswerten --datum →
eintragen, create_post → eintragen (höchstens drei Daten). Geprüft wird: nie doppelt angelegt, nie derselbe Post zweimal
auf einem Netzwerk außer als Wiederholung (Bild-Posts frühestens nach 90, Showcase nach 42 Tagen), Posts aus Metricool nie
über Buffer, Saison-Fenster, Slots pro Tag und Kanal, Showcase-Regeln, Warteschlangen-Limit, API-Kontingent.
  --aus TAG ...           an diesem Tag läuft die Aufgabe nicht
  --absturz TAG:N ...     an diesem Tag bricht der Lauf nach dem N-ten angelegten Post ab, bevor er eingetragen ist
  --spaet TAG:HH:MM ...   an diesem Tag kommt der Lauf erst um HH:MM
  --kanal-limit N         geplante Posts pro Kanal (Standard 10, Buffer gratis)
  --org-limit N           geplante Posts für die ganze Organisation (Standard aus; 10 testet den ungünstigen Fall)
  --api-limit N           Anfragen pro 30 Tage (Standard 3000)
  --netzausfall NETZ:VON:BIS  Buffer meldet in dem Zeitraum für dieses Netzwerk einen Fehler beim Veröffentlichen
  --kanaele NETZ ...      verbundene Netzwerke (Standard: buffer_kanaele aus den Einstellungen)
  --showcase N:M          N Websites mit je M Showcase-Posts anlegen (freigegeben, Aufnahme am ersten Tag)
  --sperre SLUG:TAG       ab diesem Tag ist die Website gesperrt (Referenz entfernt)
  --ohne-metricool        Metricool nicht erreichbar (wie in dieser Sitzung): Kontrolle der Metricool-Posts fällt aus
Ausgabe: JSON mit "probleme" (muss leer sein) und Kennzahlen.

Metricool (--weg metricool): der alte Simulator mit Monatslimit (Optionen --aus, --absturz, --limit, --loeschen,
--eigene, --nichts, --netzausfall); stellt Coday in der Kopie dafür auf den alten Metricool-Weg zurück.
"""
import argparse
import contextlib
import datetime as dt
import io
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

ap = argparse.ArgumentParser()
ap.add_argument("sim")
ap.add_argument("first")
ap.add_argument("last")
ap.add_argument("--weg", choices=["buffer", "metricool"], default="buffer")
ap.add_argument("--aus", nargs="*", default=[])
ap.add_argument("--absturz", nargs="*", default=[])
ap.add_argument("--spaet", nargs="*", default=[])
ap.add_argument("--kanal-limit", type=int, default=10)
ap.add_argument("--org-limit", type=int, default=0)
ap.add_argument("--api-limit", type=int, default=3000)
ap.add_argument("--kanaele", nargs="*")
ap.add_argument("--showcase")
ap.add_argument("--sperre", nargs="*", default=[])
ap.add_argument("--ohne-metricool", action="store_true")
ap.add_argument("--limit", type=int, default=20)
ap.add_argument("--loeschen", nargs="*", default=[], help="TAG: Nutzer löscht alle noch nicht veröffentlichten Posts")
ap.add_argument("--eigene", nargs="*", default=[], help="JJJJ-MM:N eigene Veröffentlichungen am Monatsanfang")
ap.add_argument("--nichts", nargs="*", default=[], help="TAG: Lauf mit Kontrolle und Plan, legt aber nichts an")
ap.add_argument("--netzausfall", nargs="*", default=[], help="NETZ:VON:BIS Netzwerk scheitert in dem Zeitraum")
a = ap.parse_args()
SIM = Path(a.sim)
SETTINGS = SIM / "posting" / "einstellungen.json"
if a.weg == "metricool":  # Coday wie vor dem Umbau: Metricool, 20 Veröffentlichungen pro Monat, ohne Stories
    cfgs = json.loads(SETTINGS.read_text(encoding="utf-8"))
    c = cfgs["firmen"]["coday"]
    for k in ("weg", "buffer_kanaele", "feed_pro_tag", "feed_zeiten", "showcase_slot", "vorlauf_tage",
              "wiederholung_tage", "nicht_wiederholen"):
        c.pop(k, None)
    c.update(netzwerke=["instagram", "facebook", "gmb"], max_pro_monat=20, stories="aus")
    SETTINGS.write_text(json.dumps(cfgs, ensure_ascii=False, indent=1), encoding="utf-8")
sys.path.insert(0, f"{a.sim}/tools")
import posting as P  # noqa: E402

first, last = dt.date.fromisoformat(a.first), dt.date.fromisoformat(a.last)
skip = {dt.date.fromisoformat(x) for x in a.aus}
crash = {dt.date.fromisoformat(x.split(":")[0]): int(x.split(":")[1]) for x in a.absturz}
outage = [(x.split(":")[0], dt.date.fromisoformat(x.split(":")[1]), dt.date.fromisoformat(x.split(":")[2]))
          for x in a.netzausfall]


def quiet(fn, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        fn(*args)
    return out.getvalue()


# ================================================================ Metricool (alter Weg)

def run_metricool():
    wipe = {dt.date.fromisoformat(x) for x in a.loeschen}
    idle = {dt.date.fromisoformat(x) for x in a.nichts}
    own = {x.split(":")[0]: int(x.split(":")[1]) for x in a.eigene}
    s = P.load_json(P.SETTINGS)
    tz = P.ZoneInfo(s["zeitzone"])
    connected = {"instagram", "facebook", "gmb"}
    mc, published = {}, Counter()
    for k, r in P.state(P.read_log()).items():
        if r["status"] in P.DONE and r["metricool_id"]:
            mc[r["metricool_id"]] = {"key": k, "network": k.split("|")[4], "when": None, "date": P.day(r["datum"]),
                                     "status": "PENDING", "sim": False}
    for i, p in sorted(mc.items(), key=lambda kv: kv[1]["date"]):
        if p["date"] <= dt.date(2026, 11, 7):
            p["status"] = "PUBLISHED"
            published[p["date"].strftime("%Y-%m")] += 1
    next_id = [900000000]

    def publish_until(today):
        for i, p in sorted(mc.items(), key=lambda kv: (kv[1]["date"], kv[0])):
            if p["status"] == "PENDING" and p["date"] < today:
                m = p["date"].strftime("%Y-%m")
                if m in own:
                    published[m] += own.pop(m)
                if any(net == p["network"] and lo <= p["date"] <= hi for net, lo, hi in outage):
                    p["status"], p["msg"] = "ERROR", "Facebook token expired"
                elif published[m] < a.limit:
                    p["status"] = "PUBLISHED"
                    published[m] += 1
                else:
                    p["status"], p["msg"] = "ERROR", "You have reached your Metricool account limit."

    problems, created_twice, mislabel, orphans_found, runs, today = [], [], [], [], 0, first
    while today <= last:
        publish_until(today)
        if today in wipe:
            for i in [i for i, m in mc.items() if m["status"] == "PENDING"]:
                del mc[i]
        if today in skip:
            today += dt.timedelta(days=1)
            continue
        runs += 1
        k = json.loads(quiet(P.cmd_kontrolle, s, today))
        lines = []
        for p in k["posts"]:
            m = mc.get(p["metricool_id"])
            if not m:
                lines.append(f"{p['schluessel']};fehlt;{p['metricool_id']};in Metricool nicht gefunden")
            elif m["status"] == "PUBLISHED":
                lines.append(f"{p['schluessel']};veroeffentlicht;{p['metricool_id']};")
            elif m["status"] == "ERROR":
                lines.append(f"{p['schluessel']};gescheitert;{p['metricool_id']};{m['msg']}")
        for o in k["verwaist"]:
            when = dt.datetime.combine(P.day(o["datum"]), dt.time.fromisoformat(o["uhrzeit"]), tzinfo=tz)
            same = [i for i, m in mc.items() if m["network"] == o["netzwerk"] and m["when"] == when]
            if same:
                if mc[same[0]]["key"] != o["schluessel"]:
                    mislabel.append((str(today), o["schluessel"], mc[same[0]]["key"]))
                lines.append(f"{o['schluessel']};{o['status_bei_fund']};{same[0]};")
                orphans_found.append((str(today), o["schluessel"]))
        if lines:
            quiet(P.cmd_eintragen, s, lines)
        quiet(P.cmd_plan, s, today)
        reqs = [r for r in P.due(s, today)[0] if r["netzwerk"] in connected and r["blogId"]] if today not in idle else []
        dates = sorted({r["datum"] for r in reqs})[:3]
        n_created, stop = 0, False
        for d in dates:
            if stop:
                break
            for r in P.due(s, today, P.day(d))[0]:
                if r["netzwerk"] not in connected or not r["blogId"]:
                    continue
                when = dt.datetime.fromisoformat(r["date"])
                same = [i for i, m in mc.items() if m["network"] == r["netzwerk"] and m["when"] == when]
                if same:
                    if mc[same[0]]["key"] != r["schluessel"]:
                        mislabel.append((str(today), r["schluessel"], mc[same[0]]["key"]))
                    quiet(P.cmd_eintragen, s, [f"{r['schluessel']};{r['status_bei_erfolg']};{same[0]};"])
                    continue
                next_id[0] += 1
                mid = str(next_id[0])
                if any(m["key"] == r["schluessel"] and m["status"] in ("PENDING", "PUBLISHED") for m in mc.values()):
                    created_twice.append((str(today), r["schluessel"]))
                mc[mid] = {"key": r["schluessel"], "network": r["netzwerk"], "when": when, "date": P.day(r["datum"]),
                           "status": "PENDING", "sim": True}
                n_created += 1
                if crash.get(today) == n_created:
                    stop = True
                    break
                quiet(P.cmd_eintragen, s, [f"{r['schluessel']};{r['status_bei_erfolg']};{mid};"])
        today += dt.timedelta(days=1)
    publish_until(last + dt.timedelta(days=1))
    feed, stories = P.posts_of("coday")
    pub = [m for m in mc.values() if m["status"] == "PUBLISHED" and m["key"].startswith("coday|")]
    sim_err = [m for m in mc.values() if m["sim"] and m["status"] == "ERROR" and "limit" in m.get("msg", "")]
    if sim_err:
        problems.append(f"von der Simulation angelegt und am Limit gescheitert: {len(sim_err)}, z. B. "
                        f"{[(str(m['date']), m['key']) for m in sim_err[:4]]}")
    dups = [k for k, c in Counter((m["key"].split("|")[2], m["network"]) for m in pub).items() if c > 1]
    if dups:
        problems.append(f"derselbe Post zweimal veröffentlicht: {dups[:6]}")
    if created_twice:
        problems.append(f"doppelt angelegt: {created_twice[:6]}")
    if mislabel:
        problems.append(f"Duplikat-Prüfung hat einen anderen Post erwischt: {mislabel[:4]}")
    if any(c > a.limit for c in published.values()):
        problems.append(f"Limit überschritten: {dict(published)}")
    if [m for m in mc.values() if m["sim"] and "|story|" in m["key"]]:
        problems.append("Stories angelegt")
    days = sorted({m["date"] for m in mc.values() if m["sim"]})
    by_month = defaultdict(list)
    for d in days:
        by_month[d.strftime("%Y-%m")].append(d.day)
    season = season_check(feed, [(m["key"].split("|")[2], m["date"]) for m in pub])
    outside = [k for k, v in season.items() if v[2] == "AUSSERHALB"]
    if outside:
        problems.append(f"Saison-Post außerhalb des Fensters: {outside}")
    st = P.state(P.read_log())
    stuck = [k for k, r in st.items() if r["status"] in P.CHECKABLE and r["datum"] < str(last - dt.timedelta(days=1))]
    if stuck:
        problems.append(f"Kontrolle ohne Ergebnis: {stuck[:4]}")
    return {"laeufe": runs, "verwaist_gefunden": orphans_found, "veroeffentlicht_pro_monat": dict(sorted(published.items())),
            "posting_tage": dict(by_month), "saison": season, "probleme": problems}


def season_check(feed, sent):
    out = {}
    for pid, p in feed.items():
        if p["fenster"] and not p["sperre"]:
            got = sorted({d for post, d in sent if post == pid})
            lo, hi = P.window(p)
            out[pid] = (f"{lo}..{hi}", [str(d) for d in got],
                        "ok" if got and all(lo <= d <= hi for d in got) else ("verpasst" if not got else "AUSSERHALB"))
    return out


# ================================================================ Buffer

def make_showcase(spec):
    """N Websites mit je M Posts als posts.json und quellen.json in der Kopie, alle freigegeben."""
    n, m = (int(x) for x in spec.split(":"))
    folder = SIM / "Coday" / "showcase"
    folder.mkdir(parents=True, exist_ok=True)
    sites, posts, k = [], [], 0
    for i in range(n):
        slug = f"site{i + 1:02d}"
        sites.append({"slug": slug, "kunde": f"Kunde {i + 1}", "domain": f"{slug}.de", "gesperrt": None})
        for j in range(m):
            k += 1
            pid = f"CD-W{k:03d}"
            posts.append({"id": pid, "website": slug, "kunde": f"Kunde {i + 1}", "domain": f"{slug}.de",
                          "seite": "Startseite" if j == 0 else f"Seite {j}", "url": f"https://{slug}.de/",
                          "case_study": f"https://www.codayweb.de/de/work/{slug}", "aufnahme": a.first,
                          "medien": {"9x16": f"{pid}-9x16.mp4", "4x5": f"{pid}-4x5.mp4", "bild": f"{pid}-4x5.jpg"},
                          "texte": [{"zeile1": f"Neue Website für Kunde {i + 1} aus Wetzlar", "text": f"Text A {pid}."},
                                    {"zeile1": f"Kunde {i + 1}: Seite {j}", "text": f"Text B {pid}."}],
                          "hashtags": "#webdesign #websiteerstellen #wetzlar", "alt": "Website im Browserfenster"})
    (folder / "quellen.json").write_text(json.dumps({"websites": sites}, ensure_ascii=False), encoding="utf-8")
    (folder / "posts.json").write_text(json.dumps({"posts": posts}, ensure_ascii=False), encoding="utf-8")
    checked = SIM / "posting" / "geprueft.txt"
    checked.write_text(checked.read_text(encoding="utf-8") + "\n" + "\n".join(p["id"] for p in posts) + "\n",
                       encoding="utf-8")


def set_block(slug):
    path = SIM / "Coday" / "showcase" / "quellen.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for w in data["websites"]:
        if w["slug"] == slug:
            w["gesperrt"] = "Referenz nicht mehr auf /de/work (Simulation)"
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def renew(ids, today):
    path = SIM / "Coday" / "showcase" / "posts.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for x in data["posts"]:
        if x["id"] in ids:
            x["aufnahme"] = today.isoformat()
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def run_buffer():
    if a.showcase:
        make_showcase(a.showcase)
    blocks = {dt.date.fromisoformat(x.split(":")[1]): x.split(":")[0] for x in a.sperre}
    late = {dt.date.fromisoformat(x.split(":")[0]): x.split(":", 1)[1] for x in a.spaet}
    s = P.load_json(P.SETTINGS)
    tz, utc = P.ZoneInfo(s["zeitzone"]), dt.timezone.utc
    cfg = s["firmen"]["coday"]
    if a.kanaele is not None:
        cfg["buffer_kanaele"] = {n: f"{i + 1:024x}" for i, n in enumerate(a.kanaele)}
        P.SETTINGS.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    net_of = {v: k for k, v in cfg["buffer_kanaele"].items()}
    n_slots = cfg["feed_pro_tag"]
    rnd = random.Random(7)
    buf = {}           # id -> {"key", "kanal", "when" (UTC), "status", "text", "error"}
    mc = {}            # Metricool-Posts aus dem Log (Übergang)
    for k, r in P.state(P.read_log()).items():
        if r["status"] in P.CHECKABLE and (r["metricool_id"] or "").isdigit():
            mc[r["metricool_id"]] = {"key": k, "date": P.day(r["datum"]), "status": "PENDING"}
    api = Counter()    # Tag -> Anfragen
    problems, created_twice, mislabel, limit_errors, logged_errors = [], [], [], [], []
    queue_peak, warnings, skipped_api, runs = Counter(), {}, [], 0
    blocked_sites = {}

    def call(today, n=1):
        """Eine Buffer-Anfrage; False, wenn ein Fenster weniger als 10 übrig hat (dann heute nichts mehr)."""
        window = sum(v for d, v in api.items() if today - dt.timedelta(days=29) <= d <= today)
        if a.api_limit - window - n < 10 or 600 - api[today] - n < 10:
            return False
        api[today] += n
        return True

    def publish(until):
        for i, b in sorted(buf.items(), key=lambda kv: kv[1]["when"]):
            if b["status"] == "scheduled" and b["when"] <= until:
                net, d = net_of.get(b["kanal"]), b["when"].astimezone(tz).date()
                if any(net == n and lo <= d <= hi for n, lo, hi in outage):
                    b["status"], b["error"] = "error", "Channel token expired"
                else:
                    b["status"] = "sent"
        for m in mc.values():
            if m["status"] == "PENDING" and dt.datetime.combine(m["date"], dt.time(7, 30), tzinfo=tz) <= until:
                m["status"] = "PUBLISHED"

    def nodes(channel_ids, start, end, statuses):
        lo, hi = dt.datetime.fromisoformat(start), dt.datetime.fromisoformat(end)
        return [{"id": i, "channelId": b["kanal"], "dueAt": b["when"].strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                 "status": b["status"], "error": {"message": b["error"]} if b.get("error") else None, "text": b["text"]}
                for i, b in buf.items() if b["kanal"] in channel_ids and lo <= b["when"] <= hi and b["status"] in statuses]

    def auswerten(today, now, found, datum=None):
        path = SIM / "antwort.json"
        path.write_text(json.dumps({"edges": [{"node": x} for x in found], "pageInfo": {"hasNextPage": False}},
                                   ensure_ascii=False), encoding="utf-8")
        try:
            return json.loads(quiet(P.cmd_auswerten, s, today, SimpleNamespace(datei=str(path), datum=datum), now))
        except SystemExit as err:
            return {"eintragen": [], "anlegen": [], "melden": [f"abgebrochen: {err}"]}

    today = first
    while today <= last:
        run_time = dt.datetime.combine(today, dt.time.fromisoformat(late.get(today, "06:30")), tzinfo=tz)
        publish(run_time.astimezone(utc))
        if today in blocks:
            set_block(blocks[today])
            blocked_sites[blocks[today]] = today
        if today in skip:
            today += dt.timedelta(days=1)
            continue
        runs += 1
        if not call(today, 2):  # get_account, list_channels
            skipped_api.append(str(today))
            today += dt.timedelta(days=1)
            continue
        # Kontrolle
        k = P.control_data(s, today)
        lines = []
        for q in k["buffer_list_posts"]:
            if not call(today):
                break
            res = auswerten(today, run_time, nodes(q["argumente"]["channelIds"], q["argumente"]["dueAt"]["start"], q["argumente"]["dueAt"]["end"], q["argumente"]["status"]))
            lines += res["eintragen"]
        if not a.ohne_metricool:
            for p in k["posts"]:
                m = mc.get(p["metricool_id"])
                if p["weg"] == "metricool" and m and m["status"] == "PUBLISHED":
                    lines.append(f"{p['schluessel']};veroeffentlicht;{p['metricool_id']};")
        if lines:
            quiet(P.cmd_eintragen, s, sorted(set(lines)))
        # Plan, Vorrat
        quiet(P.cmd_plan, s, today, run_time)
        plan = P.load_json(P.PLAN)["firmen"]["coday"]
        if plan.get("neuaufnahme"):
            renew(plan["neuaufnahme"], today)  # Aufgabe B nimmt neu auf
        vorrat = quiet(P.cmd_vorrat, s, today)
        empty = [e for e in plan.get("leere_slots", []) if P.day(e["datum"]) > today]
        if empty and (P.day(empty[0]["datum"]) - today).days < P.WARN_DAYS:
            warnings[str(today)] = "Achtung" in vorrat
        # Einplanen
        reqs = [r for r in P.due(s, today, now=run_time)[0] if r.get("weg") == "buffer"]
        dates = sorted({r["datum"] for r in reqs})[:3]
        n_created, stop, dead = 0, False, set()
        for d in dates:
            if stop:
                break
            q = P.buffer_query(s, "coday", P.day(d), P.day(d))
            if not call(today):
                skipped_api.append(f"{today} {d}")
                break
            res = auswerten(today, run_time, nodes(q["argumente"]["channelIds"], q["argumente"]["dueAt"]["start"], q["argumente"]["dueAt"]["end"], q["argumente"]["status"]),
                            d)
            if res["eintragen"]:
                quiet(P.cmd_eintragen, s, res["eintragen"])
            for line in res["eintragen"]:
                key, _, bid, _ = line.split(";")
                if buf[bid]["key"] != key:
                    mislabel.append((str(today), key, buf[bid]["key"]))
            by_key = {r["schluessel"]: r for r in P.due(s, today, P.day(d), run_time)[0]}
            for key in res["anlegen"]:
                r = by_key[key]
                if r["kanal"] in dead:
                    continue
                if not call(today):
                    skipped_api.append(f"{today} {key}")
                    stop = True
                    break
                when = dt.datetime.fromisoformat(r["argumente"]["dueAt"]).astimezone(utc)
                if when <= run_time.astimezone(utc):
                    problems.append(f"dueAt in der Vergangenheit: {key}")
                queued = Counter(b["kanal"] for b in buf.values() if b["status"] == "scheduled")
                if queued[r["kanal"]] >= a.kanal_limit or (a.org_limit and sum(queued.values()) >= a.org_limit):
                    limit_errors.append((str(today), key))
                    dead.add(r["kanal"])  # systematischer Fehler: für diesen Kanal heute aufhören, nichts eintragen
                    continue
                if any(b["key"] == key and b["status"] in ("scheduled", "sent") for b in buf.values()):
                    created_twice.append((str(today), key))
                bid = "".join(rnd.choice("0123456789abcdef") for _ in range(24))
                buf[bid] = {"key": key, "kanal": r["kanal"], "when": when, "status": "scheduled",
                            "text": r["argumente"]["text"], "error": None, "datum": r["datum"]}
                queued[r["kanal"]] += 1
                queue_peak[r["kanal"]] = max(queue_peak[r["kanal"]], queued[r["kanal"]])
                n_created += 1
                if crash.get(today) == n_created:
                    stop = True
                    break
                quiet(P.cmd_eintragen, s, [f"{key};geplant;{bid};"])
        if any(r["status"] == "fehler" for r in P.read_log() if r["zeit"] > "2026-11-30T12"):
            logged_errors.append(str(today))
        today += dt.timedelta(days=1)
    publish(dt.datetime.combine(last + dt.timedelta(days=1), dt.time(23, 59), tzinfo=tz).astimezone(utc))

    # ---------------------------------------------------------------- Auswertung
    feed, stories = P.posts_of("coday")
    shows = P.showcase_posts("coday")
    entries = {e["id"]: e for e in P.entries_of("coday")}
    sent = [b for b in buf.values() if b["status"] == "sent"]
    by_post_net = defaultdict(list)
    for b in sent:
        f, art, post, nr, net = b["key"].split("|")
        by_post_net[(post, net)].append((b["when"].astimezone(tz).date(), int(nr), b))
    twice = []
    for (post, net), xs in by_post_net.items():
        xs.sort(key=lambda x: x[0])
        nrs = Counter(nr for _, nr, _ in xs)
        if any(c > 1 for c in nrs.values()):
            twice.append((post, net, [str(d) for d, _, _ in xs]))
        gap = P.SHOW_REPEAT if post in shows else P.REPEAT_DAYS
        if any((b[0] - a_[0]).days < gap for a_, b in zip(xs, xs[1:])):
            twice.append((post, net, "Abstand", [str(d) for d, _, _ in xs]))
        if len(xs) > 1 and post in feed and not P.timeless(s, feed[post], entries):
            twice.append((post, net, "nicht zeitlos wiederholt"))
    if twice:
        problems.append(f"derselbe Post mehrfach oder zu früh auf einem Netzwerk: {twice[:5]}")
    if created_twice:
        problems.append(f"doppelt angelegt: {created_twice[:6]}")
    if mislabel:
        problems.append(f"Duplikat-Prüfung hat einen anderen Post erwischt: {mislabel[:4]}")
    if [b for b in buf.values() if "|story|" in b["key"]]:
        problems.append("Stories angelegt")
    via_buffer_too = [b["key"] for b in buf.values() if any(m["key"].split("|")[2] == b["key"].split("|")[2]
                                                             for m in mc.values())]
    if via_buffer_too:
        problems.append(f"Post aus Metricool zusätzlich über Buffer angelegt: {via_buffer_too[:4]}")
    # Slots pro Tag und Kanal (Metricool-Posts zählen mit)
    per_day = Counter((b["kanal"], b["when"].astimezone(tz).date()) for b in sent)
    for m in mc.values():
        for kanal, net in net_of.items():
            if m["key"].endswith("|" + net) and m["status"] == "PUBLISHED":
                per_day[(kanal, m["date"])] += 1
    start_full = first + dt.timedelta(days=1)
    short_days = defaultdict(list)
    for kanal in net_of:
        d = start_full
        while d <= last:
            if per_day[(kanal, d)] != n_slots:
                short_days[net_of[kanal]].append((str(d), per_day[(kanal, d)]))
            d += dt.timedelta(days=1)
    over = {k: v for k, v in per_day.items() if v > n_slots}
    if over:
        problems.append(f"mehr als {n_slots} Posts an einem Tag: {list(over.items())[:4]}")
    first_short = min((d for v in short_days.values() for d, _ in v), default=None)
    if first_short and not all(warnings.get(str(P.day(first_short) - dt.timedelta(days=i)), True)
                               for i in range(1, P.WARN_DAYS)):
        problems.append(f"leerer Slot am {first_short} ohne Warnung im Vorrat davor")
    # Saison-Fenster
    season = season_check(feed, [(b["key"].split("|")[2], b["when"].astimezone(tz).date()) for b in sent] +
                          [(m["key"].split("|")[2], m["date"]) for m in mc.values() if m["status"] == "PUBLISHED"])
    outside = [k for k, v in season.items() if v[2] == "AUSSERHALB"]
    if outside:
        problems.append(f"Saison-Post außerhalb des Fensters: {outside}")
    # Showcase: Mittags-Slot, 7 Tage pro Website, 6 Wochen pro Post, Variante wechselt, gesperrt
    show_sent = [(b["when"].astimezone(tz).date(), b["key"].split("|"), b) for b in sent
                 if b["key"].split("|")[2] in shows]
    site_dates = defaultdict(set)
    variant_bad, blocked_bad, midday = [], [], Counter()
    for d, (f, art, post, nr, net), b in show_sent:
        site = shows[post]["website"]
        site_dates[site].add(d)
        midday[art] += 1
        texts = shows[post]["daten"]["texte"]
        want = " ".join(texts[(0 if int(nr) % 2 else 1) % len(texts)]["text"].split())[:60]
        if want not in " ".join(b["text"].split()):
            variant_bad.append((post, nr))
        if site in blocked_sites and d >= blocked_sites[site] + dt.timedelta(days=P.lead_days(s, cfg) + 1):
            blocked_bad.append((post, str(d)))
    close = [(site, sorted(map(str, ds))) for site, ds in site_dates.items()
             if any((y - x).days < P.SITE_GAP for x, y in zip(sorted(ds), sorted(ds)[1:]))]
    if close:
        problems.append(f"dieselbe Website innerhalb von 7 Tagen: {close[:3]}")
    if variant_bad:
        problems.append(f"falsche Textvariante: {variant_bad[:4]}")
    if blocked_bad:
        problems.append(f"gesperrte Website nach der Sperre gepostet: {blocked_bad[:4]}")
    # Showcase im Mittags-Slot, solange einer passt: jeder Tag mit Showcase irgendwo hat ihn auch mittags
    if shows:
        show_days = {d for d, _, _ in show_sent}
        noon = {d for d, (f, art, *_), _ in show_sent if art == P.feed_art(cfg.get("showcase_slot", 1))}
        if show_days - noon:
            problems.append(f"Showcase nicht im Mittags-Slot: {sorted(map(str, show_days - noon))[:4]}")
    # Warteschlange, API
    if a.org_limit == 0 and limit_errors:
        problems.append(f"Warteschlangen-Limit pro Kanal erreicht: {limit_errors[:4]}")
    if max(queue_peak.values(), default=0) > a.kanal_limit:
        problems.append(f"mehr als {a.kanal_limit} geplante Posts in einem Kanal: {dict(queue_peak)}")
    if logged_errors:
        problems.append(f"fehler im Log eingetragen: {logged_errors[:4]}")
    roll = max((sum(v for d2, v in api.items() if d - dt.timedelta(days=29) <= d2 <= d) for d in api), default=0)
    if roll > a.api_limit or max(api.values(), default=0) > 600:
        problems.append(f"API-Kontingent überschritten: 30 Tage {roll}, Tag {max(api.values())}")
    st = P.state(P.read_log())
    stuck = [k for k, r in st.items() if r["status"] in P.CHECKABLE and r["datum"] < str(last - dt.timedelta(days=1))
             and not (a.ohne_metricool and (r["metricool_id"] or "").isdigit())]
    if stuck:
        problems.append(f"Kontrolle ohne Ergebnis: {stuck[:4]}")
    months = defaultdict(lambda: [0, 0])  # Monat -> [Posts auf dem ersten Kanal, Tage]
    kanal0 = next(iter(net_of))
    d = start_full
    while d <= last:
        months[d.strftime("%Y-%m")][0] += per_day[(kanal0, d)]
        months[d.strftime("%Y-%m")][1] += 1
        d += dt.timedelta(days=1)
    return {"laeufe": runs, "buffer_posts": len(buf), "veroeffentlicht": len(sent),
            f"posts_pro_tag_{net_of[kanal0]}": {m: round(v[0] / v[1], 2) for m, v in sorted(months.items())},
            "showcase_veroeffentlicht": len(show_sent), "showcase_pro_slot": dict(midday),
            "wiederholungen": sum(1 for b in sent if int(b["key"].split("|")[3]) > 1),
            "tage_mit_leeren_slots": {k: len(v) for k, v in short_days.items()},
            "erster_leerer_slot": first_short, "warnung_davor": {d: w for d, w in sorted(warnings.items())[:3]},
            "warteschlange_max_pro_kanal": max(queue_peak.values(), default=0),
            "limit_fehler": len(limit_errors), "api_max_tag": max(api.values(), default=0), "api_max_30_tage": roll,
            "api_ausgelassen": skipped_api[:5], "saison": {k: v for k, v in season.items() if v[2] != "ok"},
            "probleme": problems}


result = run_metricool() if a.weg == "metricool" else run_buffer()
print(json.dumps(result, ensure_ascii=False, indent=1, default=str))
