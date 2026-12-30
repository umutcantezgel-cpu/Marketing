#!/usr/bin/env python3
"""Reels und Story-Bilder (1080x1920) für Tezgel aus echten Fotos der Website.

  python3 tools/reels.py reels <Zielordner> [R1 R2 ...]
  python3 tools/reels.py stories <Zielordner>
"""
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from echte_arbeiten import WEB, eintraege, katalog  # noqa: E402
from orte import karte_svg, lade  # noqa: E402
from reels_daten import FOLGE, REELS_NEU  # noqa: E402

W, H, TOP, FPS = 1080, 1920, 500, 30
# Paare (a>b) sind Vorher und Nachher derselben Baustelle.
REELS = {
    "R1": ("Vorher und nachher: echte Arbeit", ["ref-vorher>ref-nachher|Außentreppe", "nb-080>nb-077|Kellertreppe", "nb-003>nb-004|Treppenhaus", "nb-043>nb-038|Dusche"]),
    "R2": ("Fünf echte Duschen ohne Stufe", ["start-dusche|Glaswand, große Fliesen", "nb-085|Punktablauf in der Mitte", "nb-048|Rinne an der Wand", "nb-026|Dusche unter dem Fenster", "bereich-dusche-streifen-sitzbank|Mit Sitzbank"]),
    "R3": ("Böden mit Muster", ["nb-013|Küche: Achteckmuster", "nb-004|Treppenhaus: Sternmuster", "nb-049|Patchwork", "bad-beleg-1|Bad: Ornamente", "nb-112|Flur: Römischer Verband"]),
    "R4": ("Balkon und Terrasse, neu gefliest", ["ueber-einstieg|Erst abdichten", "start-galerie-3|Dann fliesen", "balkon-stelzlager|Oder Platten auf Stelzlagern", "balkon-einstieg-hell|Helle Terrasse", "nb-078|Dachterrasse"]),
    "R5": ("Treppen, die man gern hochgeht", ["start-beleg-treppe|Anthrazit", "ref-nachher|Terrakotta", "nb-076|Dunkle Kantenprofile", "nb-008|Hauseingang", "kontakt-eingang|Saubere Kanten"]),
    "R6": ("Mosaik und Naturstein von Hand gesetzt", ["nb-102|Ofenwand aus Bruchmosaik", "nb-123|Kamin mit weißem Marmor", "nb-125|Travertin an der Wanne", "nb-110|Runde Mosaikwand", "nb-103|Türrahmen aus Mosaik"]),
    "R7": ("Mut zur Farbe im Bad", ["nb-001|Grüne Marmoroptik", "nb-045|Grüne Stäbchen", "nb-047|Altrosa", "nb-017|Blauer Boden", "badsanierung-einstieg|Blaue Ornamente"]),
    "R8": ("So sieht es vor der Fuge aus", ["nb-093|Klemmen halten alles eben", "nb-098|Nischen in der Duschwand", "entstehung-dusche-1|Schnitte zum Ablauf", "nb-095|Ausschnitte fürs WC", "nb-094|Fischgrät an der Wand"]),
    # Tipp-Reels: Foto|Überschrift|Satz (Aussagen von tezgel.de)
    "R9": ("Nische in der Dusche: fünf Tipps", ["nb-098|Früh entscheiden|Am einfachsten geht es in einer Vorwand.", "nb-026|Auf die Fugen abstimmen|So bleiben keine schmalen Reststücke.", "nb-048|Nicht unter die Kopfbrause|Sonst stehen die Flaschen im Wasser.", "nb-082|Gut erreichbar|Zwischen Hüfte und Schulter.", "nb-090|Die Kante schützen|Zum Beispiel mit einem Metallprofil."]),
    "R10": ("Treppe fliesen: fünf Tipps", ["start-beleg-treppe|Jede Stufe einzeln messen|Treppen haben Maßabweichungen.", "kontakt-eingang|Die Kante schützen|Ein Profil beugt Abplatzungen vor.", "nb-076|Stufen gut sichtbar machen|Zum Beispiel mit dunklen Profilen.", "ref-nachher|Matt statt glänzend|Matte Fliesen geben mehr Halt.", "nb-008|Draußen: frostfest|Und das Wasser muss ablaufen können."]),
    "R11": ("Große Fliesen: darauf kommt es an", ["nb-093|Der Boden muss eben sein|Große Platten gleichen nichts aus.", "nb-091|Klemmen halten die Höhe|Bis der Kleber fest ist.", "nb-061|Weniger Fugen|Der Raum wirkt ruhiger.", "nb-046|Auch in der Dusche|Weniger Fugen heißt weniger putzen.", "nb-058|Ganz ohne Fugen geht es nicht|Am Rand müssen sie bleiben."]),
    "R12": ("Welches Muster passt zu Ihnen?", ["nb-054|Gerade Fugen|Ruhig und klar.", "start-galerie-3|Versetzt|Klassisch und lebendig.", "nb-094|Fischgrät|Ausdrucksstark, auch an der Wand.", "nb-112|Römischer Verband|Mehrere Formate, ein Muster.", "nb-038|Schräg verlegt|Lässt schmale Räume breiter wirken."]),
    "R13": ("Duschrinne oder Punktablauf?", ["nb-085|Punktablauf|Gefälle von allen Seiten.", "nb-031|Diagonale Schnitte|So findet das Wasser zum Ablauf.", "nb-038|Mosaik passt gut dazu|Kleine Steine folgen dem Gefälle.", "nb-048|Duschrinne|Gefälle in eine Richtung.", "nb-026|Große Fliesen laufen durch|Die Fläche wirkt ruhiger."]),
    "R14": ("Marmor oder Marmoroptik?", ["nb-123|Echter Marmor|Jeder Stein ist ein Unikat.", "referenzen-einstieg|Marmoroptik in Weiß|Eine Fliese, einfacher zu pflegen.", "nb-070|In Schwarz|Dunkel mit heller Äderung.", "nb-001|In Grün|Eine Wand als Blickfang.", "nb-017|In Blau|Hier auf dem Boden."]),
    "R15": ("Kleines Bad: fünf Ideen", ["nb-064|Größere Fliesen nehmen|Weniger Fugen, mehr Ruhe.", "nb-082|Nischen statt Regal|Platz fürs Shampoo, der nicht stört.", "nb-101|Eine Wand betonen|Hier mit kleinen Stäbchen.", "start-dusche|Glas statt Vorhang|So bleibt der Raum offen.", "nb-022|Die Dachschräge nutzen|Hier passt die Badewanne darunter."]),
    "R16": ("Terrasse und Balkon: fünf Tipps", ["balkon-einstieg-hell|Nur frostfeste Platten|Lassen Sie sich den Nachweis zeigen.", "nb-088|Offene Fugen|Der Regen läuft sofort ab.", "balkon-stelzlager|Platten auf Stelzlagern|Das geht ganz ohne Mörtel.", "nb-078|Auf die Ränder achten|Undicht wird es meist dort.", "start-beleg-terrasse|Griffig bei Regen|Raue Fliesen geben mehr Halt."]),
}
REELS.update(REELS_NEU)
CSS = """@font-face{font-family:A;src:url(%s);font-weight:100 900}*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:A;color:#0f172a;position:relative;overflow:hidden}
.t{position:absolute;inset:0 0 auto 0;height:500px;background:#fff;border-bottom:8px solid #dc2626;padding:130px 64px 0}
.t img{height:96px;display:block;margin-left:-6px}h1{font-size:74px;line-height:1.05;font-weight:740;letter-spacing:-.02em;margin-top:22px;text-wrap:balance}
.c{position:absolute;left:48px;top:548px;background:#fff;padding:16px 26px 18px;font-size:44px;font-weight:650;border-radius:5px}
.c.r{background:#dc2626;color:#fff}.u{position:absolute;left:48px;bottom:360px;background:#0f172a;color:#fff;padding:18px 28px 20px;font-size:46px;font-weight:650;border-radius:5px}
.k{position:absolute;left:48px;right:150px;bottom:370px;background:#fff;border-left:14px solid #dc2626;padding:34px 40px 38px;border-radius:5px}
.k h2{font-size:66px;line-height:1.08;font-weight:740;letter-spacing:-.02em;text-wrap:balance}.k h2 i{font-style:normal;color:#dc2626;margin-right:.32em}.k p{font-size:44px;line-height:1.3;margin-top:14px;font-weight:520;color:#1e2a44;text-wrap:balance}
.e{position:absolute;inset:0;background:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 90px 160px;border-top:24px solid #dc2626}
.e img{width:760px;margin-left:-12px}.e h1{font-size:92px;margin-top:70px}.e p{font-size:58px;line-height:1.4;margin-top:44px;font-weight:560}.e b{color:#dc2626;font-weight:740}"""


def seite(body):
    return f"<!doctype html><meta charset=utf-8><style>{CSS % (WEB / 'src/app/fonts/archivo-variabel.woff2').as_uri()}</style>{body}"


def kopf(titel):
    return f'<div class=t><img src="{(WEB / "public/images/logo/tezgel-logo.png").as_uri()}"><h1>{titel}</h1></div>'


def rendern(tmp, seiten):
    tmp.mkdir(parents=True, exist_ok=True)
    for n, b in seiten.items():
        (tmp / f"{n}.html").write_text(seite(b), encoding="utf-8")
    js = tmp / "r.js"
    js.write_text("""const {chromium}=require('playwright');(async()=>{const[,,d,...n]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});for(const f of n){await p.goto('file://'+d+'/'+f+'.html');
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:d+'/'+f+'.png',omitBackground:true});}await b.close()})()""")
    subprocess.run(["node", str(js), str(tmp), *seiten], check=True)


def foto(pfad):
    im = Image.open(pfad).convert("RGB")
    h = H - TOP
    s = max(W / im.width, h / im.height) * 1.08
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)


def bild(im, k):
    """Ausschnitt mit langsamem Zoom, k von 0 bis 1."""
    h = H - TOP
    z = 1.08 / (1.0 + 0.07 * k)
    w2, h2 = W * z, h * z
    if w2 > im.width or h2 > im.height:
        f = min(im.width / w2, im.height / h2)
        w2, h2 = w2 * f, h2 * f
    x, y = (im.width - w2) / 2, (im.height - h2) / 2
    return im.transform((W, h), Image.AFFINE, (w2 / W, 0, x, 0, h2 / h, y), Image.BICUBIC)


def reel(args):
    rid, ziel = args
    titel, teile = REELS[rid]
    kat, tmp = katalog(), Path(ziel) / f"_{rid}"
    szenen, seiten = [], {"ende": f'<div class=e><img src="{(WEB / "public/images/logo/tezgel-logo.png").as_uri()}"><h1>{"A, B, C oder D? Schreiben Sie es uns" if titel.startswith("A, B") else "Termin vor Ort, kostenfrei"}</h1><p><b>tezgel.de</b><br>06441 / 44 83 567</p></div>'}
    for nr, t in enumerate(teile, 1):
        if t.count("|") == 2:  # Tipp mit Überschrift und Satz
            b, h, satz = t.split("|")
            key = f"s{len(szenen)}"
            if b.startswith("karte:"):  # Orts-Reel: Der Ortsname steht nur über der Karte, nie über einem Foto
                slug = b[6:]
                km = next(x[1] for x in lade() if x[0] == slug)
                rendern(tmp, {"karte": f'<div style="background:#eef0f3;position:absolute;inset:0">{karte_svg(slug, km, 1920, 190 if slug == "friedberg" else 310)}</div>'})
                kat[b] = (tmp / "karte.png",)
                seiten[key] = f"{kopf(titel)}<div class=k><h2>{h}</h2><p>{satz}</p></div>"
                szenen.append((foto(kat[b][0]), key, 2.7, 0.4))
                titel = next((v for k, v in FOLGE.items() if titel.startswith(k + " ")), "Das machen wir für Sie")
                continue
            zahl = f"<i>{nr}</i>" if any(z in titel.lower() for z in ("fünf", "vier dinge")) else ""
            seiten[key] = f"{kopf(titel)}<div class=k><h2>{zahl}{h}</h2><p>{satz}</p></div>"
            szenen.append((foto(kat[b][0]), key, 2.7, 0.4))
            continue
        b, txt = t.split("|")
        q = b.split(">")
        for n, x in enumerate(q):
            chip = [("Vorher", ""), ("Nachher", "r")][n] if len(q) == 2 else (txt, "")
            unten = f"<div class=u>{txt}</div>" if len(q) == 2 else ""
            key = f"s{len(szenen)}"
            seiten[key] = f'{kopf(titel)}<div class="c {chip[1]}">{chip[0]}</div>{unten}'
            dauer = (1.5 if n == 0 else 2.2) if len(q) == 2 else 2.3
            wisch = 0.9 if len(q) == 2 and n == 1 else 0.4
            szenen.append((foto(kat[x][0]), key, dauer, wisch))
    rendern(tmp, seiten)
    lay = {k: Image.open(tmp / f"{k}.png").convert("RGBA") for k in seiten}
    ende = lay["ende"].convert("RGB")

    def frame(i, k):
        im, key, *_ = szenen[i]
        f = Image.new("RGB", (W, H), "white")
        f.paste(bild(im, k), (0, TOP))
        f.paste(lay[key], (0, 0), lay[key])
        return f

    out = Path(ziel) / f"{rid}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                           "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    n = len(szenen)
    for i in range(n + 1):
        if i == n:
            dauer, wisch = 2.6, 0.5
        else:
            dauer, wisch = szenen[i][2:]
        nf, nw = round(dauer * FPS), 0 if i == 0 else round(wisch * FPS)
        for f in range(nf + nw):
            k = f / (nf + nw)
            neu = ende if i == n else frame(i, k)
            if f < nw:
                e = (f + 1) / nw
                e = e * e * (3 - 2 * e)
                alt = frame(i - 1, 1.0)
                x = round(W * e)
                y0 = 0 if i == n else TOP
                alt.paste(neu.crop((0, y0, x, H)), (0, y0))
                if x < W:
                    alt.paste((220, 38, 38), (x, y0, min(W, x + 8), H))
                neu = alt
            ff.stdin.write(neu.tobytes())
    ff.stdin.close()
    ff.wait()
    return str(out)


def main():
    art, ziel = sys.argv[1], Path(sys.argv[2]).resolve()
    ziel.mkdir(parents=True, exist_ok=True)
    if art == "reels":
        ids = sys.argv[3:] or list(REELS)
        with ProcessPoolExecutor(4) as ex:
            for r in ex.map(reel, [(i, str(ziel)) for i in ids]):
                print(r, flush=True)
    else:
        kat = katalog()
        es = [e for e in eintraege() if len(e["quellen"]) == 1]
        rendern(ziel / "_s", {e["id"]: f'{kopf(e["titel"])}<div class=c>Echte Arbeit</div><div class=u>Mehr auf tezgel.de</div>' for e in es})
        for e in es:
            f = Image.new("RGB", (W, H), "white")
            f.paste(bild(foto(kat[e["quellen"][0]][0]), 0.5), (0, TOP))
            o = Image.open(ziel / "_s" / f"{e['id']}.png").convert("RGBA")
            f.paste(o, (0, 0), o)
            f.save(ziel / f"{e['id']}-story.jpg", quality=88)
        print(len(es), "Stories")


if __name__ == "__main__":
    main()
