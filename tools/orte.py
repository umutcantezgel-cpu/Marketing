#!/usr/bin/env python3
"""Wisch-Posts zu den 13 Orten auf tezgel.de/standorte (Kennung OR-01 bis OR-13).

  python3 tools/orte.py            Texte nach posting/orte.json
  python3 tools/orte.py bilder TMP zusätzlich Bilder (1080x1350) und PDF nach Tezgel/orte/
Seite 1 zeigt eine Karte statt eines Fotos: Von keinem Foto ist der Ort bestätigt, deshalb steht nie ein Ortsname auf einem Foto.
Entfernungen und Ortsteile stammen von der Website (src/lib/maps/getMapEmbedUrl.ts, src/inhalte/orte-eigen.ts).
"""
import json
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from echte_arbeiten import ROOT, SITE, WEB, katalog  # noqa: E402
from wissen import CSS  # noqa: E402

# Slug: Name, Breite, Länge, Seite der Beschriftung
KARTE = {"asslar": ("Aßlar", 50.5900, 8.4600, "l"), "wetzlar": ("Wetzlar", 50.5607, 8.5046, "r"), "giessen": ("Gießen", 50.5873, 8.6755, "r"),
         "marburg": ("Marburg", 50.8022, 8.7668, "l"), "limburg": ("Limburg", 50.3837, 8.0583, "r"), "bad-nauheim": ("Bad Nauheim", 50.3664, 8.7424, "r"),
         "friedberg": ("Friedberg", 50.3353, 8.7561, "r"), "butzbach": ("Butzbach", 50.4344, 8.6708, "l"), "herborn": ("Herborn", 50.6833, 8.3000, "r"),
         "dillenburg": ("Dillenburg", 50.7397, 8.2867, "r"), "haiger": ("Haiger", 50.7425, 8.2047, "l"), "braunfels": ("Braunfels", 50.5144, 8.3889, "l"),
         "solms": ("Solms", 50.5408, 8.4072, "l")}
# Leistung: Überschrift, Satz (sinngleich mit der Website)
LEISTUNG = {
    "bad": ("Bad erneuern", "Aus dem alten Bad wird ein neues, von der Abdichtung bis zur letzten Fuge."),
    "dusche": ("Dusche ohne Stufe", "Flacher Einstieg, Gefälle zum Ablauf und Abdichtung unter den Fliesen."),
    "gross": ("Große Fliesen", "Wenige Fugen, ruhige Fläche. Dafür machen wir den Untergrund vorher eben."),
    "treppe": ("Treppe und Hauseingang", "Innen und außen, mit sauberen Kanten an jeder Stufe."),
    "terrasse": ("Terrasse", "Platten für draußen, auf Wunsch auf Stelzlagern. Regen läuft darunter ab."),
    "balkon": ("Balkon", "Gefälle vom Haus weg, Abdichtung und ein neuer Belag."),
    "stein": ("Naturstein und Marmor", "Für Wand, Boden und Kamin. Wir beraten zu Stein, Fugen und Pflege."),
    "wohnen": ("Küche und Wohnraum", "Ein Boden, der viel aushält und leicht zu wischen ist."),
    "fugen": ("Fugen und Reparatur", "Einzelne Fliesen tauschen, Fugen erneuern. Fotos per WhatsApp helfen vorab."),
    "dicht": ("Abdichtung unter den Fliesen", "Damit kein Wasser in Wand und Boden zieht. Im Bad nach DIN 18534."),
    "grund": ("Untergrund vorbereiten", "Wir prüfen den Boden und gleichen ihn aus, bevor die Fliesen kommen."),
}
# Slug | km ab Aßlar | Zeile auf der Karte | Satz im Text | Leistung:Foto, dreimal | Hashtags
DATEN = """
wetzlar|5|Gleich nebenan: unser Lager liegt im Dillfeld|Unser Betrieb sitzt in Aßlar, direkt neben Wetzlar. Unser Lager liegt im Dillfeld in Wetzlar.|bad:nb-083 dusche:nb-026 treppe:nb-077|#wetzlar #badsanierungwetzlar #lahndill
giessen|25|Etwa 25 km von unserem Betrieb in Aßlar|Wir arbeiten in Gießen und in den Stadtteilen, zum Beispiel in Kleinlinden und Wieseck.|bad:nb-022 wohnen:nb-061 terrasse:nb-088|#gießen #giessen #badsanierunggießen
herborn|20|Etwa 20 km von unserem Betrieb in Aßlar|Wir arbeiten in Herborn, Sinn, Merkenbach und im Dilltal.|bad:start-bad gross:nb-093 balkon:nb-074|#herborn #sinn #dilltal #lahndill
asslar|0|Hier ist unser Betrieb|Hier in Aßlar ist unser Betrieb. Von hier aus fahren wir zu Ihnen.|dusche:start-dusche gross:nb-054 balkon:start-galerie-3|#aßlar #asslar #lahndill
marburg|40|Etwa 40 km von unserem Betrieb in Aßlar|Auch in Marburg und im Landkreis Marburg-Biedenkopf sind wir für Sie da.|bad:nb-086 dicht:ueber-einstieg terrasse:balkon-einstieg-hell|#marburg #badsanierungmarburg #marburgbiedenkopf
solms|8|Etwa 8 km von unserem Betrieb in Aßlar|Wir sind schnell bei Ihnen in Solms, Burgsolms und Oberbiel.|gross:nb-063 fugen:nb-053 terrasse:balkon-stelzlager|#solms #burgsolms #oberbiel #lahndill
dillenburg|25|Etwa 25 km von unserem Betrieb in Aßlar|In Dillenburg machen wir Bäder ohne Barrieren, Treppen und Reparaturen.|dusche:barrierefrei-beleg-1 treppe:nb-076 fugen:nb-049|#dillenburg #barrierefreiesbad #lahndill
limburg|35|Etwa 35 km von unserem Betrieb in Aßlar|Wir arbeiten auch in Limburg, in Weilburg und im Lahntal.|dusche:nb-048 gross:nb-061 balkon:balkon-beleg-2|#limburg #weilburg #lahntal
braunfels|10|Etwa 10 km von unserem Betrieb in Aßlar|Braunfels liegt nah bei Aßlar. Zum Termin vor Ort sind wir schnell bei Ihnen.|bad:nb-014 stein:nb-125 terrasse:start-beleg-terrasse|#braunfels #naturstein #lahndill
butzbach|35|Etwa 35 km von unserem Betrieb in Aßlar|Wir sind auch in Butzbach und Umgebung für Sie da.|wohnen:nb-013 bad:nb-082 terrasse:ort-terrasse-erdtoene|#butzbach #wetterau #küchenboden
bad-nauheim|40|Etwa 40 km von unserem Betrieb in Aßlar|Wir arbeiten auch in Bad Nauheim und in der Wetterau.|bad:nb-111 stein:nb-123 terrasse:nb-078|#badnauheim #wetterau #marmor
haiger|30|Etwa 30 km von unserem Betrieb in Aßlar|In Haiger machen wir Bäder, Wohnräume und Balkone.|bad:badsanierung-einstieg wohnen:nb-112 balkon:nb-073|#haiger #dilltal #lahndill
friedberg|45|Etwa 45 km von unserem Betrieb in Aßlar|Auch in Friedberg schützen wir bewohnte Räume vor Staub.|bad:nb-017 grund:nb-024 treppe:start-beleg-treppe|#friedberg #wetterau #neubau
""".strip()

UNTEN = {"nb-063", "barrierefrei-beleg-1"}  # Ausschnitt unten: Dort ist der Boden
SCHRITTE = [("Termin vor Ort", "Deniz Tezgel schaut sich den Raum an. Der Termin ist für Sie kostenfrei."),
            ("Planen und auswählen", "Fliesen, Größe, Fugenfarbe. Danach bekommen Sie ein Angebot mit festem Preis."),
            ("Verlegen und übergeben", "Wir übergeben den Raum besenrein und gehen alles gemeinsam durch.")]

MEHR = """.m{height:820px;background:#eef0f3;position:relative;overflow:hidden;border-bottom:8px solid #dc2626}.m svg{position:absolute;inset:0}
.m+.u{padding-top:40px}.m+.u h1{font-size:92px}.b{position:absolute;left:0;bottom:0;background:#fff;font-size:30px;font-weight:600;color:#3d4a63;padding:14px 24px 12px 60px}
.a{position:absolute;inset:0;background:#f5f5f7;padding:110px 60px 0}.a h1{font-size:88px;line-height:1.05;font-weight:750;letter-spacing:-.022em}
.a div{display:flex;gap:40px;margin-top:56px}.a b{font-size:120px;line-height:.9;font-weight:760;color:#dc2626;width:90px;flex:none}.a h2{font-size:56px;font-weight:720;line-height:1.1}
.a p{font-size:42px;line-height:1.32;margin-top:12px;color:#1e2a44}.e h2{text-wrap:balance}"""


def lade():
    for z in DATEN.splitlines():
        slug, km, karte, satz, leist, tags = z.split("|")
        yield slug, int(km), karte, satz, [x.split(":") for x in leist.split()], tags


def karte_svg(ziel, km, h=820, oben=0):
    """Lagekarte aus den Koordinaten der Website; nahe Orte werden größer gezeigt."""
    nah = km <= 10
    s = 3300 if nah else 1500  # Pixel je Breitengrad
    zx, zy = (8.468, 50.553) if nah else (8.44, 50.566)
    xy = lambda la, lo: (540 + (lo - zx) * math.cos(math.radians(50.56)) * s, 425 - (la - zy) * s)
    fug = "".join(f'<path d="M{x} {-oben}V{h}" />' for x in range(90, 1080, 180)) + "".join(f'<path d="M0 {y}H1080" />' for y in range(50 - 180 * (oben // 180 + 1), h, 180))
    ax, ay = xy(*KARTE["asslar"][1:3])
    zxp, zyp = xy(*KARTE[ziel][1:3])
    teile = [f'<g stroke="#fff" stroke-width="5">{fug}</g>']
    if ziel != "asslar":
        teile.append(f'<path d="M{ax} {ay}L{zxp} {zyp}" stroke="#dc2626" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round"/>')
    for k, (name, la, lo, seite) in KARTE.items():
        x, y = xy(la, lo)
        if not (-40 < x < 1120 and -40 - oben < y < h - oben - 20):
            continue
        gross, sitz = k == ziel, k == "asslar"
        r, f, fs, w = (22, "#dc2626", 62, 750) if gross else (15, "#0f172a", 38, 680) if sitz else (9, "#8a93a5", 28, 520)
        d = r + 14
        if gross and x > 800 or x > 930:  # kein Platz mehr nach rechts
            seite = "l"
        anker, tx = ("start", x + d) if seite == "r" else ("end", x - d)
        teile.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="#fff" stroke-width="{6 if gross or sitz else 0}"/>')
        teile.append(f'<text x="{tx}" y="{y + fs * .34}" text-anchor="{anker}" font-family="A" font-size="{fs}" font-weight="{w}" fill="{f if gross or sitz else "#69748a"}" stroke="#eef0f3" stroke-width="8" paint-order="stroke">{name}</text>')
    return f'<svg viewBox="0 {-oben} 1080 {h}" width="1080" height="{h}" fill="none">{"".join(teile)}</svg>'


def main():
    kat, out, seiten = katalog(), [], {}
    logo = (WEB / "public/images/logo/tezgel-logo.png").as_uri()
    kopf = f"<!doctype html><meta charset=utf-8><style>{CSS % (WEB / 'src/app/fonts/archivo-variabel.woff2').as_uri()}{MEHR}</style>"
    for nr, (slug, km, zeile, satz, leist, tags) in enumerate(lade(), 1):
        i, ort = f"OR-{nr:02d}", KARTE[slug][0]
        titel = f"Fliesenleger in {ort}"
        s = [f'<div class=m>{karte_svg(slug, km)}</div><div class=u><h1>{titel}</h1><p>{zeile}</p></div><img class=l src="{logo}"><div class=w>Weiter wischen</div>']
        alt = [f"Karte mit {ort} und dem Betrieb in Aßlar. {titel}. {zeile}"]
        for art, foto in leist:
            h, t = LEISTUNG[art]
            s.append(f'<div class=k><img src="{kat[foto][0].as_uri()}" style="object-position:50% {100 if foto in UNTEN else 50}%"><div class=b>Beispiel aus unserer Arbeit</div></div><div class=u><h1>{h}</h1><p>{t}</p></div><img class=l src="{logo}">')
            alt.append(f"{kat[foto][1].rstrip(".")}. Text im Bild: {h}. {t}")
        s.append(f'<div class=a><h1>So läuft es ab</h1>{"".join(f"<div><b>{k}</b><span><h2>{h}</h2><p>{t}</p></span></div>" for k, (h, t) in enumerate(SCHRITTE, 1))}</div><img class=l src="{logo}">')
        alt.append("So läuft es ab: " + " ".join(f"{k}. {h}: {t}" for k, (h, t) in enumerate(SCHRITTE, 1)))
        s.append(f'<div class=e><img src="{logo}"><h2>Termin in {ort} anfragen</h2><p>06441 / 44 83 567<br><i>tezgel.de/standorte/{slug}</i></p></div>')
        alt.append(f"Termin in {ort} anfragen: 06441 / 44 83 567, tezgel.de/standorte/{slug}")
        for k, v in enumerate(s, 1):
            seiten[f"{i}-{k}"] = v
        link = f"{SITE}/standorte/{slug}?utm_source=%s&utm_medium=social&utm_campaign={i.lower()}"
        punkte = "\n".join(f"• {LEISTUNG[a][0]}" for a, _ in leist)
        voll = f"Sie suchen einen Fliesenleger in {ort}?\n\n{satz}\n\n{punkte}\n\nDer Termin vor Ort ist kostenfrei. Danach bekommen Sie ein Angebot mit festem Preis.\nTelefon: 06441 / 44 83 567"
        netz = f"{voll}\n\nAlles für {ort}: {link}"
        out.append({"id": i, "titel": titel, "bilder": [f"Tezgel/orte/{i}-{k}.jpg" for k in range(1, len(s) + 1)], "pdf": f"Tezgel/orte/{i}.pdf", "alt": alt,
                    "texte": {"instagram": f"{voll}\n\nMehr auf tezgel.de/standorte/{slug}, Link in Bio.\n\n{tags} #fliesenleger #badsanierung #mittelhessen", "facebook": netz % "facebook", "linkedin": netz % "linkedin"}})
    (ROOT / "posting/orte.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(out), "Posts,", len(seiten), "Bilder")
    if "bilder" not in sys.argv:
        return
    tmp = Path(sys.argv[sys.argv.index("bilder") + 1]).resolve()
    tmp.mkdir(parents=True, exist_ok=True)
    ziel = ROOT / "Tezgel/orte"
    ziel.mkdir(parents=True, exist_ok=True)
    for k, v in seiten.items():
        (tmp / f"{k}.html").write_text(kopf + v.replace(" km", "\u00a0km"), encoding="utf-8")
    js = tmp / "r.js"
    js.write_text("""const {chromium}=require('playwright');const fs=require('fs');(async()=>{const[,,d,o]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1350}});for(const f of fs.readdirSync(d).filter(x=>x.endsWith('.html'))){await p.goto('file://'+d+'/'+f);
await p.evaluate(()=>document.fonts.ready);const u=await p.evaluate(()=>Math.max(0,...[...document.querySelectorAll('.u,.a>div:last-child')].map(e=>e.getBoundingClientRect().bottom)));
if(u>1215)console.log('zu lang',f,u);const w=await p.evaluate(()=>document.documentElement.scrollWidth);if(w>1080)console.log('zu breit',f,w);
await p.screenshot({path:o+'/'+f.replace('.html','.jpg'),type:'jpeg',quality:88});}await b.close()})()""")
    subprocess.run(["node", str(js), str(tmp), str(ziel)], check=True)
    from PIL import Image
    for p in out:  # LinkedIn: dieselben Seiten als PDF zum Blättern
        s = [Image.open(ROOT / b).convert("RGB") for b in p["bilder"]]
        s[0].save(ziel / f"{p['id']}.pdf", save_all=True, append_images=s[1:], quality=88, resolution=144, title=p["titel"], author="Fliesenverlegung Tezgel")


if __name__ == "__main__":
    main()
