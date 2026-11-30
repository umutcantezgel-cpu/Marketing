#!/usr/bin/env python3
"""Website-Showcase für Coday: jede Referenz auf codayweb.de/de/work als kurzes Scroll-Video ohne Ton.

Layout: Hintergrund in der Markenfarbe des Kunden, oben der Kundenname und „Neue Website · domain.de“ (Unterseiten:
„{Seitenname} · domain.de“), in der Mitte ein Browserfenster mit der echten Adresse, in dem die Seite ruhig bis zum
Footer scrollt, unten das Coday-Logo auf hellem Feld. Je Seite: 9:16 (1080x1920, Reels; Titel und Fenster im mittleren
3:4-Bereich), 4:5 (1080x1350) und ein Standbild 4:5 als JPG (Google). MP4, H.264, yuv420p, 30 fps, faststart, stille
AAC-Spur, höchstens 8 MB.

Aufruf:
  python3 tools/showcase.py status                     Übersicht: Websites, Posts, Aufnahmen, Freigaben, Sperren
  python3 tools/showcase.py abgleich [--schreiben]     /de/work mit quellen.json vergleichen, Live-Websites prüfen;
                                                       mit --schreiben entfernte oder unerreichbare sperren
  python3 tools/showcase.py aufnehmen ID … [--alle] [--max N] [--ziel ORDNER]
                                                       Seiten aufnehmen, Videos und Standbild bauen, posts.json
                                                       aktualisieren (Aufnahmedatum, Dauer, Größe, Markenfarbe)
  python3 tools/showcase.py bilder ID …                je Video 3 Einzelbilder (Anfang, Mitte, Ende) zum Ansehen
  python3 tools/showcase.py neuaufnahme                Posts, die vor ihrer Wiederholung neu aufgenommen werden müssen
  python3 tools/showcase.py neu SLUG SEITE=URL …       Posts für eine Website anlegen (nächste freie IDs)
  python3 tools/showcase.py texte ID DATEI             Texte für einen Post setzen ({"texte": [{zeile1, text}, …],
                                                       "hashtags": "…"}, "-" = stdin), mit Prüfung
  python3 tools/showcase.py lesen SLUG                 Case Study als Text, Live-Link, Unterseiten-Kandidaten
  python3 tools/showcase.py quelle DATEI               neue Referenz in quellen.json eintragen ("-" = stdin), mit Prüfung
  python3 tools/showcase.py sperren ID|SLUG GRUND      Post oder Website sperren
"""

import argparse
import datetime as dt
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
SHOW = ROOT / "Coday" / "showcase"
SOURCES = SHOW / "quellen.json"
POSTS = SHOW / "posts.json"
SETTINGS = ROOT / "posting" / "einstellungen.json"
PLAN = ROOT / "posting" / "plan.json"
FONTS = TOOLS / "fonts"
ICON = TOOLS / "showcase_assets" / "coday-icon.png"
CAPTURE = TOOLS / "showcase_capture.js"
WORK_URL = "https://www.codayweb.de/de/work"

NAVY = "#0B1220"
WHITE = "#FFFFFF"
FPS = 30
HOLD_START, HOLD_END, FADE = 1.0, 1.5, 0.6
SCROLL_MIN, SCROLL_MAX = 9.5, 15.5      # Sekunden: gesamt 12 bis 18
SPEED = 230                             # Video-Pixel pro Sekunde, so bleiben Überschriften lesbar
MAX_VIEWS = 8                           # längere Seiten: bis 8 Fensterhöhen scrollen, dann Schnitt auf den Footer
MAX_BYTES = 8 * 1024 * 1024
PAGE_W = 1440                           # Desktop-Breite der Aufnahme
FORBIDDEN = re.compile(r"impressum|datenschutz|privacy|agb|terms|widerruf|cookie|manifest|login|anmelden|konto|account|warenkorb|cart|"
                       r"checkout|kasse|danke|thank|404|fehler|error|suche|search|\.pdf$", re.I)
PHONE = re.compile(r"(?:\+49|\b0)\s*\d[\d\s/()-]{6,}\d")
SET_L = "#wetzlar #mittelhessen #lahndill #giessen #webdesignwetzlar"

# Layout pro Format: Titelbereich, Browserfenster (x, y, Breite, Höhe), Logo-Mitte (y)
LAYOUTS = {
    "9x16": {"size": (1080, 1920), "title_y": 300, "name_px": 76, "sub_px": 38, "window": (40, 520, 1000, 1140),
             "bar": 66, "logo_y": 1760, "logo_px": 46, "safe": (240, 1680)},
    "4x5": {"size": (1080, 1350), "title_y": 64, "name_px": 62, "sub_px": 32, "window": (40, 250, 1000, 950),
            "bar": 58, "logo_y": 1272, "logo_px": 40, "safe": (0, 1350)},
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- Farben

def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_hex(c):
    return "#{:02X}{:02X}{:02X}".format(*c)


def luminance(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def text_color(bg):
    """Weiß oder Coday-Navy, je nachdem, was mindestens 4,5:1 Kontrast hat (sonst das Bessere)."""
    bg = hex_rgb(bg) if isinstance(bg, str) else bg
    w, n = contrast(bg, hex_rgb(WHITE)), contrast(bg, hex_rgb(NAVY))
    return WHITE if w >= 4.5 and (w >= n or n < 4.5) else NAVY if n >= 4.5 else (WHITE if w >= n else NAVY)


def usable(c):
    """Taugt die Farbe als Hintergrund? Nicht fast weiß (das Browserfenster ginge unter) und nicht durchsichtig."""
    return c is not None and luminance(c) < 0.80


def saturation(c):
    mx, mn = max(c) / 255, min(c) / 255
    return 0 if mx == 0 else (mx - mn) / mx


def pick_color(theme=None, buttons=(), header=None):
    """Markenfarbe: theme-color, sonst die prägende Knopffarbe, sonst der Header, sonst Coday-Navy. (hex, Quelle)"""
    parse = (lambda s: tuple(int(x) for x in s.split(",")) if s else None)
    t = parse(theme) if theme and "," in str(theme) else (hex_rgb(theme) if theme and str(theme).startswith("#") else None)
    if usable(t):
        return rgb_hex(t), "theme-color"
    cands = [parse(b["rgb"]) for b in buttons]
    colored = [c for c in cands if usable(c) and saturation(c) > 0.25 and luminance(c) > 0.01]
    if colored:
        return rgb_hex(colored[0]), "Knopf"
    h = parse(header)
    if usable(h):
        return rgb_hex(h), "Header"
    dark = [c for c in cands if usable(c)]
    if dark:
        return rgb_hex(dark[0]), "Knopf"
    return NAVY, "Standard (keine brauchbare Farbe)"


# ---------------------------------------------------------------- Zeitablauf

def ease(x):
    """Weich an- und auslaufen (ease-in-out, Sinus)."""
    x = min(1.0, max(0.0, x))
    return (1 - math.cos(math.pi * x)) / 2


def timeline(page_h, view_h):
    """Ablauf für eine Seite (Höhen in Video-Pixeln): stehen, scrollen, (Schnitt auf den Footer), stehen."""
    cut = page_h > MAX_VIEWS * view_h
    reach = (MAX_VIEWS - 1) * view_h if cut else max(0, page_h - view_h)
    scroll = min(SCROLL_MAX - (FADE if cut else 0), max(SCROLL_MIN, reach / SPEED))
    total = HOLD_START + scroll + (FADE if cut else 0) + HOLD_END
    return {"cut": cut, "reach": reach, "scroll": scroll, "total": total,
            "footer": max(0, page_h - view_h), "frames": int(round(total * FPS))}


def position(tl, t):
    """(y, Überblendung 0..1 zum Footer) zum Zeitpunkt t."""
    s = t - HOLD_START
    if s <= 0:
        return 0, 0.0
    if s <= tl["scroll"]:
        return int(round(tl["reach"] * ease(s / tl["scroll"]))), 0.0
    if tl["cut"]:
        return tl["reach"], min(1.0, (s - tl["scroll"]) / FADE)
    return tl["reach"], 0.0


# ---------------------------------------------------------------- Bild

def font(weight, px):
    from PIL import ImageFont
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.otf"), px)


def display_domain(url):
    host = urllib.parse.urlsplit(url).hostname or url
    try:
        host = host.encode("ascii").decode("idna")
    except UnicodeError:
        pass
    return host[4:] if host.startswith("www.") else host


def display_url(url):
    p = urllib.parse.urlsplit(url)
    path = p.path.rstrip("/")
    return display_domain(url) + (path if path else "")


def wrap(draw, text, fnt, width):
    words, lines = text.split(), [""]
    for w in words:
        trial = (lines[-1] + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width or not lines[-1]:
            lines[-1] = trial
        else:
            lines.append(w)
    return lines


def title_block(draw, lay, name, sub, color):
    """Kundenname (fett, höchstens 2 Zeilen) und Unterzeile, zentriert; gibt die Unterkante zurück."""
    w = lay["size"][0] - 120
    px = lay["name_px"]
    while True:
        fnt = font("ExtraBold", px)
        lines = wrap(draw, name, fnt, w)
        if len(lines) <= 2 or px <= 40:
            break
        px -= 4
    y = lay["title_y"]
    for line in lines[:2]:
        x = (lay["size"][0] - draw.textlength(line, font=fnt)) / 2
        draw.text((x, y), line, font=fnt, fill=color)
        y += int(px * 1.15)
    sf = font("Medium", lay["sub_px"])
    x = (lay["size"][0] - draw.textlength(sub, font=sf)) / 2
    draw.text((x, y + 10), sub, font=sf, fill=color)
    return y + 10 + int(lay["sub_px"] * 1.3)


def background(fmt, color, name, sub, url):
    """Statischer Hintergrund: Farbe, Titel, Browserfenster mit Schatten und Adresszeile, Logo. Liefert (Bild, Maske,
    Inhaltsbereich)."""
    from PIL import Image, ImageDraw, ImageFilter
    lay = LAYOUTS[fmt]
    W, H = lay["size"]
    bg = Image.new("RGB", (W, H), color)
    draw = ImageDraw.Draw(bg)
    fg = text_color(color)
    bottom = title_block(draw, lay, name, sub, fg)
    x, y, w, h = lay["window"]
    if bottom + 24 > y:  # zweizeiliger Name: Fenster etwas tiefer
        y, h = bottom + 24, h - (bottom + 24 - y)
    r = 26
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle((x, y + 18, x + w, y + h + 18), r, fill=110)
    shadow = shadow.filter(ImageFilter.GaussianBlur(26))
    bg.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), shadow)
    draw = ImageDraw.Draw(bg)
    draw.rounded_rectangle((x, y, x + w, y + h), r, fill="#FFFFFF")
    bar = lay["bar"]
    draw.rounded_rectangle((x, y, x + w, y + bar + r), r, fill="#ECEEF1")
    draw.rectangle((x, y + bar, x + w, y + bar + r), fill="#FFFFFF")
    draw.line((x, y + bar, x + w, y + bar), fill="#D5D9DE", width=2)
    cy = y + bar // 2
    for i, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        cx = x + 34 + i * 30
        draw.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=c)
    ax, aw, ah = x + 150, w - 190, bar - 22
    draw.rounded_rectangle((ax, cy - ah // 2, ax + aw, cy + ah // 2), ah // 2, fill="#FFFFFF", outline="#D5D9DE", width=2)
    uf = font("Medium", max(20, bar // 3))
    text = display_url(url)
    while draw.textlength(text, font=uf) > aw - 70 and len(text) > 10:
        text = text[:-2]
    lock = (ax + 22, cy)
    draw.rounded_rectangle((lock[0] - 7, lock[1] - 3, lock[0] + 7, lock[1] + 9), 2, fill="#5F6368")
    draw.arc((lock[0] - 5, lock[1] - 11, lock[0] + 5, lock[1] + 1), 180, 360, fill="#5F6368", width=2)
    draw.text((ax + 42, cy - uf.size * 0.62), text, font=uf, fill="#3C4043")
    content = (x, y + bar, w, h - bar)
    mask = Image.new("L", (w, h - bar), 255)
    md = ImageDraw.Draw(mask)
    md.rectangle((0, h - bar - r, w, h - bar), fill=0)
    md.rounded_rectangle((0, h - bar - 2 * r, w - 1, h - bar - 1), r, fill=255)
    # Logo: helles, abgerundetes Feld mit Zeichen und Wortmarke
    lf = font("Bold", lay["logo_px"])
    icon = Image.open(ICON).convert("RGBA")
    ih = int(lay["logo_px"] * 1.25)
    icon = icon.resize((int(icon.width * ih / icon.height), ih), Image.LANCZOS)
    tw = draw.textlength("Coday", font=lf)
    bw, bh = icon.width + 18 + tw + 64, ih + 34
    bx, by = (W - bw) / 2, lay["logo_y"] - bh / 2
    draw.rounded_rectangle((bx, by, bx + bw, by + bh), bh / 2, fill="#F5F5F2")
    bg.paste(icon, (int(bx + 32), int(by + 17)), icon)
    draw.text((bx + 32 + icon.width + 18, by + bh / 2 - lay["logo_px"] * 0.62), "Coday", font=lf, fill=NAVY)
    return bg, mask, content


def stitch(capture, width):
    """Die Ausschnitte der Aufnahme zu einem Seitenbild in Inhaltsbreite; bei Schnitt Anfang und Ende getrennt."""
    from PIL import Image
    info = load(capture)
    scale = width / PAGE_W
    parts = []
    for lo, hi in info["bereiche"]:
        files = [f for f in info["dateien"] if lo <= f["y"] < hi]
        img = Image.new("RGB", (width, max(1, int(round((hi - lo) * scale)))), "#FFFFFF")
        for f in files:
            im = Image.open(f["datei"]).convert("RGB")
            im = im.resize((width, max(1, int(round(f["hoehe"] * scale)))), Image.LANCZOS)
            img.paste(im, (0, int(round((f["y"] - lo) * scale))))
        parts.append(img)
    return parts


def frame_at(bg, mask, content, parts, tl, t):
    from PIL import Image
    x, y, w, h = content
    top, fade = position(tl, t)
    page = parts[0]
    crop = page.crop((0, top, w, top + h))
    if fade > 0:
        end = parts[-1]
        tail = end.crop((0, max(0, end.height - h), w, end.height))
        crop = Image.blend(crop, tail, fade)
    out = bg.copy()
    out.paste(crop, (x, y), mask)
    return out


def render(fmt, parts, color, name, sub, url, out_mp4, out_jpg=None):
    """Video (und optional Standbild) bauen; gibt Dauer und Größe zurück."""
    bg, mask, content = background(fmt, color, name, sub, url)
    h = content[3]
    if len(parts) == 1:  # ganze Seite aufgenommen; über MAX_VIEWS Fensterhöhen schneidet timeline() selbst
        tl = timeline(parts[0].height, h)
    else:                # sehr lange Seite: Anfang und Ende wurden getrennt aufgenommen
        tl = timeline(10 ** 9, h)
    tl["reach"] = max(0, min(tl["reach"], parts[0].height - h))
    if out_jpg:
        frame_at(bg, mask, content, parts, tl, 0).save(out_jpg, quality=90, optimize=True, progressive=True)
    for crf in (23, 26, 29, 32):
        cmd = [ffmpeg(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{bg.width}x{bg.height}", "-r", str(FPS), "-i", "-",
               "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
               "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-profile:v", "high",
               "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "64k", str(out_mp4)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(tl["frames"]):
            proc.stdin.write(frame_at(bg, mask, content, parts, tl, i / FPS).tobytes())
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError(f"ffmpeg ist gescheitert: {out_mp4}")
        if Path(out_mp4).stat().st_size <= MAX_BYTES:
            break
    return {"dauer_s": round(tl["frames"] / FPS, 2), "bytes": Path(out_mp4).stat().st_size, "crf": crf,
            "schnitt": tl["cut"]}


def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ffmpeg fehlt: zuerst tools/showcase_setup.sh ausführen.")


# ---------------------------------------------------------------- Daten

def posts():
    return load(POSTS) if POSTS.exists() else {"posts": []}


def sources():
    return load(SOURCES)


def site_of(slug):
    return next(w for w in sources()["websites"] if w["slug"] == slug)


def subtitle(post, site):
    domain = display_domain(site["live_url"])
    return f"Neue Website · {domain}" if post["seite"] == "Startseite" else f"{post['seite']} · {domain}"


def check_texts(data):
    """Probleme in Texten eines Showcase-Posts: Aufbau, Länge, Telefonnummern, Hashtags."""
    out = []
    texts = data.get("texte") or []
    if len(texts) < 2:
        out.append("zwei Textvarianten nötig")
    for i, t in enumerate(texts, 1):
        if not t.get("zeile1") or not t.get("text"):
            out.append(f"Variante {i}: zeile1 und text nötig")
            continue
        body = f"{t['zeile1']} {t['text']}"
        if PHONE.search(body):
            out.append(f"Variante {i}: Telefonnummer im Text")
        if len(body) > 600:
            out.append(f"Variante {i}: zu lang ({len(body)} Zeichen, höchstens 600)")
        if re.search(r"\b(?:Sie|Ihnen|Ihr|Ihre|Ihren|Ihrem|Ihrer|Ihres)\b", f"{t['zeile1']} {t['text']}"):
            out.append(f"Variante {i}: Sie-Form, Coday schreibt in Du-Form")
    tags = (data.get("hashtags") or "").split()
    if not tags or any(not x.startswith("#") for x in tags) or len(tags) > 15:
        out.append("hashtags: 1 bis 15 Einträge mit #")
    return out


# ---------------------------------------------------------------- Befehle

def cmd_status(args):
    data, src = posts(), sources()
    checked = set(re.findall(r"\bCD-W\d{3}\b", re.sub(r"#.*", "", (ROOT / "posting" / "geprueft.txt").read_text())))
    print(f"{len(src['websites'])} Websites, {len(data['posts'])} Showcase-Posts (Stand quellen.json: {src.get('abgerufen')})")
    for w in src["websites"]:
        mine = [p for p in data["posts"] if p["website"] == w["slug"]]
        flag = f"  GESPERRT: {w['gesperrt']}" if w.get("gesperrt") else ""
        print(f"  {w['slug']:<26} {len(mine)} Posts, Farbe {(w.get('farbe') or {}).get('hintergrund', '-')}{flag}")
        for p in mine:
            state = ("freigegeben" if p["id"] in checked else "wartet auf Freigabe") + \
                    (f", aufgenommen {p['aufnahme']}" if p.get("aufnahme") else ", nicht aufgenommen") + \
                    (f", gesperrt: {p['gesperrt']}" if p.get("gesperrt") else "")
            print(f"    {p['id']} {p['seite']:<28} {state}")


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Coday Showcase)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, ""
    except OSError as err:
        return None, str(err)


def cmd_abgleich(args):
    status, html = fetch(WORK_URL)
    if status != 200:
        sys.exit(f"{WORK_URL} nicht erreichbar ({status}). Nichts geändert.")
    live = sorted(set(re.findall(r'href="/de/work/([a-z0-9-]+)"', html)))
    src = sources()
    known = {w["slug"] for w in src["websites"]}
    new, gone = [s for s in live if s not in known], [s for s in known if s not in live]
    report = {"neu": new, "entfernt": gone, "nicht_erreichbar": [], "gesperrt_neu": [], "wieder_frei": []}
    for w in src["websites"]:
        if w["slug"] in gone and not w.get("gesperrt"):
            w["gesperrt"] = f"Referenz am {dt.date.today()} nicht mehr auf /de/work"
            report["gesperrt_neu"].append(w["slug"])
        offline = (w.get("gesperrt") or "").startswith("Live-Website am")
        if w.get("live_url") and (not w.get("gesperrt") or offline) and not w.get("ausgenommen"):
            code, _ = fetch(w["live_url"])
            if (code is None or code >= 400) and not offline:
                report["nicht_erreichbar"].append(f"{w['slug']} ({code})")
                w["gesperrt"] = f"Live-Website am {dt.date.today()} nicht erreichbar ({code})"
                report["gesperrt_neu"].append(w["slug"])
            elif code == 200 and offline and w["slug"] not in gone:
                w["gesperrt"] = None  # nur die Sperre wegen Nichterreichbarkeit hebt sich von selbst auf
                report["wieder_frei"].append(w["slug"])
    if args.schreiben and (report["gesperrt_neu"] or report["wieder_frei"]):
        save(SOURCES, src)
    print(json.dumps(report, ensure_ascii=False, indent=1))


def media_dir(args):
    s = load(SETTINGS)
    return Path(os.path.expanduser(args.ziel or s.get("showcase_medien_ordner", "~/Marketing-Bilder/Coday/showcase")))


def cmd_aufnehmen(args):
    data, src = posts(), sources()
    ids = [p["id"] for p in data["posts"] if not p.get("gesperrt")] if args.alle else args.ids
    ids = ids[:args.max] if args.max else ids
    out_dir = media_dir(args)
    out_dir.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="showcase-"))
    done, failed = [], []
    for pid in ids:
        post = next((p for p in data["posts"] if p["id"] == pid), None)
        if not post:
            failed.append(f"{pid}: unbekannt")
            continue
        site = next(w for w in src["websites"] if w["slug"] == post["website"])
        if site.get("gesperrt") or post.get("gesperrt"):
            failed.append(f"{pid}: gesperrt")
            continue
        if FORBIDDEN.search(urllib.parse.urlsplit(post["url"]).path):
            failed.append(f"{pid}: verbotene Seite ({post['url']})")
            continue
        prefix = work / pid
        res = subprocess.run(["node", str(CAPTURE), post["url"], str(prefix)], capture_output=True, text=True,
                             timeout=300)
        cap = Path(f"{prefix}.json")
        info = load(cap) if cap.exists() else {"ok": False, "fehler": [res.stderr[-300:]]}
        if not info.get("ok"):
            failed.append(f"{pid}: Aufnahme gescheitert ({info.get('status')}, {'; '.join(info.get('fehler', []))[:200]})")
            continue
        farbe = site.get("farbe") or {}
        if not (farbe.get("fest") and farbe.get("hintergrund")) and (post["seite"] == "Startseite"
                                                                     or not farbe.get("hintergrund")):
            color, source = pick_color(info.get("theme_rgb") or info.get("theme_color"), info.get("knopf_farben", []),
                                       info.get("header_farbe"))
            site["farbe"] = {"hintergrund": color, "text": text_color(color), "quelle": source, "fest": False}
        color = site["farbe"]["hintergrund"]
        name, sub = site["kunde"], subtitle(post, site)
        result = {}
        for fmt in ("9x16", "4x5"):
            w = LAYOUTS[fmt]["window"][2]
            parts = stitch(cap, w)
            mp4 = out_dir / f"{pid}-{fmt}.mp4"
            jpg = out_dir / f"{pid}-4x5.jpg" if fmt == "4x5" else None
            result[fmt] = render(fmt, parts, color, name, sub, info.get("final_url") or post["url"], mp4, jpg)
        post.update(aufnahme=dt.date.today().isoformat(), dauer_s={k: v["dauer_s"] for k, v in result.items()},
                    medien={"9x16": f"{pid}-9x16.mp4", "4x5": f"{pid}-4x5.mp4", "bild": f"{pid}-4x5.jpg"},
                    groesse={k: v["bytes"] for k, v in result.items()},
                    aufnahme_info={"cookie": info.get("cookie"), "ausgeblendet": info.get("ausgeblendet"),
                                   "seiten_hoehe": info.get("seiten_hoehe"), "schnitt": result["9x16"]["schnitt"]})
        done.append(f"{pid} ({result['9x16']['dauer_s']} s, {result['9x16']['bytes'] // 1024} KB / "
                    f"{result['4x5']['bytes'] // 1024} KB, Cookie: {info.get('cookie')})")
        save(POSTS, data)
        save(SOURCES, src)
    shutil.rmtree(work, ignore_errors=True)
    print(json.dumps({"aufgenommen": done, "fehler": failed, "ordner": str(out_dir)}, ensure_ascii=False, indent=1))


def cmd_bilder(args):
    out_dir = media_dir(args)
    dest = Path(args.nach or tempfile.mkdtemp(prefix="showcase-bilder-"))
    dest.mkdir(parents=True, exist_ok=True)
    made, durations = [], {p["id"]: p.get("dauer_s") or {} for p in posts()["posts"]}
    for pid in args.ids:
        for fmt in ("9x16", "4x5"):
            mp4 = out_dir / f"{pid}-{fmt}.mp4"
            if not mp4.exists():
                continue
            dur = float(durations.get(pid, {}).get(fmt, 12))
            for label, t in (("anfang", 0.5), ("mitte", dur / 2), ("ende", max(0, dur - 0.4))):
                png = dest / f"{pid}-{fmt}-{label}.png"
                subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1",
                                "-vf", "scale=iw/2:-1", str(png)], check=True)
                made.append(str(png))
    print("\n".join(made))


def cmd_neuaufnahme(args):
    plan = load(PLAN) if PLAN.exists() else {}
    ids = plan.get("firmen", {}).get("coday", {}).get("neuaufnahme", [])
    print(json.dumps({"neu_aufnehmen": ids}, ensure_ascii=False))


def next_ids(data, n):
    used = [int(p["id"][4:]) for p in data["posts"]]
    start = max(used, default=0) + 1
    return [f"CD-W{i:03d}" for i in range(start, start + n)]


def cmd_neu(args):
    data, site = posts(), site_of(args.slug)
    pages = [("Startseite", site["live_url"])] + [tuple(x.split("=", 1)) for x in args.seiten]
    bad = [u for _, u in pages if FORBIDDEN.search(urllib.parse.urlsplit(u).path)]
    if bad:
        sys.exit(f"Verbotene Seiten (Impressum, Datenschutz, Login …): {bad}")
    have = {p["url"] for p in data["posts"]}
    pages = [(n, u) for n, u in pages if u not in have]
    for pid, (name, url) in zip(next_ids(data, len(pages)), pages):
        data["posts"].append({"id": pid, "website": site["slug"], "kunde": site["kunde"],
                              "domain": display_domain(site["live_url"]), "seite": name, "url": url,
                              "case_study": site["case_study"], "texte": [], "hashtags": "", "alt": "",
                              "gesperrt": None})
        print(pid, name, url)
    save(POSTS, data)


def cmd_texte(args):
    data = posts()
    post = next((p for p in data["posts"] if p["id"] == args.id), None)
    if not post:
        sys.exit(f"Unbekannte ID {args.id}")
    if post.get("texte") and not args.ersetzen:
        sys.exit("Der Post hat schon Texte; bestehende Texte nur mit --ersetzen ändern (nicht in geplanten Läufen).")
    new = json.loads(sys.stdin.read() if args.datei == "-" else Path(args.datei).read_text(encoding="utf-8"))
    problems = check_texts(new)
    if problems:
        sys.exit("Nichts geändert:\n" + "\n".join(problems))
    post.update(texte=new["texte"], hashtags=new["hashtags"],
                alt=new.get("alt") or f"{post['seite']} von {post['domain']} im Browserfenster, Referenz von Coday")
    save(POSTS, data)
    print(f"{args.id}: Texte gesetzt")


def page_text(html):
    """Sichtbarer Text einer Seite, Zeile für Zeile (ohne Skripte und Styles)."""
    import html as h
    body = re.sub(r"<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>", "", html, flags=re.S)
    return [x.strip() for x in h.unescape(re.sub(r"<[^>]+>", "\n", body)).splitlines() if x.strip()]


def candidates(live):
    """Unterseiten einer Live-Website aus sitemap.xml (auch über robots.txt) und den Links der Startseite, ohne
    verbotene Seiten."""
    base = "{0.scheme}://{0.netloc}".format(urllib.parse.urlsplit(live))
    urls = set()
    status, robots = fetch(base + "/robots.txt")
    maps = re.findall(r"(?im)^sitemap:\s*(\S+)", robots or "") or [base + "/sitemap.xml"]
    seen = 0
    while maps and seen < 6:
        seen += 1
        code, xml = fetch(maps.pop(0))
        if code != 200:
            continue
        locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml)
        maps += [u for u in locs if u.endswith(".xml")]
        urls |= {u for u in locs if not u.endswith(".xml")}
    code, home = fetch(live)
    for href in re.findall(r'href="([^"#]+)"', home or ""):
        u = urllib.parse.urljoin(live, href)
        if urllib.parse.urlsplit(u).netloc == urllib.parse.urlsplit(live).netloc:
            urls.add(u.split("?")[0])
    keep = sorted(u for u in urls if not FORBIDDEN.search(urllib.parse.urlsplit(u).path)
                  and not re.search(r"\.(jpg|jpeg|png|webp|avif|svg|css|js|ico|xml|txt|woff2?|ttf|otf)$|/_next/|/wp-|"
                                    r"/(blog|journal|ratgeber|news|magazin)/[^/]+", u, re.I))
    return keep


def cmd_lesen(args):
    """Material für eine neue Referenz: Text der Case Study, Live-Link und Unterseiten-Kandidaten."""
    url = f"{WORK_URL}/{args.slug}"
    code, html = fetch(url)
    if code != 200:
        sys.exit(f"{url}: HTTP {code}")
    lines = page_text(html)
    start = next((i for i, x in enumerate(lines) if x == "Referenz"), 0)
    end = next((i for i, x in enumerate(lines) if x.startswith("Ähnliches Projekt")), len(lines))
    live = re.search(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(?:(?!</a>).)*Live-Website ansehen', html, re.S)
    print(f"CASE STUDY {url}\nLIVE-LINK {live.group(1) if live else 'keiner gefunden'}\n")
    print("\n".join(lines[start:end]))
    if live:
        print("\nUNTERSEITEN-KANDIDATEN (ohne Impressum, Datenschutz, Login …):")
        for u in candidates(live.group(1))[:80]:
            print(u)


REQUIRED = ("slug", "case_study", "kunde", "titel", "branche", "live_url", "seiten")


def cmd_quelle(args):
    """Eine neue Referenz in quellen.json eintragen (JSON von stdin oder Datei), mit Prüfung."""
    entry = json.loads(sys.stdin.read() if args.datei == "-" else Path(args.datei).read_text(encoding="utf-8"))
    src = sources()
    missing = [k for k in REQUIRED if not entry.get(k)]
    problems = [f"fehlt: {', '.join(missing)}"] if missing else []
    if entry.get("slug") in {w["slug"] for w in src["websites"]}:
        problems.append(f"{entry['slug']} steht schon in quellen.json (bestehende Einträge nicht überschreiben)")
    if entry.get("case_study") != f"{WORK_URL}/{entry.get('slug')}":
        problems.append("case_study muss https://www.codayweb.de/de/work/<slug> sein")
    pages = entry.get("seiten") or []
    if not 3 <= len(pages) <= 4 or pages[0].get("name") != "Startseite":
        problems.append("seiten: Startseite zuerst, dazu 2 bis 3 Unterseiten")
    for s in pages:
        if FORBIDDEN.search(urllib.parse.urlsplit(s.get("url", "")).path):
            problems.append(f"verbotene Seite: {s.get('url')}")
        code, _ = fetch(s.get("url", ""))
        if code != 200:
            problems.append(f"nicht erreichbar ({code}): {s.get('url')}")
    if problems:
        sys.exit("Nichts eingetragen:\n" + "\n".join(problems))
    entry.setdefault("abgerufen", dt.date.today().isoformat())
    for s in pages:
        s["gewaehlt"] = True
    entry.update(farbe=None, gesperrt=None, ausgenommen=entry.get("ausgenommen"))
    src["websites"].append(entry)
    save(SOURCES, src)
    print(f"{entry['slug']}: eingetragen. Weiter mit: showcase.py neu {entry['slug']} \"Name=URL\" …")


def cmd_sperren(args):
    """Einen Post (CD-W…) oder eine Website (slug) sperren, mit Grund."""
    data, src = posts(), sources()
    hit = False
    for p in data["posts"]:
        if p["id"] == args.ziel:
            p["gesperrt"], hit = args.grund, True
    for w in src["websites"]:
        if w["slug"] == args.ziel:
            w["gesperrt"], hit = args.grund, True
    if not hit:
        sys.exit(f"Unbekannt: {args.ziel}")
    save(POSTS, data)
    save(SOURCES, src)
    print(f"{args.ziel} gesperrt: {args.grund}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    a = sub.add_parser("abgleich")
    a.add_argument("--schreiben", action="store_true")
    r = sub.add_parser("aufnehmen")
    r.add_argument("ids", nargs="*")
    r.add_argument("--alle", action="store_true")
    r.add_argument("--max", type=int)
    r.add_argument("--ziel")
    b = sub.add_parser("bilder")
    b.add_argument("ids", nargs="+")
    b.add_argument("--ziel")
    b.add_argument("--nach")
    sub.add_parser("neuaufnahme")
    n = sub.add_parser("neu")
    n.add_argument("slug")
    n.add_argument("seiten", nargs="*", help="Seitenname=URL")
    t = sub.add_parser("texte")
    t.add_argument("id")
    t.add_argument("datei")
    t.add_argument("--ersetzen", action="store_true")
    le = sub.add_parser("lesen")
    le.add_argument("slug")
    qu = sub.add_parser("quelle")
    qu.add_argument("datei")
    sp = sub.add_parser("sperren")
    sp.add_argument("ziel")
    sp.add_argument("grund")
    args = ap.parse_args()
    {"lesen": cmd_lesen, "quelle": cmd_quelle, "sperren": cmd_sperren, "status": cmd_status, "abgleich": cmd_abgleich, "aufnehmen": cmd_aufnehmen, "bilder": cmd_bilder,
     "neuaufnahme": cmd_neuaufnahme, "neu": cmd_neu, "texte": cmd_texte}[args.cmd](args)


if __name__ == "__main__":
    main()
