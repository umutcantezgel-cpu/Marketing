#!/usr/bin/env python3
"""Lange Reels (R…) als Vollbild mit Kamerafahrt und eigener Musik neu bauen. Inhalt und Texte bleiben wie in tools/reels.py und tools/reels_daten.py.

  python3 tools/reels_voll.py <Zielordner> [R145 R171 ...]     ohne Nummern: alle, die auf Instagram oder Facebook noch offen sind
Danach hochladen und mit tools/reels_eintragen.py R145=BUFFERID … eintragen.

Warum: Die ersten Fassungen waren stumm und hatten oben 500 Pixel weißen Balken. Instagram zeigt solche Reels seltener (siehe tools/kurzvideos.py).
Braucht numpy und opencv-python-headless.
"""
import json
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from echte_arbeiten import ROOT, WEB, katalog  # noqa: E402
from kurzvideos import CSS, FPS, H, SR, W, ausschnitt, foto, musik, ueber  # noqa: E402
from orte import KARTE, karte_svg, lade  # noqa: E402
from reels import REELS  # noqa: E402
from reels_daten import FOLGE  # noqa: E402

SZENE, ERSTE, ENDE, WISCH = 2.3, 2.5, 2.1, .35
# Foto|Wort im Text|von|bis: Wohin die Kamera schaut (0 = ganz links, 1 = ganz rechts), damit im Hochformat zu sehen ist, wovon der Text spricht. Erste passende Zeile gilt.
FOKUS = [z.split("|") for z in """badsanierung-einstieg||0|.15
nb-109|D: Beige|.6|1
nb-109|Raute|0|.35
nb-109|Beige an|0|.35
nb-094||0|.3
nb-098||0|.3
nb-117||0|.35
nb-065||.6|1
nb-046||.6|1
nb-045||0|.35
nb-047||.6|1
nb-103||0|.35
nb-102||0|.5
nb-110||0|.4
bad-beleg-4|treifen|0|.3
start-beleg-dusche|osaik|0|.35
start-beleg-terrasse||.5|1
balkon-beleg-anthrazit||.5|1
balkon-beleg-aluprofil||.4|1
start-lage-balkon||0|.35
nb-063|Folie|.6|1
nb-063|Flur|0|.35
nb-120||.5|1
leistungen-einstieg||0|.15""".splitlines()]
# Orts-Reels (seit 31.12.): erst ein Foto mit einer Frage, noch ein Foto, dann die Karte. Mit der Karte am Anfang hatten sie in der Mitte 23 Aufrufe, alle anderen 112.
FANG = {"Badsanierung in": ["Neues Bad geplant?", "So kann Ihr neues Bad aussehen", "Gefällt Ihnen dieses Bad?", "Altes Bad? Das geht schöner"],
        "Balkon und Terrasse in": ["Balkon oder Terrasse neu?", "Gefällt Ihnen das für draußen?", "So kann es bei Ihnen draußen aussehen"],
        "Fliesen verlegen in": ["Neue Fliesen geplant?", "Gefällt Ihnen das für zu Hause?", "So kann es bei Ihnen aussehen"],
        "Fliesenleger in": ["Was dürfen wir für Sie fliesen?", "Neu fliesen? So kann es aussehen", "Gefällt Ihnen das für zu Hause?"]}
BAUSTELLE = {'nb-063'}  # Foto zeigt noch einen Rohbau, dort passt nur „Neue Fliesen geplant?“
FRAGE = "<span class='v r f'>Häufige Frage</span>"  # über den Titeln von R201 bis R240
MEHR = """.f{margin:0 0 26px!important}.o{height:760px}h1{font-size:88px;margin-top:0}
.b{position:absolute;left:64px;right:170px;bottom:440px;background:#fff;color:#0f172a;border-left:14px solid #dc2626;padding:28px 36px 32px;border-radius:5px}
.b h2{font-size:62px;line-height:1.08;font-weight:750;letter-spacing:-.02em;text-wrap:balance}.b h2 i{font-style:normal;color:#dc2626;margin-right:.32em}
.b p{font-size:44px;line-height:1.28;margin-top:12px;font-weight:560;color:#1e2a44;text-wrap:balance}
.v{display:inline-block;margin-top:26px;background:#0f172a;padding:12px 22px 14px;font-size:42px;font-weight:650;border-radius:5px}.v.r{background:#dc2626}
.hell .o{height:560px;background:linear-gradient(#eef0f3 78%,rgba(238,240,243,0))}.hell h1{color:#0f172a;text-shadow:none}"""


def offen():
    s, r = (json.loads((ROOT / "posting" / n).read_text(encoding="utf-8")) for n in ("stand.json", "reels.json"))
    return [k for k in r if k not in s["feed"] or k not in s["facebook"]]


def bilder(tmp, teile):
    css = CSS % (WEB / "src/app/fonts/archivo-variabel.woff2").as_uri() + MEHR
    for n, b in teile.items():
        (tmp / f"{n}.html").write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>{b}", encoding="utf-8")
    (tmp / "r.js").write_text("""const {chromium}=require('playwright');(async()=>{const[,,d,...n]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});for(const f of n){await p.goto('file://'+d+'/'+f+'.html');
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:d+'/'+f+'.png',omitBackground:true});}await b.close()})()""")
    subprocess.run(["node", str(tmp / "r.js"), str(tmp), *teile], check=True, stdin=subprocess.DEVNULL)


def hoehe(ort, km):
    """Verschiebt die Karte so, dass Aßlar und der Ort zwischen Überschrift und Kasten liegen."""
    s, zy = (3300, 50.553) if km <= 10 else (1500, 50.566)
    y = [425 - (KARTE[o][1] - zy) * s for o in ("asslar", ort)]
    return round(890 - sum(y) / 2)


def lage(tmp, n):
    p = cv2.imread(str(tmp / f"{n}.png"), cv2.IMREAD_UNCHANGED).astype(np.float32)
    return p[..., :3], p[..., 3:] / 255


def szenen_aus(rid):
    """Liste aus (Foto oder karte:ort, Kopf-HTML, Kasten-HTML, Dauer)"""
    titel, teile = REELS[rid]
    voll, r = titel, []
    for nr, t in enumerate(teile, 1):
        q = t.split("|")
        if len(q) == 3:
            zahl = f"<i>{nr}</i>" if any(z in titel.lower() for z in ("fünf", "vier dinge")) else ""
            r.append([q[0], f"{FRAGE if 201 <= int(rid[1:]) <= 240 else ''}<h1>{titel}</h1>", f"<h2>{zahl}{q[1]}</h2><p>{q[2]}</p>", SZENE])
            if q[0].startswith("karte:"):  # Der Ortsname steht nur über der Karte, nie über einem Foto
                titel = next((v for k, v in FOLGE.items() if titel.startswith(k + " ")), "Das machen wir für Sie")
        elif ">" in q[0]:
            for x, (chip, art, d) in zip(q[0].split(">"), (("Vorher", "", 1.5), ("Nachher", "r", 1.9))):
                r.append([x, f"<h1>{titel}</h1><span class='v {art}'>{chip}</span>", f"<h2>{q[1]}</h2>", d])
        else:
            r.append([q[0], f"<h1>{titel}</h1>", f"<h2>{q[1]}</h2>", 2.0])
    if r[0][0].startswith("karte:"):
        fang = next(v for k, v in FANG.items() if voll.startswith(k + " "))
        karte, a, b, c = r[:4]
        a[1] = f"<h1>{fang[0 if a[0] in BAUSTELLE else int(rid[1:]) % len(fang)]}</h1>"
        r = [a, b, karte, c]
    r[0][3] = max(r[0][3], ERSTE)
    return voll, r


def gerichtet(im, name, text):
    """Schneidet das Foto so zu, dass die Kamerafahrt nur über den passenden Teil läuft."""
    for n, wort, a, b in FOKUS:
        if n == name and wort in text and im.shape[1] > 1300:
            r = im.shape[1] - 1180
            return im[:, round(float(a) * r):round(float(b) * r) + 1180]
    return im


def video(arg):
    rid, ziel = arg
    ziel, kat, nr = Path(ziel), katalog(), int(rid[1:])
    tmp, lager = ziel / f"_{rid}", ziel / "_fotos"
    tmp.mkdir(parents=True, exist_ok=True)
    titel, sz = szenen_aus(rid)
    frage = "A, B, C oder D? Schreiben Sie es uns" if titel.startswith("A, B") else "Termin vor Ort, kostenfrei"
    teile = {"e": f'<div class=e><div><img src="{(WEB / "public/images/logo/tezgel-logo.png").as_uri()}"><h2>{frage}</h2><p><b>tezgel.de</b><br>06441 / 44 83 567</p></div></div>'}
    for i, (b, kopf, kasten, _) in enumerate(sz):
        teile[f"k{i}"], teile[f"b{i}"] = f"<div class={'hell' if b.startswith('karte:') else 'foto'}><div class=o></div><div class=k>{kopf}</div></div>", f"<div class=b>{kasten}</div>"
        if b.startswith("karte:"):
            km = next(x[1] for x in lade() if x[0] == b[6:])
            teile["karte"] = f'<div style="background:#eef0f3;position:absolute;inset:0">{karte_svg(b[6:], km, 1920, hoehe(b[6:], km))}</div>'
    bilder(tmp, teile)
    fotos = [cv2.imread(str(tmp / "karte.png")) if b.startswith("karte:") else gerichtet(np.load(lager / f"{b}.npy"), b, k) for b, _, k, _ in sz]
    kopf, kasten, ende = [lage(tmp, f"k{i}") for i in range(len(sz))], [lage(tmp, f"b{i}") for i in range(len(sz))], lage(tmp, "e")
    start = np.cumsum([0] + [s[3] for s in sz])
    gesamt = float(start[-1]) + ENDE
    musik(tmp / "m.wav", nr, gesamt)
    out = ziel / f"{rid}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", str(tmp / "m.wav"), "-af", "loudnorm=I=-17:TP=-2:LRA=11", "-ar", str(SR), "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    weich = lambda t, a, d: float(np.clip((t - a) / d, 0, 1)) ** .6 if t > a else 0.0  # noqa: E731
    n = len(sz)

    def szene(i, t):
        lang = sz[i][3] + WISCH + (ENDE if i == n - 1 else 0)
        k = min(1, (t - start[i]) / lang)
        f = fotos[i].astype(np.float32) if sz[i][0].startswith("karte:") else ausschnitt(fotos[i], k, 1 if (i + nr) % 2 else -1).astype(np.float32)
        weg = 1 - weich(t, start[n], .25)
        f = ueber(f, kopf[i], weg)
        d = 1 if i == 0 else weich(t, start[i] + .15, .3)
        return ueber(f, kasten[i], d * weg, round(40 * (1 - d)))

    for j in range(round(gesamt * FPS)):
        t = j / FPS
        i = min(n - 1, int(np.searchsorted(start, t + 1e-6, "right")) - 1)
        f = szene(i, t)
        if i and t < start[i] + WISCH:
            e = (t - start[i] + 1 / FPS) / WISCH
            x = round(W * min(1, e * e * (3 - 2 * e)))
            if x < W:
                a = szene(i - 1, t)
                f[:, x:] = a[:, x:]
                f[:, x:x + 10] = (38, 38, 220)
        f = ueber(f, ende, weich(t, start[n] + .1, .35))
        ff.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close()
    ff.wait()
    return f"{out} {gesamt:.1f}s"


def lagern(arg):
    b, lager = arg
    p = Path(lager) / f"{b}.npy"
    if not p.exists():
        im, art = foto(b, katalog())
        np.save(p, im)
        return f"{b}: {art} {im.shape[1]}x{im.shape[0]}"


def main():
    ziel = Path(sys.argv[1]).resolve()
    (ziel / "_fotos").mkdir(parents=True, exist_ok=True)
    ids = sys.argv[2:] or offen()
    namen = sorted({b for r in ids for b, *_ in szenen_aus(r)[1] if not b.startswith("karte:")})
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(lagern, [(b, str(ziel / "_fotos")) for b in namen]):
            if r:
                print(r, flush=True)
        for r in ex.map(video, [(i, str(ziel)) for i in ids]):
            print(r, flush=True)


if __name__ == "__main__":
    main()
