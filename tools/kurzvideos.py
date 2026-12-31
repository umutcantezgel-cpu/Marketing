#!/usr/bin/env python3
"""Kurzvideos (1080x1920, etwa 7 Sekunden) aus den Fotos „Echte Arbeit“: Vollbild mit Kamerafahrt, kurzer Text, eigene Musik.

  python3 tools/kurzvideos.py <Zielordner> [EA-47 EA-48 ...]
  python3 tools/kurzvideos.py eintragen EA-47=BUFFERID ...      nach posting/kurzvideos.json

Warum so: Instagram zeigt Reels seltener, die stumm sind, einen Rand haben, unscharf sind oder fast nur aus Text bestehen
(about.instagram.com, „Instagram Ranking Explained“). Einzelbilder kamen bis 31.12. auf 18 Aufrufe, Videos auf 114.
Die Musik rechnet dieses Skript selbst aus Tönen aus, es gibt also keine fremden Rechte.
Fotos: Ausschnitt wie auf tezgel.de. Gibt es das Original im Website-Repo, wird genau dieser Ausschnitt daraus geholt (schärfer), nie mehr als auf der Website zu sehen ist.
Braucht numpy und opencv-python-headless.
"""
import json
import subprocess
import sys
import wave
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from echte_arbeiten import ROOT, WEB, eintraege, katalog  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
DAUER, TEXT_AB, ENDE_AB = 7.2, 1.5, 5.4
ORIG = WEB / "_werkstatt/bilder/neue-bilder-2026-10-31"
SATZ = dict(z.split("|") for z in """
47|Bruchmosaik fasst die Türöffnung ein. Fertig gibt es das in keinem Baumarkt.
48|Rinne unter dem Fenster, weiße Nische in der Trennwand.
49|Ein helles Aluprofil schützt die Plattenkanten.
50|Wer Farbe mag, bekommt Farbe: Marmoroptik in Blau.
51|Boden und Bank tragen dasselbe Mosaik.
52|Graue Steinoptik bis zur halben Wand, darüber Putz.
53|Wandfliesen in Metalloptik. Hier noch im Bau.
54|Sauber bis in die schrägen Ecken geschnitten.
55|Streifen, Boden und Sitzbank im selben Ton.
56|Große beige Fliesen. Klein, aber jeden Tag im Blick.
57|Dazu ein Boden in warmem Braun.
58|Der Boden in brauner Marmoroptik liegt in einer Fläche.
59|Ornamentfliesen in Schwarz und Beige geben dem Bad Charakter.
60|Hier entscheidet sich, ob das Wasser später richtig abläuft.
61|Jede Reihe ist um eine halbe Fliese versetzt.
62|Mosaikstreifen, Mosaikboden und Duschrinne hinter Glas.
63|Eine Trennwand mit zwei Nischen teilt das Bad.
64|Das blaue Dichtband sieht später niemand mehr. Es schützt die Ecken vor Wasser.
65|Derselbe Raum, kurz nach dem Verlegen.
66|Erst wenn alles heraus ist, sieht man den echten Untergrund.
67|Große Fliesen in Taupe, dazu ein Boden in Holzoptik.
68|Von oben sieht man, wie gleichmäßig das Muster läuft.
69|Große Fliesen in Betonoptik verbinden beides.
70|Bei Stein ist jedes Stück anders. Deshalb wird vorher ausgelegt.
71|So fällt der Duschboden nur in eine Richtung.
72|Stufen und Podest aus einem Guss.
73|Altes heraus, Estrich frei. Ab hier wird neu aufgebaut.
74|Eine Nische in der Wand statt Flaschen auf dem Wannenrand.
75|Der Sockel ist aus derselben Fliese.
76|Jede Fuge trifft die nächste.
77|Diagonal verlegt, mit Bordüre und gefliester Fensterbank.
78|Passend bis an die Treppe geschnitten.
79|Der Mosaikboden gibt Halt, auch wenn es nass ist.
80|Klemmen halten die Kanten gleich hoch, bis der Kleber fest ist.
81|Rustikale Fliesen in warmen Farben, direkt am Beet.
82|Der Duschboden fällt von allen Seiten zum Ablauf.
83|Er läuft über Wand und Wannenverkleidung.
84|Große helle Fliesen. Der Sockel kommt noch.
85|Travertin, diagonal verlegt, mit dunklem Stein als Rahmen.
86|Ein klarer Kontrast, dazu eine Dusche mit Rinne.
87|Sieht warm aus und verträgt Wasser.
88|Ohne Stufe, mit Duschrinne und gefliester Trennwand.
89|Gerade verlegt, Fuge auf Fuge.
90|Marmoroptik in Blau, dazu weiße Wände.
91|Auch ein kleiner Raum kann etwas hermachen.
92|Metallprofile fassen Nische und Kanten ein.
93|Klassisch und zeitlos, diagonal verlegt.
94|Schmale Fliesen in Anthrazit als Akzent.
""".strip().splitlines())

CSS = """@font-face{font-family:A;src:url(%s);font-weight:100 900}*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:A;color:#fff;position:relative;overflow:hidden}
.o{position:absolute;inset:0 0 auto 0;height:900px;background:linear-gradient(rgba(8,13,28,.78),rgba(8,13,28,.62) 45%%,rgba(8,13,28,0))}
.k{position:absolute;left:64px;right:64px;top:250px}
.c{display:inline-block;background:#dc2626;padding:12px 22px 14px;font-size:38px;font-weight:650;border-radius:5px}
h1{font-size:100px;line-height:1.02;font-weight:760;letter-spacing:-.025em;margin-top:26px;text-wrap:balance}
.s{position:absolute;left:64px;right:170px;bottom:440px;background:#fff;color:#0f172a;border-left:14px solid #dc2626;padding:28px 36px 32px;border-radius:5px;font-size:50px;line-height:1.22;font-weight:600;text-wrap:balance}
.e{position:absolute;inset:0;background:rgba(8,13,28,.74)}
.e div{position:absolute;left:64px;right:64px;top:560px;background:#fff;color:#0f172a;border-radius:8px;border-bottom:14px solid #dc2626;padding:60px 56px 62px}
.e img{width:600px;display:block;margin-left:-8px}.e h2{font-size:76px;line-height:1.05;font-weight:750;letter-spacing:-.02em;margin-top:44px}
.e p{font-size:54px;line-height:1.35;margin-top:26px;font-weight:600}.e b{color:#dc2626}"""


# ---------- Musik ----------
def ton(f, n, abfall, teile):
    t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * abfall * (1 + .55 * (m - 1))) for m, a in teile)


def musik(datei, nr):
    """Ruhige Kalimba mit Fläche, leiser Bass und Besen. Vier Tonarten, zwei Muster, Schluss auf dem Grundton."""
    rng = np.random.default_rng(100 + nr)
    grund = [60, 57, 62, 55][nr % 4]
    takt = DAUER / 6  # sechs Akkorde
    akk = [[0, 4, 7], [-5, -1, 2], [-3, 0, 4], [-7, -3, 0], [-5, -1, 2], [0, 4, 7]]
    if nr % 8 >= 4:
        akk[1], akk[2] = [-3, 0, 4], [-7, -3, 0]
        akk[3] = [2, 5, 9]
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)  # noqa: E731
    n = int(SR * (DAUER + 2))
    trocken, nass = np.zeros((n, 2)), np.zeros((n, 2))

    def dazu(ziel, x, t, laut, pan=0.0):
        i = int(t * SR)
        x = x[:n - i]
        ziel[i:i + len(x), 0] += x * laut * np.sqrt(.5 * (1 - pan))
        ziel[i:i + len(x), 1] += x * laut * np.sqrt(.5 * (1 + pan))

    muster = [[0, 2, 3, 2], [3, 1, 2, 0]][(nr // 2) % 2]
    for a, ak in enumerate(akk):
        t0 = a * takt
        toene = [grund + 12 + x for x in ak] + [grund + 24 + ak[0]]
        letzter = a == len(akk) - 1
        for j, m in enumerate(muster):
            if letzter and j > 1:
                break
            f = hz(toene[m])
            dazu(nass, ton(f, int(SR * 1.6), 3.6, [(1, 1), (2, .16), (3, .22), (5.4, .05)]), t0 + j * takt / 4 + rng.uniform(0, .008), .30 * (1 if j == 0 else .78), [-.35, .1, .35, -.1][j])
        lang = int(SR * takt * (1.7 if letzter else 1.15))
        h = np.minimum(1, np.arange(lang) / (SR * .22)) * np.minimum(1, np.arange(lang)[::-1] / (SR * .3))
        for v, x in enumerate(ak):
            for d in (-.07, .07):
                dazu(nass, h * ton(hz(grund + x + d), lang, 0, [(1, 1), (2, .25), (3, .08)]), t0, .038, d * 6)
        dazu(trocken, ton(hz(grund - 12 + (ak[0] if ak[0] >= -5 else ak[0] + 12) - 12 * (ak[0] > 0)), int(SR * takt * 1.1), 1.8, [(1, 1), (2, .35), (3, .1)]), t0, .20)
        if not letzter:
            for j in (1, 3):  # Besen auf den Zwischenzeiten
                r = np.diff(rng.standard_normal(int(SR * .09) + 2), 2) * np.exp(-np.arange(int(SR * .09)) / SR * 55)
                dazu(trocken, r, t0 + j * takt / 4, .012, .2)
    m = int(SR * 1.3)  # Raumklang
    hall = rng.standard_normal((m, 2)) * np.exp(-np.arange(m) / SR * 5.2)[:, None]
    hall = np.stack([np.convolve(hall[:, c], np.ones(6) / 6, "same") for c in (0, 1)], 1)
    g = n + m
    echo = np.stack([np.fft.irfft(np.fft.rfft(nass[:, c], g) * np.fft.rfft(hall[:, c], g), g)[:n] for c in (0, 1)], 1)
    x = trocken + nass + echo * .035
    x = x[:int(SR * DAUER)]
    aus = int(SR * .5)
    x[-aus:] *= np.linspace(1, 0, aus)[:, None] ** 1.5
    x *= .7 / np.abs(x).max()
    with wave.open(str(datei), "wb") as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


# ---------- Bild ----------
def foto(name, kat):
    """Websiteausschnitt in möglichst hoher Auflösung, Höhe mindestens 1.08 x H."""
    web = cv2.imread(str(kat[name][0]))
    h, b = web.shape[:2]
    zh = round(H * 1.1)
    zb = round(b * zh / h)
    o, art = ORIG / f"{name}.jpg", "Website"
    if o.exists():
        org = cv2.imread(str(o))
        s = cv2.SIFT_create(6000)
        k1, d1 = s.detectAndCompute(cv2.cvtColor(web, cv2.COLOR_BGR2GRAY), None)
        k2, d2 = s.detectAndCompute(cv2.cvtColor(org, cv2.COLOR_BGR2GRAY), None)
        g = [m for m, x in cv2.BFMatcher().knnMatch(d1, d2, k=2) if m.distance < .72 * x.distance]
        if len(g) >= 25:
            p1, p2 = np.float32([k1[m.queryIdx].pt for m in g]), np.float32([k2[m.trainIdx].pt for m in g])
            M, _ = cv2.findHomography(p1, p2, cv2.RANSAC, 2.5)
            if M is not None:
                probe = cv2.warpPerspective(org, M, (b, h), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP)
                x, y = (cv2.GaussianBlur(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY), (0, 0), 2).astype(float) for i in (web, probe))
                corr = np.corrcoef(x.ravel(), y.ravel())[0, 1]
                a, c = np.polyfit(y.ravel(), x.ravel(), 1)  # Helligkeit angleichen, dann örtliche Abweichung (Retusche) suchen
                block = cv2.resize(np.abs(a * y + c - x), (16, 20), interpolation=cv2.INTER_AREA).max()
                if corr > .985 and block < 22:
                    S = np.diag([b / zb, h / zh, 1.0])
                    im = cv2.warpPerspective(org, M @ S, (zb, zh), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
                    f = np.stack([cv2.GaussianBlur(i, (0, 0), 25) for i in (cv2.resize(web, (zb, zh)).astype(np.float32), im.astype(np.float32))])
                    im = np.clip(im * np.clip((f[0] + 4) / (f[1] + 4), .6, 1.7), 0, 255).astype(np.uint8)  # Farben wie auf der Website
                    return im, "Original"
                art = f"Website (Abgleich {corr:.3f}, Block {block:.0f})"
    im = cv2.resize(web, (zb, zh), interpolation=cv2.INTER_LANCZOS4)
    im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 2.2), -.35, 0)
    return im, art


def ausschnitt(im, k, richtung):
    """Kamerafahrt quer übers Foto mit leichtem Zoom, k von 0 bis 1."""
    e = .5 - .5 * np.cos(np.pi * k)
    e = .35 * k + .65 * e
    h, b = im.shape[:2]
    s = H / h * (1.1 - .09 * e)  # 1.1 bis 1.01 Mal Bildhöhe
    s = max(s, W / b, H / h)
    bw, bh = W / s, H / s
    x = (b - bw) * (e if richtung > 0 else 1 - e)
    y = (h - bh) * .5
    return cv2.warpAffine(im, np.float32([[1 / s, 0, x], [0, 1 / s, y]]), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def ueber(f, lage, deck, dy=0):
    if deck <= 0:
        return f
    rgb, a = lage
    if dy:
        rgb, a = np.roll(rgb, dy, 0), np.roll(a, dy, 0)
    a = a * deck
    return (f * (1 - a) + rgb * a)


def video(arg):
    eid, ziel, titel, quellen = arg
    ziel, kat, nr = Path(ziel), katalog(), int(eid[3:])
    tmp = ziel / f"_{eid}"
    tmp.mkdir(parents=True, exist_ok=True)
    paar = len(quellen) == 2
    chips = ["Vorher", "Nachher"] if paar else ["Echte Arbeit"]
    logo = (WEB / "public/images/logo/tezgel-logo.png").as_uri()
    css = CSS % (WEB / "src/app/fonts/archivo-variabel.woff2").as_uri()
    teile = {f"k{i}": f'<div class=o></div><div class=k><span class=c>{c}</span><h1>{titel}</h1></div>' for i, c in enumerate(chips)}
    teile["s"] = f"<div class=s>{SATZ[eid[3:]]}</div>"
    teile["e"] = f'<div class=e><div><img src="{logo}"><h2>Termin vor Ort, kostenfrei</h2><p><b>tezgel.de</b><br>06441 / 44 83 567</p></div></div>'
    for n, b in teile.items():
        (tmp / f"{n}.html").write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>{b}", encoding="utf-8")
    (tmp / "r.js").write_text("""const {chromium}=require('playwright');(async()=>{const[,,d,...n]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});for(const f of n){await p.goto('file://'+d+'/'+f+'.html');
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:d+'/'+f+'.png',omitBackground:true});}await b.close()})()""")
    subprocess.run(["node", str(tmp / "r.js"), str(tmp), *teile], check=True, stdin=subprocess.DEVNULL)
    lage = {}
    for n in teile:
        p = cv2.imread(str(tmp / f"{n}.png"), cv2.IMREAD_UNCHANGED).astype(np.float32)
        lage[n] = (p[..., :3], p[..., 3:] / 255)
    fotos = [foto(q, kat) for q in quellen]
    musik(tmp / "m.wav", nr)
    out = ziel / f"{eid}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", str(tmp / "m.wav"), "-af", "loudnorm=I=-17:TP=-2:LRA=11", "-ar", str(SR), "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    gesamt, w0, w1 = round(DAUER * FPS), 2.0, 2.8  # w0 bis w1: Wischen von Vorher zu Nachher
    weich = lambda t, a, d: float(np.clip((t - a) / d, 0, 1)) ** .6 if t > a else 0.0  # noqa: E731
    text_ab = 3.0 if paar else TEXT_AB
    for i in range(gesamt):
        t = i / FPS
        r = 1 if nr % 2 else -1
        weg = 1 - weich(t, ENDE_AB, .25)  # Texte gehen, bevor das Schlussbild kommt
        if paar:
            f = ausschnitt(fotos[0][0], min(1, t / w1), r).astype(np.float32)
            f = ueber(f, lage["k0"], 1)
            if t >= w0:
                g = ausschnitt(fotos[1][0], (t - w0) / (DAUER - w0), r).astype(np.float32)
                g = ueber(g, lage["k1"], weg)
                e = min(1, (t - w0) / (w1 - w0))
                x = round(W * e * e * (3 - 2 * e))
                f[:, :x] = g[:, :x]
                if x < W:
                    f[:, x:x + 10] = (38, 38, 220)
        else:
            f = ausschnitt(fotos[0][0], t / DAUER, r).astype(np.float32)
            f = ueber(f, lage["k0"], weg)
        d = weich(t, text_ab, .35)
        f = ueber(f, lage["s"], d * weg, round(40 * (1 - d)))
        d = weich(t, ENDE_AB + .1, .4)
        f = ueber(f, lage["e"], d)
        ff.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close()
    ff.wait()
    return f"{out} {[a for _, a in fotos]}"


def main():
    if sys.argv[1] == "eintragen":
        p = ROOT / "posting/kurzvideos.json"
        d = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
        d.update(x.split("=") for x in sys.argv[2:])
        p.write_text(json.dumps(dict(sorted(d.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(len(d), "Kurzvideos")
        return
    ziel = Path(sys.argv[1]).resolve()
    ziel.mkdir(parents=True, exist_ok=True)
    alle = {e["id"]: e for e in eintraege() if e["id"][3:] in SATZ}
    ids = sys.argv[2:] or list(alle)
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(video, [(i, str(ziel), alle[i]["titel"], alle[i]["quellen"]) for i in ids]):
            print(r, flush=True)


if __name__ == "__main__":
    main()
