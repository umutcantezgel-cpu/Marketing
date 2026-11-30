"""Simuliert tägliche Läufe mit Monatslimit gegen ein nachgebautes Metricool (kostenloser Plan: 20 pro Monat).

Aufruf: python3 budget_sim.py SIM_DIR ERSTER_TAG LETZTER_TAG [--aus TAG ...] [--absturz TAG:N ...] [--limit N]
  SIM_DIR      schlanke Kopie des Repos (wird verändert); log.csv darin ist der Ausgangsstand
  --aus        an diesem Tag läuft die Aufgabe nicht
  --absturz    an diesem Tag bricht der Lauf nach dem N-ten angelegten Post ab, bevor er eingetragen ist
  --limit      Metricool-Limit (Standard 20); zum Test einer Abweichung zwischen Einstellung und echtem Limit
Ablauf je Tag (Lauf um 6:30): Metricool veröffentlicht alles vor heute, solange das Monatslimit reicht (sonst ERROR);
dann kontrolle → eintragen, plan, faellig, Duplikat-Prüfung wie ANLEITUNG 7.2, anlegen, eintragen (erste 3 Daten).
"""
import argparse
import contextlib
import datetime as dt
import io
import json
import sys
from collections import Counter, defaultdict

ap = argparse.ArgumentParser()
ap.add_argument("sim")
ap.add_argument("first")
ap.add_argument("last")
ap.add_argument("--aus", nargs="*", default=[])
ap.add_argument("--absturz", nargs="*", default=[])
ap.add_argument("--limit", type=int, default=20)
ap.add_argument("--loeschen", nargs="*", default=[], help="TAG: Nutzer löscht alle noch nicht veröffentlichten Posts")
ap.add_argument("--eigene", nargs="*", default=[], help="JJJJ-MM:N eigene Veröffentlichungen am Monatsanfang")
ap.add_argument("--nichts", nargs="*", default=[], help="TAG: Lauf mit Kontrolle und Plan, legt aber nichts an")
ap.add_argument("--netzausfall", nargs="*", default=[], help="NETZ:VON:BIS Netzwerk scheitert in dem Zeitraum")
a = ap.parse_args()
sys.path.insert(0, f"{a.sim}/tools")
import posting as P  # noqa: E402

first, last = dt.date.fromisoformat(a.first), dt.date.fromisoformat(a.last)
skip = {dt.date.fromisoformat(x) for x in a.aus}
wipe = {dt.date.fromisoformat(x) for x in a.loeschen}
idle = {dt.date.fromisoformat(x) for x in a.nichts}
own = {x.split(":")[0]: int(x.split(":")[1]) for x in a.eigene}
outage = [(x.split(":")[0], dt.date.fromisoformat(x.split(":")[1]), dt.date.fromisoformat(x.split(":")[2]))
          for x in a.netzausfall]
crash = {dt.date.fromisoformat(x.split(":")[0]): int(x.split(":")[1]) for x in a.absturz}
s = P.load_json(P.SETTINGS)
tz = P.ZoneInfo(s["zeitzone"])
CONNECTED = {"instagram", "facebook", "gmb"}

# ---------------------------------------------------------------- nachgebautes Metricool
mc = {}            # id -> {"key", "network", "when" (datetime), "status", "sim" (von der Simulation angelegt)}
published = Counter()  # Monat -> veröffentlicht
for k, r in P.state(P.read_log()).items():
    if r["status"] in P.DONE and r["metricool_id"]:
        firma, art, post, nr, net = k.split("|")
        mc[r["metricool_id"]] = {"key": k, "network": net, "when": None, "date": P.day(r["datum"]), "status": "PENDING",
                                 "sim": False}
# Ausgangsstand wie im echten Metricool: bis 7.11. veröffentlicht (20), 8./9.11. am Limit gescheitert
for i, p in sorted(mc.items(), key=lambda kv: kv[1]["date"]):
    if p["date"] <= dt.date(2026, 11, 7):
        p["status"] = "PUBLISHED"
        published[p["date"].strftime("%Y-%m")] += 1
print("Ausgangsstand veröffentlicht:", dict(published), file=sys.stderr)
next_id = [900000000]


def publish_until(today):
    for i, p in sorted(mc.items(), key=lambda kv: (kv[1]["date"], kv[0])):
        if p["status"] == "PENDING" and p["date"] < today:
            m = p["date"].strftime("%Y-%m")
            if m in own:
                published[m] += own.pop(m)
            if any(net == p["network"] and lo <= p["date"] <= hi for net, lo, hi in outage):
                p["status"] = "ERROR"
                p["msg"] = "Facebook token expired"
            elif published[m] < a.limit:
                p["status"] = "PUBLISHED"
                published[m] += 1
            else:
                p["status"] = "ERROR"
                p["msg"] = "You have reached your Metricool account limit."


def quiet(fn, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        fn(*args)
    return out.getvalue()


problems, created_twice, mislabel, orphans_found = [], [], [], []
runs = 0
today = first
while today <= last:
    publish_until(today)
    if today in wipe:
        for i in [i for i, m in mc.items() if m["status"] == "PENDING"]:
            del mc[i]
    if today in skip:
        today += dt.timedelta(days=1)
        continue
    runs += 1
    # Schritt 2: Kontrolle
    k = json.loads(quiet(P.cmd_kontrolle, s, today))
    lines = []
    for p in k["posts"]:
        m = mc.get(p["metricool_id"])
        if not m:
            lines.append(f"{p['schluessel']};fehlt;{p['metricool_id']};in Metricool nicht gefunden")
            continue
        if m["status"] == "PUBLISHED":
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
    # Schritt 3: Plan
    quiet(P.cmd_plan, s, today)
    # Schritt 7: Einplanen, erste drei Daten
    reqs = [r for r in P.due(s, today)[0] if r["netzwerk"] in CONNECTED and r["blogId"]] if today not in idle else []
    dates = sorted({r["datum"] for r in reqs})[:3]
    n_created, stop = 0, False
    for d in dates:
        if stop:
            break
        for r in P.due(s, today, P.day(d))[0]:
            if r["netzwerk"] not in CONNECTED or not r["blogId"]:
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

# ---------------------------------------------------------------- Auswertung
feed, stories = P.posts_of("coday")
pub = [m for m in mc.values() if m["status"] == "PUBLISHED" and m["key"].startswith("coday|")]
sim_err = [m for m in mc.values() if m["sim"] and m["status"] == "ERROR" and "limit" in m.get("msg", "")]
if sim_err:
    problems.append(f"von der Simulation angelegt und am Limit gescheitert: {len(sim_err)}, z. B. "
                    f"{[(str(m['date']), m['key']) for m in sim_err[:4]]}")
by_net_post = Counter((m["key"].split("|")[2], m["network"]) for m in pub)
dups = [k for k, c in by_net_post.items() if c > 1]
if dups:
    problems.append(f"derselbe Post zweimal veröffentlicht: {dups[:6]}")
if created_twice:
    problems.append(f"doppelt angelegt: {created_twice[:6]}")
if mislabel:
    problems.append(f"Duplikat-Prüfung hat einen anderen Post erwischt: {mislabel[:4]}")
if any(c > a.limit for c in published.values()):
    problems.append(f"Limit überschritten: {dict(published)}")
stories_after = [m for m in mc.values() if m["sim"] and "|story|" in m["key"]]
if stories_after:
    problems.append(f"Stories angelegt: {len(stories_after)}")
# Posting-Tage und Abstände ab Dezember
days = sorted({m["date"] for m in mc.values() if m["sim"]})
by_month = defaultdict(list)
for d in days:
    by_month[d.strftime("%Y-%m")].append(d.day)
gaps = Counter((b - a_).days for a_, b in zip(days, days[1:]))
# Saison-Posts
season = {}
for pid, p in feed.items():
    if p["fenster"] and not p["sperre"]:
        got = sorted({m["date"] for m in pub if m["key"].split("|")[2] == pid})
        lo, hi = P.window(p)
        season[pid] = (f"{lo}..{hi}", [str(d) for d in got],
                       "ok" if got and all(lo <= d <= hi for d in got) else ("verpasst" if not got else "AUSSERHALB"))
outside = [k for k, v in season.items() if v[2] == "AUSSERHALB"]
if outside:
    problems.append(f"Saison-Post außerhalb des Fensters: {outside}")
posts_pub = {m["key"].split("|")[2] for m in pub if "|feed" in m["key"]}
st = P.state(P.read_log())
plan = P.load_json(P.PLAN)["firmen"]["coday"]
partial = [n for n in plan["nicht_eingeplant"] if "nicht veröffentlicht" in n["grund"]]
stuck = [k for k, r in st.items() if r["status"] in P.CHECKABLE and r["datum"] < str(last - dt.timedelta(days=1))]
if stuck:
    problems.append(f"Kontrolle ohne Ergebnis: {stuck[:4]}")
print(json.dumps({
    "teilweise": [(n["post"], n["grund"]) for n in partial], "verwaist_gefunden": orphans_found,
    "laeufe": runs, "veroeffentlicht_pro_monat": dict(sorted(published.items())),
    "posting_tage": dict(by_month), "abstaende": dict(sorted(gaps.items())),
    "feed_posts_veroeffentlicht": len(posts_pub),
    "saison": season, "probleme": problems}, ensure_ascii=False, indent=1))
