#!/usr/bin/env python3
"""TikTok für Coday: Foto-Karussells bauen, Termine verteilen, Aufträge für Buffer (oder Metricool) liefern, Log.

Weg und Planungsart stehen in tiktok/einstellungen.json. Buffer: Slides per upload_asset aus diesem öffentlichen Repo
laden, dann create_post auf dem TikTok-Kanal. Mit planung "automatic" veröffentlicht Buffer selbst (ohne Musik, die
Buffer-API kennt keine TikTok-Sounds); mit "notification" erinnert Buffer zur Sendezeit, und der Sound kommt in der
TikTok-App dazu. Metricool: createScheduledPost mit autoAddMusic. Ablauf der täglichen Aufgabe: tiktok/ANLEITUNG.md.

Aufruf:
  python3 tools/tiktok.py bauen [--showcase-medien DIR] [--nur ID]   Slides nach tiktok/slides/<ID>/NN.jpg
  python3 tools/tiktok.py plan                                       Termine verteilen: tiktok/plan.json, README-Tabelle
  python3 tools/tiktok.py kanal -                                    Antwort von list_channels: TikTok-Kanal eintragen
  python3 tools/tiktok.py faellig [--tage N]                         fertige Aufträge (JSON)
  python3 tools/tiktok.py eintragen 'ID;STATUS;POST_ID;BEMERKUNG' ...   ("-" liest Zeilen von stdin)
  python3 tools/tiktok.py status                                     Übersicht
"""

import argparse
import csv
import datetime as dt
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from zoneinfo import ZoneInfo

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TT = ROOT / "tiktok"
DEF = TT / "karussells.json"
PLAN = TT / "plan.json"
SETTINGS = TT / "einstellungen.json"
LOG = TT / "log.csv"
SLIDES = TT / "slides"
FONTS = ROOT / "tools" / "fonts"
TZ = ZoneInfo("Europe/Berlin")
BLOG_ID = "7535708"
BRANCH = "claude/amazing-goldberg-pf9v11"
URL = f"https://raw.githubusercontent.com/umutcantezgel-cpu/Marketing/{BRANCH}/tiktok/slides/{{id}}/{{datei}}"
LOG_FIELDS = ["zeit", "id", "datum", "status", "post_id", "bemerkung"]
DONE = {"geplant", "veroeffentlicht"}
MIN_VORLAUF = dt.timedelta(minutes=45)

W, H = 1080, 1920
NAVY, OFFWHITE, TURQ, MUTED = (11, 18, 32), (245, 245, 242), (20, 184, 166), (148, 163, 184)
MARGIN = 90
TEXT_W = W - MARGIN - 170  # rechts liegt in TikTok die Leiste mit Like, Kommentar, Teilen


def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.otf"), size)


def wrap(draw, text, fnt, width):
    lines, line = [], ""
    for word in text.split():
        test = f"{line} {word}".strip()
        if draw.textlength(test, font=fnt) <= width or not line:
            line = test
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def text_block(draw, y, text, fnt, fill, width=TEXT_W, gap=1.18):
    for line in wrap(draw, text, fnt, width):
        draw.text((MARGIN, y), line, font=fnt, fill=fill)
        y += int(fnt.size * gap)
    return y


def canvas():
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    # feiner Akzent oben links, wie auf codayweb.de
    d.rectangle([MARGIN, 210, MARGIN + 120, 218], fill=TURQ)
    d.text((MARGIN, 150), "CODAY · WEBDESIGN AUS WETZLAR", font=font("Bold", 30), fill=TURQ)
    return im, d


def slide_hook(k):
    im, d = canvas()
    big = font("ExtraBold", 96)
    lines = []
    for i, part in enumerate(k["hook"]):
        lines += [(l, TURQ if i == k.get("hook_akzent", 1) else OFFWHITE) for l in wrap(d, part, big, TEXT_W)]
    total = len(lines) * int(96 * 1.12)
    y = (H - total) // 2 - 120
    for line, color in lines:
        d.text((MARGIN, y), line, font=big, fill=color)
        y += int(96 * 1.12)
    y = text_block(d, y + 50, k["unterzeile"], font("Medium", 50), MUTED)
    d.text((MARGIN, H - 420), "Wischen  →", font=font("Bold", 44), fill=OFFWHITE)
    return im


def slide_image(path, text, nr, total):
    im, d = canvas()
    d.text((W - MARGIN - d.textlength(f"{nr}/{total}", font=font("Bold", 34)), 150), f"{nr}/{total}",
           font=font("Bold", 34), fill=MUTED)
    # Text oben, Bild darunter: unten liegt in TikTok die Caption über dem Bild
    y = text_block(d, 270, text, font("Bold", 52), OFFWHITE)
    pic = Image.open(path).convert("RGB")
    width = 900
    pic = pic.resize((width, int(pic.height * width / pic.width)), Image.LANCZOS)
    im.paste(pic, ((W - width) // 2, max(y + 40, 430)))
    return im


def slide_facts(k):
    im, d = canvas()
    y = text_block(d, 420, "Was die Website kann", font("ExtraBold", 70), OFFWHITE)
    y += 60
    for fact in k["fakten"]:
        d.ellipse([MARGIN, y + 18, MARGIN + 22, y + 40], fill=TURQ)
        for line in wrap(d, fact, font("Medium", 52), TEXT_W - 50):
            d.text((MARGIN + 50, y), line, font=font("Medium", 52), fill=OFFWHITE)
            y += int(52 * 1.22)
        y += 50
    return im


def slide_cta(cta):
    im, d = canvas()
    y = text_block(d, 560, cta["zeile1"], font("ExtraBold", 88), OFFWHITE)
    y = text_block(d, y + 60, cta["zeile2"], font("ExtraBold", 72), TURQ)
    y = text_block(d, y + 20, cta["zeile3"], font("Bold", 60), OFFWHITE)
    text_block(d, y + 140, cta["frage"], font("Medium", 50), MUTED)
    return im


def video_frame(video, at, out):
    """Ein Standbild aus dem Showcase-Video (Sekunde at)."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{at:.2f}", "-i", str(video), "-frames:v", "1",
                    "-q:v", "2", str(out)], check=True)
    return Image.open(out).convert("RGB")


def duration(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def build(k, defs, media_dir):
    folder = SLIDES / k["id"]
    images = [slide_hook(k)]
    if k["typ"] == "bilder":
        n = len(k["slides"])
        for i, s in enumerate(k["slides"], 1):
            images.append(slide_image(ROOT / "Coday" / "bilder" / "instagram-3x4" / f"{s['bild']}.jpg", s["text"], i, n))
    else:
        if not media_dir:
            if folder.exists():
                print(f"{k['id']}: ohne --showcase-medien, vorhandene Slides bleiben")
                return
            sys.exit(f"{k['id']}: --showcase-medien fehlt")
        with tempfile.TemporaryDirectory() as tmp:
            for wid in k["seiten"]:
                video = Path(media_dir) / f"{wid}-9x16.mp4"
                length = duration(video)
                # Startseite oben (Titel und Hero) und ein Stück weiter unten
                points = [0.4, length * 0.55] if wid == k["seiten"][0] else [length * 0.35]
                for j, at in enumerate(points):
                    images.append(video_frame(video, at, Path(tmp) / f"{wid}-{j}.jpg"))
        images.append(slide_facts(k))
    images.append(slide_cta(defs["cta"]))
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("*.jpg"):
        old.unlink()
    for i, im in enumerate(images, 1):
        im.save(folder / f"{i:02d}.jpg", "JPEG", quality=86, optimize=True, progressive=True)
    print(f"{k['id']}: {len(images)} Slides")


def read_log():
    if not LOG.exists():
        return []
    with LOG.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter=";"))


def last_status():
    state = {}
    for row in read_log():
        state[row["id"]] = row
    return state


def post_time(defs, day):
    weekend = day.weekday() >= 5 or day.isoformat() in defs.get("feiertage", [])
    hh, mm = map(int, defs["zeiten"]["wochenende" if weekend else "werktags"].split(":"))
    return dt.datetime.combine(day, dt.time(hh, mm), TZ)


def make_plan(defs, now=None):
    now = now or dt.datetime.now(TZ)
    state = last_status()
    taken, entries = {}, []
    for k in defs["karussells"]:
        st = state.get(k["id"])
        if st and st["status"] in DONE:
            taken[st["datum"]] = k["id"]
            entries.append({"id": k["id"], "datum": st["datum"], "status": st["status"]})
    day = max(dt.date.fromisoformat(defs["start"]), now.date())
    for k in defs["karussells"]:
        if any(e["id"] == k["id"] for e in entries):
            continue
        while day.isoformat() in taken or post_time(defs, day) - now < MIN_VORLAUF:
            day += dt.timedelta(days=1)
        taken[day.isoformat()] = k["id"]
        st = state.get(k["id"], {}).get("status", "offen")
        entries.append({"id": k["id"], "datum": day.isoformat(), "status": st})
    for e in entries:
        k = next(x for x in defs["karussells"] if x["id"] == e["id"])
        e["zeit"] = post_time(defs, dt.date.fromisoformat(e["datum"])).strftime("%H:%M")
        e["titel"] = k["titel"]
        e["slides"] = len(list((SLIDES / k["id"]).glob("*.jpg")))
    entries.sort(key=lambda e: e["datum"])
    return entries


def write_plan(defs):
    entries = make_plan(defs)
    PLAN.write_text(json.dumps({"stand": dt.datetime.now(TZ).isoformat(timespec="minutes"), "eintraege": entries},
                               ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    readme = TT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        head, sep, _ = text.partition("<!-- plan -->")
        rows = ["<!-- plan -->", "", "| Datum | Zeit | ID | Thema | Slides | Status |", "| --- | --- | --- | --- | --- | --- |"]
        for e in entries:
            d = dt.date.fromisoformat(e["datum"])
            rows.append(f"| {['Mo','Di','Mi','Do','Fr','Sa','So'][d.weekday()]} {d:%d.%m.} | {e['zeit']} | "
                        f"[{e['id']}](slides/{e['id']}/) | {e['titel']} | {e['slides']} | {e['status']} |")
        readme.write_text(head + "\n".join(rows) + "\n", encoding="utf-8")
    return entries


def caption(defs, k):
    tags = f"{k['hashtags']} {defs['hashtags_basis']}".split()
    seen = []
    for t in tags:
        if t.lower() not in [s.lower() for s in seen]:
            seen.append(t)
    return f"{k['caption']}\n\n{' '.join(seen[:6])}"


def alt_texts(k, files):
    """Alternativtext je Slide (Buffer verlangt ihn bei Bildern)."""
    texts = [" ".join(k["hook"]) + " " + k["unterzeile"]]
    if k["typ"] == "bilder":
        texts += [s["text"] for s in k["slides"]]
    else:
        frames = len(files) - 3
        texts += [f"Screenshot der Website, Referenz von Coday ({k['titel']})"] * frames
        texts.append("Was die Website kann: " + " ".join(k["fakten"]))
    texts.append("Kostenloser Website-Check auf codayweb.de")
    return texts[:len(files)] + [k["titel"]] * max(0, len(files) - len(texts))


def jobs(defs, days):
    cfg = settings()
    now = dt.datetime.now(TZ)
    limit = now.date() + dt.timedelta(days=days)
    out = []
    for e in make_plan(defs, now):
        if e["status"] in DONE or dt.date.fromisoformat(e["datum"]) > limit:
            continue
        k = next(x for x in defs["karussells"] if x["id"] == e["id"])
        files = sorted(p.name for p in (SLIDES / k["id"]).glob("*.jpg"))
        if not files:
            out.append({"id": k["id"], "fehler": "keine Slides gebaut"})
            continue
        when = post_time(defs, dt.date.fromisoformat(e["datum"]))
        urls = [URL.format(id=k["id"], datei=f) for f in files]
        if cfg["weg"] == "buffer":
            if not cfg.get("buffer_kanal"):
                out.append({"id": k["id"], "fehler": "kein TikTok-Kanal in Buffer (tools/tiktok.py kanal)"})
                continue
            utc = when.astimezone(dt.timezone.utc)
            out.append({
                "id": k["id"], "datum": e["datum"], "zeit": when.strftime("%H:%M"),
                "zeit_utc": utc.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                "list_posts": {"organizationId": cfg["buffer_organisation"], "channelIds": [cfg["buffer_kanal"]],
                               "dueAt": {"start": f"{e['datum']}T00:00:00+01:00", "end": f"{e['datum']}T23:59:59+01:00"}},
                "upload_asset": [{"organizationId": cfg["buffer_organisation"], "url": u, "name": f"{k['id']}-{f}"}
                                 for u, f in zip(urls, files)],
                "alt_texte": alt_texts(k, files),
                "create_post": {
                    "channelId": cfg["buffer_kanal"],
                    "schedulingType": cfg.get("planung", "automatic"),
                    "mode": "customScheduled",
                    "dueAt": when.isoformat(),
                    "text": caption(defs, k),
                    "metadata": {"tiktok": {"title": k["titel"][:90], "isAiGenerated": bool(k["aigc"]),
                                            "isBrandOrganic": True}},
                    "assets": "IN DER REIHENFOLGE VON upload_asset: {\"image\": {\"id\": ASSET_ID, \"metadata\": {\"altText\": alt_texte[i]}}}",
                },
            })
            continue
        info = {
            "autoPublish": True,
            "draft": False,
            "descendants": [],
            "firstCommentText": "",
            "hasNotReadNotes": False,
            "media": urls,
            "mediaAltText": [],
            "providers": [{"network": "tiktok"}],
            "publicationDate": {"dateTime": when.strftime("%Y-%m-%dT%H:%M:%S"), "timezone": "Europe/Berlin"},
            "shortener": False,
            "text": caption(defs, k),
            "tiktokData": {
                "disableComment": False,
                "disableDuet": False,
                "disableStitch": False,
                "privacyOption": "PUBLIC_TO_EVERYONE",
                "commercialContentThirdParty": False,
                "commercialContentOwnBrand": True,
                "title": k["titel"][:90],
                "autoAddMusic": True,
                "photoCoverIndex": 0,
                "isAigc": bool(k["aigc"]),
            },
        }
        out.append({"id": k["id"], "datum": e["datum"], "blogId": BLOG_ID, "date": when.isoformat(),
                    "info": json.dumps(info, ensure_ascii=False)})
    return out


def settings():
    return json.loads(SETTINGS.read_text(encoding="utf-8"))


def set_channel(source):
    """TikTok-Kanal aus der Antwort von list_channels übernehmen (genau einer, verbunden, nicht gesperrt)."""
    body = source.strip()
    start = min([i for i in (body.find("["), body.find("{")) if i >= 0] or [0])
    data = json.JSONDecoder().raw_decode(body[start:])[0]
    channels = data if isinstance(data, list) else data.get("channels", [])
    tiktok = [c for c in channels if isinstance(c, dict) and c.get("service") == "tiktok"]
    ok = [c for c in tiktok if not c.get("isDisconnected") and not c.get("isLocked")]
    cfg = settings()
    if len(ok) != 1:
        print(json.dumps({"kanal": cfg.get("buffer_kanal"), "melden":
                          "kein verbundener TikTok-Kanal in Buffer" if not ok else "mehrere TikTok-Kanäle, keiner übernommen"},
                         ensure_ascii=False))
        return
    if cfg.get("buffer_kanal") != ok[0]["id"]:
        cfg["buffer_kanal"] = ok[0]["id"]
        SETTINGS.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"kanal": ok[0]["id"], "name": ok[0].get("displayName") or ok[0].get("name"),
                      "planung": cfg.get("planung")}, ensure_ascii=False))


def add_log(lines):
    plan = {e["id"]: e["datum"] for e in make_plan(load_defs())}
    new = not LOG.exists()
    with LOG.open("a", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter=";")
        if new:
            w.writerow(LOG_FIELDS)
        for line in lines:
            line = line.strip()
            if not line:
                continue
            parts = (line.split(";") + ["", "", "", ""])[:4]
            if parts[0] not in plan:
                sys.exit(f"unbekannte ID: {parts[0]}")
            w.writerow([dt.datetime.now(TZ).isoformat(timespec="seconds"), parts[0], plan[parts[0]], *parts[1:]])
            print(f"eingetragen: {parts[0]} {parts[1]}")


def load_defs():
    return json.loads(DEF.read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bauen")
    b.add_argument("--showcase-medien")
    b.add_argument("--nur")
    sub.add_parser("plan")
    kn = sub.add_parser("kanal")
    kn.add_argument("quelle", help="Antwort von list_channels als JSON, - für stdin")
    f = sub.add_parser("faellig")
    f.add_argument("--tage", type=int, default=None)
    e = sub.add_parser("eintragen")
    e.add_argument("zeilen", nargs="+")
    sub.add_parser("status")
    a = ap.parse_args()
    defs = load_defs()
    if a.cmd == "bauen":
        for k in defs["karussells"]:
            if not a.nur or k["id"] == a.nur:
                build(k, defs, a.showcase_medien)
        write_plan(defs)
    elif a.cmd == "plan":
        for e in write_plan(defs):
            print(f"{e['datum']} {e['zeit']} {e['id']} {e['status']:<15} {e['titel']}")
    elif a.cmd == "kanal":
        set_channel(sys.stdin.read() if a.quelle == "-" else Path(a.quelle).read_text(encoding="utf-8"))
    elif a.cmd == "faellig":
        cfg = settings()
        days = a.tage if a.tage is not None else cfg.get("vorlauf_tage", 3)
        print(json.dumps({"weg": cfg["weg"], "planung": cfg.get("planung"), "auftraege": jobs(defs, days)},
                         ensure_ascii=False, indent=1))
    elif a.cmd == "eintragen":
        add_log(sys.stdin.read().splitlines() if a.zeilen == ["-"] else a.zeilen)
        write_plan(defs)
    elif a.cmd == "status":
        entries = make_plan(defs)
        done = [e for e in entries if e["status"] in DONE]
        print(f"TikTok: {len(done)} von {len(entries)} Karussells eingeplant oder veröffentlicht")
        for e in entries:
            print(f"  {e['datum']} {e['zeit']} {e['id']} {e['status']}")


if __name__ == "__main__":
    main()
