#!/usr/bin/env python3
"""Wisch-Posts „Wissen“ für Tezgel, Inhalt aus den Blogartikeln auf tezgel.de.

  python3 tools/wissen.py            Texte nach posting/wissen.json
  python3 tools/wissen.py bilder TMP zusätzlich Bilder (1080x1350) nach Tezgel/wissen/
Erste Zeile je Block: Nr|Blogartikel|Titel|Titelfoto|Zeile unter dem Titel. Danach je Seite: Überschrift|Text.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from echte_arbeiten import ROOT, SITE, WEB, katalog  # noqa: E402

DATEN = """
01|handwerkerbonus-fliesenarbeiten|Handwerkerbonus: bis zu 1.200 € zurück|start-bad|Was für Fliesenarbeiten im eigenen Zuhause gilt
20 % der Arbeitskosten|Der Bonus wird direkt von der Einkommensteuer abgezogen, höchstens 1.200 € pro Jahr und Haushalt.
Arbeit ja, Material nein|Es zählen Arbeitslohn, Fahrt und Maschinen, jeweils mit Umsatzsteuer. Fliesen und Kleber zählen nicht.
Das Jahr der Zahlung zählt|Wer noch 2026 überweist, setzt die Kosten für 2026 an. Bei großen Projekten lassen sich Zahlungen auf zwei Jahre verteilen.
Überweisen, nicht bar zahlen|Barzahlung erkennt das Finanzamt nicht an, auch nicht mit Quittung. Rechnung und Kontoauszug aufheben.
Renovierung ja, Neubau nein|Der Bonus gilt nur im bestehenden Haushalt, für Eigentümer und Mieter. Nicht doppelt mit anderen Zuschüssen.
Allgemeine Übersicht|Stand September 2026, keine Steuerberatung. Ihren Fall klärt die Steuerberatung oder ein Lohnsteuerhilfeverein.

02|undichte-dusche-warnzeichen|Undichte Dusche? Fünf Warnzeichen|nb-048|So erkennen Sie Feuchtigkeit hinter den Fliesen
Fugen bleiben tagelang dunkel|Kurz nach dem Duschen ist das normal. Bleiben sie dunkel oder bröseln, ist die Wand dahinter vermutlich nass.
Silikon löst sich oder schimmelt|Kommt der Schimmel nach jeder Reinigung schnell zurück, kann Wasser schon hinter die Fuge laufen.
Fliesen klingen hohl|Klopfen Sie vorsichtig mit dem Knöchel. Hohler Klang heißt: Die Fliese liegt nicht mehr voll auf.
Flecken im Nachbarraum|Wasserränder oder abblätternde Farbe auf der Rückseite der Duschwand oder an der Decke darunter.
Es riecht muffig|Bleibt der Geruch trotz Lüften, steckt oft versteckte Feuchtigkeit in Wand oder Boden.
Was jetzt hilft|Dusche möglichst nicht weiter nutzen, Fotos mit Datum machen und die Ursache klären lassen, bevor saniert wird.

03|fliesen-mythen-faktencheck|Fünf Mythen über Fliesen|nb-061|Was stimmt und was nicht
Fliesen sind immer kalt?|Teilweise. Sie fühlen sich kühler an, weil sie Wärme gut leiten. Im Sommer ist genau das angenehm.
Fugen werden immer schmutzig?|Nicht zwangsläufig. Große Formate, schmale Fugen und ein mittlerer Grauton machen viel aus.
Fliesen auf Fliesen geht nie?|Falsch. Ist der alte Belag fest und passt die Höhe an den Türen, geht es oft.
Große Fliesen nur in großen Räumen?|Falsch. Weniger Fugen lassen gerade kleine Räume ruhiger und größer wirken.
Fliesen gehören nur ins Bad?|Längst nicht mehr. Küche, Flur, Wohnzimmer, Treppe und Terrasse passen genauso.

04|schimmel-fliesenfugen-vermeiden|Schimmel in den Fugen? Das hilft wirklich|nb-100|Fünf einfache Gewohnheiten
Wände und Glas abziehen|Direkt nach dem Duschen, dauert eine Minute und nimmt dem Schimmel die Grundlage.
Silikonfuge trockenwischen|Vor allem unten am Boden und an der Duschtasse. Dort bleibt Wasser am längsten stehen.
Fenster ganz auf statt gekippt|Kurz und kräftig lüften bringt mehr als stundenlang gekippt.
Seifenreste entfernen|Seife und Kalk sind Nährboden. Regelmäßig reinigen reicht.
Dunkle Punkte im Silikon?|Bleiben sie nach dem Putzen, ist der Schimmel im Material. Dann hilft nur eine neue Fuge.

05|duschrinne-oder-punktablauf|Duschrinne oder Punktablauf?|nb-085|Der Unterschied für Ihre Dusche ohne Stufe
Punktablauf: Gefälle von allen Seiten|Die Fliesen werden diagonal zum Ablauf geschnitten. Mit Mosaik oder kleinen Fliesen geht das besonders gut.
Rinne: Gefälle in eine Richtung|Große Fliesen laufen ohne Diagonalschnitte durch, die Fläche wirkt ruhiger.
Wandablauf: Boden bleibt frei|Das Wasser läuft in einen Schlitz in der Wand. Praktisch, wenn ohnehin eine Vorwand gebaut wird.
Im Altbau zählt die Höhe|Ablauf, Rohr und Gefälle brauchen Platz im Boden. Das prüfen wir vor Ort.
Sauber halten|Bei Rinne und Punktablauf: Abdeckung ab, Haarsieb leeren, ausspülen. Etwa alle paar Wochen.

06|gaeste-wc-fliesen|Kleines Gäste-WC, große Wirkung|nb-064|Fünf Tipps für mehr Ruhe im Raum
Größere Fliesen nehmen|Weniger Fugen, ruhigere Flächen. Der Raum wirkt großzügiger.
Fugenfarbe an die Fliese anpassen|Dann wirken Wand und Boden wie eine Fläche.
Gleiche Fliese an Boden und Wand|Die Grenzen des Raums treten zurück.
Halbhoch oder raumhoch?|Halbhoch lässt Platz für Farbe, raumhoch ist besonders pflegeleicht.
Drückerplatte einplanen|Sie sollte mittig in einer Fliese oder auf einer Fuge sitzen. Das legt man vor dem Fliesen fest.

07|wandnischen-dusche-planen|Nische in der Dusche richtig planen|nb-090|Damit kein Shampoo mehr auf dem Boden steht
Früh entscheiden|Am einfachsten entsteht die Nische in einer Vorwand. In tragende Wände geht es nicht ohne Prüfung.
Aufs Fliesenraster abstimmen|Liegen die Kanten auf den Fugen, gibt es keine schmalen Reststücke.
Nicht unter die Kopfbrause|Sonst stehen die Flaschen ständig im Wasser. Gut erreichbar ist es zwischen Hüfte und Schulter.
Ablage mit leichtem Gefälle|So läuft Wasser nach vorn ab. Rundum wird abgedichtet, auch in den Ecken.
Kante: Gehrung oder Profil|Gehrung wirkt wie aus einem Stück, ein Metallprofil schützt die Kante besser.

08|rutschfeste-fliesen-r-klassen|Rutschfest: Welche Fliese wohin?|nb-076|Orientierung für zu Hause
Wohnen und Schlafen: R9|Hier bleibt der Boden trocken, eine glattere Oberfläche ist leichter zu putzen.
Bad, Küche und Flur: R9 bis R10|Im Eingang hilft zusätzlich eine gute Fußmatte.
Dusche ohne Stufe: R10 oder B|B steht für die Prüfung barfuß auf nasser Fläche. Mosaik gibt durch viele Fugen extra Halt.
Balkon, Terrasse, Außentreppe: R10 bis R11|Draußen kommt es zusätzlich auf frostfeste Platten an.
So rau wie nötig, so glatt wie möglich|Je rauer die Fliese, desto mehr Arbeit beim Putzen. Wir beraten Sie zur richtigen Mitte.

09|fliesen-reinigen-pflegen|Fliesen richtig putzen|nb-058|Fünf Fehler, die viele machen
Zu viel Reiniger|Überdosieren macht Schlieren statt Sauberkeit.
Schmierseife auf Feinsteinzeug|Sie hinterlässt einen Film, der Boden wirkt nach einiger Zeit grau.
Essig auf Zementfugen|Säure löst die Fuge langsam an. Nur gezielt nutzen und gut nachspülen.
Scheuermilch auf Glanz|Glänzende Fliesen verkratzen dauerhaft. Besser ein weiches Tuch.
Säure auf Marmor|Zitrone, Essig und Kalkreiniger machen matte Stellen. Für Marmor nur säurefreie Mittel.

10|feinsteinzeug-oder-naturstein-vergleich|Feinsteinzeug oder Naturstein?|nb-123|Der ehrliche Vergleich
Optik|Naturstein: jede Platte ein Unikat. Feinsteinzeug: gleichmäßig, mit riesiger Auswahl.
Pflege|Feinsteinzeug braucht nur Wasser und Reiniger. Naturstein braucht passende Pflegemittel.
Säure und Flecken|Marmor und Kalkstein leiden unter Essig und Zitrone. Granit und Feinsteinzeug halten viel aus.
Draußen|Feinsteinzeug in frostfester Qualität. Bei Naturstein kommt es auf die Sorte an.
Fußbodenheizung|Beide leiten Wärme gut und eignen sich grundsätzlich.

11|barrierefreier-balkonaustritt|Ohne Stufe auf den Balkon?|start-galerie-3|Worauf es an der Balkontür ankommt
Die Tür ist die Schwachstelle|Regen und Schmelzwasser dürfen nicht nach innen drücken. Deshalb gibt es Regeln für die Höhe.
Normal sind etwa 15 cm|So hoch wird die Abdichtung an der Tür in der Regel über den Belag geführt.
Mit Rinne reichen etwa 5 cm|Eine Entwässerungsrinne direkt vor der Tür macht den Übergang niedriger.
Ganz ohne Schwelle|Das ist eine Sonderlösung. Sie geht, muss aber mit allen Gewerken geplant werden.
Vor dem Fliesen planen|Fenster, Abdichtung und Belag gehören zusammen. Am Ende fehlen sonst die Zentimeter.

12|fliesen-fuer-allergiker|Hausstauballergie? Was der Boden ausmacht|nb-044|Warum Fliesen im Alltag helfen können
Keine Fasern|Staub, Pollen und Tierhaare bleiben oben liegen, statt im Teppich festzusitzen.
Feucht wischen bindet Staub|Fliesen vertragen das regelmäßig, ohne aufzuquellen.
Große Fliesen, schmale Fugen|Weniger Fugen heißt weniger Stellen, an denen sich Schmutz festsetzt.
Matte am Eingang|Sie hält Pollen und Straßenstaub draußen.
Gut zu wissen|Ein Boden heilt keine Allergie. Was in Ihrem Fall hilft, sagt Ihnen Ihre Ärztin oder Ihr Arzt.
""".strip()

TAGS = {"01": "#handwerkerbonus #steuertipp #renovieren #badsanierung", "02": "#dusche #wasserschaden #abdichtung #badsanierung", "03": "#fliesen #bodenbelag #wohnen #renovieren",
        "04": "#schimmel #badezimmer #fugen #putztipps", "05": "#duschrinne #begehbaredusche #badsanierung #dusche", "06": "#gästewc #kleinesbad #badfliesen #badideen",
        "07": "#duschnische #badideen #badsanierung #dusche", "08": "#rutschfest #bodenfliesen #barrierefrei #treppe", "09": "#putztipps #haushaltstipps #fliesen #fugen",
        "10": "#naturstein #feinsteinzeug #marmor #fliesen", "11": "#balkon #barrierefrei #balkonsanierung #terrasse", "12": "#allergie #hausstauballergie #bodenbelag #fliesen"}
CSS = """@font-face{font-family:A;src:url(%s);font-weight:100 900}*{margin:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:A;color:#0f172a;background:#fff;position:relative;overflow:hidden}
.k{height:760px;position:relative;overflow:hidden;border-bottom:8px solid #dc2626}.k>img{width:100%%;height:100%%;object-fit:cover}
.u{padding:44px 60px 0}.u h1{font-size:84px;line-height:1.03;font-weight:750;letter-spacing:-.022em;text-wrap:balance}
.u p{font-size:40px;line-height:1.3;margin-top:22px;color:#3d4a63;font-weight:480}
.l{position:absolute;left:52px;bottom:40px;width:300px}.w{position:absolute;right:60px;bottom:62px;font-size:34px;font-weight:650;color:#dc2626}
.s{position:absolute;inset:0;background:#f5f5f7}.g{position:absolute;background:#dcdee4}
.z{position:absolute;left:60px;right:60px;top:270px}.z b{display:block;font-size:150px;line-height:1;font-weight:760;color:#dc2626;letter-spacing:-.04em}
.z h2{font-size:88px;line-height:1.05;font-weight:740;letter-spacing:-.022em;margin-top:34px;text-wrap:balance}
.z p{font-size:50px;line-height:1.36;margin-top:36px;font-weight:460;color:#1e2a44;text-wrap:pretty}
.e{position:absolute;inset:0;background:#fff;border-top:24px solid #dc2626;padding:250px 70px 0}.e img{width:640px;margin-left:-10px}
.e h2{font-size:92px;line-height:1.04;font-weight:750;letter-spacing:-.022em;margin-top:60px}.e p{font-size:52px;line-height:1.45;margin-top:40px;font-weight:540}.e i{font-style:normal;color:#dc2626;font-weight:740}"""


def bloecke():
    for b in DATEN.split("\n\n"):
        z = b.strip().splitlines()
        nr, slug, titel, foto, zeile = z[0].split("|")
        yield nr, slug, titel, foto, zeile, [x.split("|") for x in z[1:]]


def main():
    kat, out, seiten = katalog(), [], {}
    logo = (WEB / "public/images/logo/tezgel-logo.png").as_uri()
    kopf = f"<!doctype html><meta charset=utf-8><style>{CSS % (WEB / 'src/app/fonts/archivo-variabel.woff2').as_uri()}</style>"
    for nr, slug, titel, foto, zeile, s in bloecke():
        i = f"WA-{nr}"
        n = len(s) + 2
        namen = [f"Tezgel/wissen/{i}-{k + 1}.jpg" for k in range(n)]
        seiten[f"{i}-1"] = f'<div class=k><img src="{kat[foto][0].as_uri()}"></div><div class=u><h1>{titel.replace('Gäste-WC', '<span style="white-space:nowrap">Gäste-WC</span>')}</h1><p>{zeile}</p></div><img class=l src="{logo}"><div class=w>Weiter wischen</div>'
        letzter = s[-1][0]
        zaehlt = len(s) if letzter not in ("Allgemeine Übersicht", "Was jetzt hilft", "Gut zu wissen") else len(s) - 1
        for k, (h, t) in enumerate(s):
            num = f"<b>{k + 1}</b>" if k < zaehlt else ""
            fug = '<div class=g style="left:0;right:0;top:200px;height:3px"></div><div class=g style="left:0;right:0;bottom:170px;height:3px"></div><div class=g style="right:330px;top:0;height:200px;width:3px"></div><div class=g style="left:430px;bottom:0;height:170px;width:3px"></div>'
            seiten[f"{i}-{k + 2}"] = f'<div class=s>{fug}<div class=z>{num}<h2>{h}</h2><p>{t}</p></div><img class=l src="{logo}"></div>'
        seiten[f"{i}-{n}"] = f'<div class=e><img src="{logo}"><h2>Den ganzen Artikel lesen</h2><p><i>tezgel.de/blog</i><br>Termin vor Ort, kostenfrei:<br>06441 / 44 83 567</p></div>'
        liste = "\n".join(f"{k + 1}. {h}" for k, (h, _) in enumerate(s[:zaehlt]))
        extra = f"\n\n{s[-1][1]}" if zaehlt < len(s) and letzter != "Was jetzt hilft" else ""
        voll = f"{titel}\n\n{zeile}:\n{liste}{extra}"
        link = f"{SITE}/blog/{slug}?utm_source=%s&utm_medium=social&utm_campaign={i.lower()}"
        ig = f"{voll}\n\nSpeichern Sie den Beitrag für später. Den ganzen Artikel finden Sie im Blog auf tezgel.de, Link in Bio.\n\n{TAGS[nr]} #fliesenleger #wetzlar #gießen #lahndill #mittelhessen"
        out.append({"id": i, "titel": titel, "bilder": namen, "pdf": f"Tezgel/wissen/{i}.pdf", "alt": [f"{titel}. {zeile}"] + [f"{h}: {t}" for h, t in s] + ["Den ganzen Artikel lesen auf tezgel.de/blog, Telefon 06441 / 44 83 567"],
                    "texte": {"instagram": ig, "facebook": f"{voll}\n\nDen ganzen Artikel lesen: {link % 'facebook'}", "linkedin": f"{voll}\n\nDen ganzen Artikel lesen: {link % 'linkedin'}"}})
    (ROOT / "posting/wissen.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(out), "Posts,", len(seiten), "Bilder")
    if "bilder" in sys.argv:
        tmp = Path(sys.argv[sys.argv.index("bilder") + 1]).resolve()
        tmp.mkdir(parents=True, exist_ok=True)
        ziel = ROOT / "Tezgel/wissen"
        ziel.mkdir(parents=True, exist_ok=True)
        for k, v in seiten.items():
            (tmp / f"{k}.html").write_text(kopf + v, encoding="utf-8")
        js = tmp / "r.js"
        js.write_text("""const {chromium}=require('playwright');const fs=require('fs');(async()=>{const[,,d,o]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1350}});for(const f of fs.readdirSync(d).filter(x=>x.endsWith('.html'))){await p.goto('file://'+d+'/'+f);
await p.evaluate(()=>document.fonts.ready);const z=await p.evaluate(()=>{const e=document.querySelector('.z');return e?e.getBoundingClientRect().bottom:0});if(z>1165)console.log('zu lang',f,z);
const u=await p.evaluate(()=>{const e=document.querySelector('.u');return e?e.getBoundingClientRect().bottom:0});if(u>1210)console.log('Titel zu lang',f,u);
await p.screenshot({path:o+'/'+f.replace('.html','.jpg'),type:'jpeg',quality:88});}await b.close()})()""")
        subprocess.run(["node", str(js), str(tmp), str(ziel)], check=True)
        from PIL import Image
        for p in out:  # LinkedIn: dieselben Seiten als PDF zum Blättern
            s = [Image.open(ROOT / b).convert("RGB") for b in p["bilder"]]
            s[0].save(ziel / f"{p['id']}.pdf", save_all=True, append_images=s[1:], quality=88, resolution=144, title=p["titel"], author="Fliesenverlegung Tezgel")


if __name__ == "__main__":
    main()
