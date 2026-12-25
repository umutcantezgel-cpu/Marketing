#!/usr/bin/env python3
"""Posts „Echte Arbeit“ für Tezgel: echte Fotos, die schon auf tezgel.de stehen, mit Überschrift und Logo.

  python3 tools/echte_arbeiten.py            Texte nach posting/echte-arbeiten.json
  python3 tools/echte_arbeiten.py bilder     zusätzlich Bilder (1080x1350) nach Tezgel/echte-arbeiten/
Bildquelle: Repo tezgel neben diesem Repo (public/images/arbeiten, Katalog src/config/arbeiten.ts).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT.parent / "tezgel"
SITE = "https://www.tezgel.de"
# id | Bild(er) | Überschrift | Text | Zielseite | Thema
DATEN = """
01|ref-vorher>ref-nachher|Vorher Beton, nachher Terrakotta|Dieselbe Außentreppe: vorher ausgebesserter Beton, nachher Fliesen in Terrakotta mit einem hellen Profil an jeder Stufenkante.|/treppen/aussentreppe|treppe
02|start-dusche|Dusche ohne Stufe: Glas, Fliese, fertig|Große graue Fliesen an Wand und Boden, eine feste Glaswand und kein Einstieg. So bleibt das Bad offen und ist schnell abgezogen.|/bad/barrierefreies-bad|bad
03|nb-080>nb-077|Kellertreppe: vorher und nachher|Der alte Belag ist runter, dann kommen beige Fliesen, dunkle Kantenprofile und ein Sockel aus Fliese an beiden Wänden. Unten sitzt ein Bodenablauf.|/treppen/aussentreppe|treppe
04|nb-083|Dusche und Wanne in einem Bad|Dusche ohne Stufe, Glaswand auf halbhoher Trennwand, Badewanne direkt daneben. Alles in großen beigen Fliesen, dazu eine Lichtlinie in der Decke.|/bad/badsanierung|bad
05|nb-003>nb-004|Altes Treppenhaus, neuer Boden|Erst kam der alte Belag heraus, dann ein Boden aus Ornamentfliesen im Sternmuster. Auch rund um die Antrittstufe der Holztreppe ist jede Fliese passend geschnitten.|/treppen/treppenhaus|treppe
06|nb-001|Grüne Marmoroptik als Blickfang|Eine Wand gibt den Ton an: große Platten in grüner Marmoroptik, der Rest bleibt ruhig. Hier sind die Fliesen fertig, die Armaturen fehlen noch.|/bad/fliesen|bad
07|balkon-stelzlager|Platten auf Stelzlagern, gerade in Arbeit|Jede Platte liegt auf verstellbaren Stelzlagern. So wird die Fläche eben, und Regen läuft darunter ab.|/balkon-terrasse/stelzlager|balkon
08|nb-085|So läuft das Wasser richtig ab|Beim Punktablauf bekommt der Duschboden von allen Seiten Gefälle. Deshalb die diagonalen Schnitte: Sie treffen sich genau am Ablauf.|/blog/duschrinne-oder-punktablauf|bad
09|nb-013|Küchenboden mit Muster|Ornamentfliesen im Achteckmuster, eingerahmt von dunklen Fliesen. Bei solchen Mustern entscheidet das Ausmessen, bevor die erste Fliese liegt.|/fliesen/kueche|fliesen
10|nb-071|Holzoptik in der Dusche?|Geht, als Fliese. Die Rückwand sieht aus wie Holz und verträgt trotzdem jeden Tag Wasser. Rundherum graue Steinoptik und eine Nische fürs Shampoo.|/fliesen/holzoptik|bad
11|nb-043>nb-038|Neue Duschfläche im vorhandenen Bad|Nicht immer muss das ganze Bad neu. Hier haben wir die Duschfläche erneuert und Mosaik mit Bodenablauf verlegt, die Bodenfliesen drumherum sind geblieben.|/bad/barrierefreies-bad|bad
12|nb-102|Ofenwand aus Bruchmosaik|Stück für Stück von Hand gesetzt: eine frei geformte Wand aus Bruchmosaik hinter dem Holzherd.|/naturstein|naturstein
13|nb-093|Warum stecken hier so viele Klemmen?|Das Nivelliersystem hält große Fliesen auf einer Höhe, bis der Kleber fest ist. Danach kommen die Klemmen ab und es wird verfugt.|/fliesen/verlegetechnik|fliesen
14|nb-022|Badewanne unter der Dachschräge|Eine Raumsparwanne und große beige Fliesen machen aus der Schräge einen Platz zum Baden. Auf dem Foto fehlen nur noch die Armaturen.|/bad/badsanierung|bad
15|start-beleg-treppe|Hauseingang in Anthrazit|Stufen und Brüstung in einem Ton, helle Linien an den Kanten. Der Eingang ist das Erste, was Besuch von Ihrem Haus sieht.|/treppen/aussentreppe|treppe
16|nb-045|Grüne Stäbchen, große Platten|Schmale grüne Fliesen an der Rückwand, daneben großes Grau in Steinoptik. Kleine Formate setzen den Akzent, große bringen Ruhe.|/bad/fliesen|bad
17|ueber-einstieg|Erst abdichten, dann fliesen|Das blaue Band am Rand gehört zur Abdichtung. Es liegt, bevor die erste Fliese auf den Balkon kommt. Später sieht man es nicht mehr, aber es schützt.|/balkon-terrasse/balkonsanierung|balkon
18|nb-070|Schwarze Marmoroptik in der Dusche|Dunkle Platten mit heller Äderung, dazu eine Duschrinne und schmale Metallprofile. Das Foto entstand vor der Sanitärmontage.|/fliesen/grossformat|bad
19|nb-049|Patchwork auf dem Boden|Viele Muster, ein Boden: Patchworkfliesen in Grau, Blau und Braun mit passendem Sockel. Der Raum wirkt schon ohne Möbel.|/fliesen/verlegemuster|fliesen
20|nb-084|Zwei Nischen statt Regal|Die Trennwand zwischen Wanne und Dusche ist zugleich Ablage: zwei geflieste Nischen für alles, was sonst am Wannenrand steht.|/blog/wandnischen-dusche-planen|bad
21|nb-088|Terrasse mit großen Platten|Graue Platten in Betonoptik mit offener Fuge. Große Formate lassen die Terrasse ruhig und aufgeräumt wirken.|/balkon-terrasse/terrassenplatten|balkon
22|bad-beleg-1|Lichtlinie an der Badewanne|Weiße Fliesen, eine Lichtlinie am Wannenrand und Ornamentfliesen am Boden. Klassisch und modern in einem Raum.|/bad/fliesen|bad
23|nb-123|Kamin mit weißem Marmor|Weißer Marmor mit kleinen schwarzen Einlegern, dazu Ablage und Sockel aus schwarzem Stein.|/naturstein/marmor-kalkstein|naturstein
24|nb-019|Rinne an der Wand, Fugen in einer Linie|Duschrinne an der Rückwand, Schnitte fürs Gefälle und Wandfugen, die auf die Bodenfugen treffen. Solche Details sieht man jeden Tag.|/blog/duschrinne-oder-punktablauf|bad
25|nb-094|Fischgrät an der Wand|Fliesen in Holzoptik im Fischgrätmuster, daneben große graue Platten. Die roten Klemmen kommen ab, sobald der Kleber fest ist.|/fliesen/verlegemuster|fliesen
26|referenzen-einstieg|Marmoroptik bis unter die Decke|Weiße Fliesen mit grauer Äderung, Regendusche und ein WC an der Wand. Der Look von Marmor, als Fliese einfacher zu pflegen.|/bad/fliesen|bad
27|nb-078|Dachterrasse zwischen den Dächern|Graue Fliesen im versetzten Verband, angepasst an Ziegeldach, Metalldach und Geländer. Viele Kanten, eine saubere Fläche.|/balkon-terrasse/balkonsanierung|balkon
28|nb-047|Altrosa trifft Steinoptik|Schmale Fliesen in Altrosa über großen Fliesen in Steinoptik, links eine lange Wandnische. Farbe im Bad muss nicht laut sein.|/bad/fliesen|bad
29|nb-061|Neubau: ein Boden für alle Räume|Große helle Fliesen laufen von Raum zu Raum durch. Das wirkt großzügig und ist schnell gewischt.|/fliesen/neubau|fliesen
30|barrierefrei-beleg-1|Dusche mit Eckbank|Mosaik am Boden und eine geflieste Bank in der Ecke. Bequem beim Füßewaschen, praktisch in jedem Alter.|/bad/barrierefreies-bad|bad
31|nb-076|Jede Stufe klar zu sehen|Dunkle Profile auf hellen Fliesen: So erkennt man jede Stufenkante sofort, auch auf einer langen Kellertreppe.|/treppen/aussentreppe|treppe
32|nb-095|Millimeterarbeit rund ums WC|Die Ausschnitte für Drückerplatte und Abfluss müssen genau sitzen. Hier wird eine Vorwand mit schwarzen Platten gefliest.|/bad/fliesen|bad
33|nb-110|Runde Mosaikwand in der Dusche|Gebogene Wand, Sitzbank, Bordüre: Mit Mosaik gehen Formen, für die große Fliesen zu starr sind.|/bad/fliesen|bad
34|start-bad|Bad im Dachgeschoss|Glaswand, große beige Fliesen an Wand und Boden, eine Nische fürs Shampoo. Das Tageslicht macht den Rest.|/bad/badsanierung|bad
35|nb-112|Boden im Römischen Verband|Verschiedene Formate, ein Muster: Der Römische Verband wirkt lebendig, ohne unruhig zu sein. Hier frisch verfugt in einem Flur.|/fliesen/flur-diele|fliesen
36|leistungen-einstieg|Licht direkt in der Duschwand|Zwei Lichtleisten sitzen in der gefliesten Wand, dazu eine Sitzbank und Mosaik am Boden. Geplant wird das, bevor die erste Fliese klebt.|/bad/fliesen|bad
37|balkon-einstieg-hell|Helle Terrasse direkt am Haus|Große hellgraue Platten, eine klare Kante zum Garten. So beginnt der Sommer schon vor der Tür.|/balkon-terrasse/terrassenplatten|balkon
38|nb-048|Trennwand mit Nische, Rinne am Rand|Geflieste Trennwand, eingebaute Nische, Rinne an der Rückwand, keine Stufe. Die Dusche ist geschützt und bleibt trotzdem offen.|/bad/barrierefreies-bad|bad
39|nb-125|Travertin rund um die Wanne|Diagonal verlegter Travertin, dunkler Rahmen, Rautenbordüre an der Wannenverkleidung. Bei Naturstein ist jede Linie geplant.|/naturstein|naturstein
40|nb-082|Kleines Bad, alles drin|Dusche ohne Stufe, zwei Wandnischen, Kopfbrause und WC auf wenig Raum. Sogar die Fensterlaibung ist gefliest.|/bad/badsanierung|bad
41|start-beleg-terrasse|Terrasse in Blaugrau|Fliesen in Blaugrau entlang der Hauswand, passend zu Holzfenstern und Steingarten.|/balkon-terrasse/terrassenplatten|balkon
42|nb-101|Mosaik hinter dem WC|Eine Vorwand mit Stäbchenmosaik in Natursteinoptik macht auch aus einem kleinen Raum etwas Besonderes.|/blog/gaeste-wc-fliesen|bad
43|barrierefrei-einstieg|Weiße Metrofliesen in der Dusche|Ein Klassiker, der nicht aus der Mode kommt: weiße Metrofliesen im versetzten Verband und ein gemusterter Boden.|/bad/fliesen|bad
44|nb-098|Zwei Nischen, noch im Bau|Große Platten in Anthrazit, zwei Wandnischen, überall Klemmen. So sieht eine Dusche aus, bevor Fugen, Glas und Armaturen kommen.|/blog/wandnischen-dusche-planen|bad
45|kontakt-eingang|Eingang mit sauberen Kanten|Beige Fliesen auf Podest und Stufen, helle Profile an jeder Kante. Das schützt die Fliesen dort, wo am meisten getreten wird.|/treppen/aussentreppe|treppe
46|badsanierung-einstieg|Blaue Ornamente an der Wanne|Ein Streifen mit blauen Mustern reicht: Die großen hellen Fliesen daneben lassen ihn wirken.|/bad/badsanierung|bad
47|nb-103|Türrahmen aus Mosaik|Bruchmosaik fasst die Türöffnung ein und greift die Ofenwand dahinter auf. Das gibt es in keinem Baumarkt fertig.|/naturstein|naturstein
48|nb-026|Dusche unter dem Fenster|Große Fliesen in Betonoptik, Rinne unter dem Fenster, weiße Nische in der Trennwand. Auf dem Foto fehlt nur noch die Armatur.|/bad/barrierefreies-bad|bad
49|balkon-beleg-aluprofil|Auf die Kante kommt es an|Ein helles Aluprofil schließt die Terrasse sauber ab und schützt die Plattenkanten.|/balkon-terrasse/balkonsanierung|balkon
50|nb-017|Blauer Boden im Bad|Blaue Bodenfliesen in Marmoroptik zu weißen Wänden. Wer Farbe mag, bekommt Farbe. Auf dem Foto fehlen noch WC und Waschtisch.|/bad/fliesen|bad
51|start-galerie-1|Mosaik bis auf die Sitzbank|Boden und Bank tragen dasselbe Mosaik, die Wände bleiben hell. So wird die Dusche zum Lieblingsplatz.|/bad/barrierefreies-bad|bad
52|nb-064|Gäste-WC, halbhoch gefliest|Graue Steinoptik am Boden und bis zur halben Wand, darüber Putz. Das reicht im Gäste-WC oft aus.|/blog/gaeste-wc-fliesen|bad
53|badsanierung-zweier-1|Rostoptik in der Dusche|Wandfliesen in Metalloptik geben der Dusche Tiefe, die Nische in der Mitte bietet Platz fürs Shampoo. Hier noch im Bau.|/bad/fliesen|bad
54|nb-074|Balkon in heller Steinoptik|Beige Fliesen mit Sockel an der Hauswand, sauber bis in die schrägen Ecken geschnitten.|/balkon-terrasse/balkonsanierung|balkon
55|bereich-dusche-streifen-sitzbank|Ein dunkler Streifen genügt|Weiße Wände, ein dunkler Streifen über die ganze Höhe, Boden und Sitzbank im selben Ton. Ein klarer Entwurf ohne Schnickschnack.|/bad/barrierefreies-bad|bad
56|nb-008|Zwei Stufen zur Haustür|Große beige Fliesen auf Podest und Stufen, Profile an den Kanten. Klein, aber jeden Tag im Blick.|/treppen/aussentreppe|treppe
57|start-beleg-bad|Dunkles Mosaik an der Wanne|Die Wannenverkleidung aus dunklem Mosaik, dazu ein Boden in warmem Braun. Abends wird daraus ein kleines Spa.|/bad/badsanierung|bad
58|nb-105|Rinne vor der Sitzbank|Die Duschrinne verläuft direkt vor der gefliesten Bank mit Mosaikfront. Der Boden in brauner Marmoroptik liegt in einer Fläche.|/bad/barrierefreies-bad|bad
59|bad-beleg-3|Landhausbad mit Ornamentboden|Dunkles Holz, goldener Spiegel und Ornamentfliesen in Schwarz und Beige. Zusammen ein Bad mit Charakter.|/bad/badsanierung|bad
60|entstehung-dusche-1|Duschboden im Bau|Große Fliesen, schräg zum Ablauf geschnitten und mit Klemmen gesichert. Hier entscheidet sich, ob das Wasser später richtig abläuft.|/bad/barrierefreies-bad|bad
61|start-galerie-3|Anthrazit auf dem Balkon|Rechteckige Fliesen in Anthrazit, jede Reihe um eine halbe Fliese versetzt. Die hellen Fugen zeichnen das Muster nach.|/balkon-terrasse/balkonsanierung|balkon
62|nb-119>nb-117|Vom Auslegen zur fertigen Dusche|Links liegen Fliesen und Mosaikband zur Probe aus. Rechts das Ergebnis: Dusche mit Mosaikstreifen, Mosaikboden und Duschrinne hinter Glas.|/bad/badsanierung|bad
63|nb-086|Wanne vorn, Dusche hinten|Eine Trennwand mit zwei Nischen teilt das Bad: vorn die eingeflieste Wanne, dahinter die Dusche mit Glaswand.|/bad/badsanierung|bad
64|leistungen-untergrund|Erst abdichten, dann fliesen|Das blaue Dichtband an den Rändern sieht später niemand mehr. Es schützt die Ecken zwischen Boden und Wand vor Wasser, bevor die erste Fliese liegt.|/untergrund-abdichtung|balkon
65|nb-024>nb-023|Vom rohen Boden zur Betonoptik|Links die Gewebebahnen auf dem Untergrund, rechts der neue Boden in dunkler Betonoptik. Derselbe Raum, kurz nach dem Verlegen.|/fliesen/grossformat|fliesen
66|nb-007|Das lag unter den alten Fliesen|Rote Fliesen auf dickem Mörtelbett. Erst wenn alles heraus ist, sieht man den echten Untergrund und kann den neuen Boden richtig aufbauen.|/untergrund-abdichtung|treppe
67|nb-014|Taupe, Holzoptik und Licht am Spiegel|Große Wandfliesen in Taupe in der Dusche, dazu ein Boden in Holzoptik. Warme Farben machen das Bad wohnlich.|/bad/badsanierung|bad
68|nb-079|Dachterrasse von oben|Graue Fliesen im versetzten Verband, rundherum das weiße Geländer. Von oben sieht man, wie gleichmäßig das Muster läuft.|/balkon-terrasse|balkon
69|nb-030|WC und Dusche, ein Boden|Links Platz für das WC, rechts die Dusche ohne Stufe mit Rinne und Nische. Große Fliesen in Betonoptik verbinden beides. Hier noch vor dem Einbau der Sanitärteile.|/bad/barrierefreies-bad|bad
70|nb-126|Travertin über der Wanne|Naturstein, diagonal verlegt und dunkel eingerahmt. Bei Stein ist jedes Stück anders, deshalb wird vorher sortiert und ausgelegt.|/naturstein|naturstein
71|nb-046|Die Rinne sitzt an der Wand|So fällt der Duschboden nur in eine Richtung, und große graue Fliesen laufen ohne schräge Schnitte durch. Die Armaturen fehlen hier noch.|/blog/duschrinne-oder-punktablauf|bad
72|start-lage-treppe|Hauseingang in Beige|Stufen und Podest aus einem Guss, mit beigen Fliesen bis an die Haustür. Der erste Eindruck zählt.|/treppen/aussentreppe|treppe
73|nb-010|So fängt ein neues WC an|Altes heraus, Estrich frei, Leitungen an ihrem Platz. Man sieht noch den Abdruck des alten WCs. Ab hier wird neu aufgebaut.|/blog/gaeste-wc-fliesen|bad
74|nb-065|Ablage über der Badewanne|Eine Nische in der Wand statt Flaschen auf dem Wannenrand. Metallprofile fassen die Kanten sauber ein.|/blog/wandnischen-dusche-planen|bad
75|nb-073|Balkon in Steinoptik|Beige Fliesen, ein Sockel aus derselben Fliese und ein Kantenprofil am Übergang zur Treppe. Solche Details entscheiden, wie sauber es am Ende aussieht.|/balkon-terrasse/balkonsanierung|balkon
76|nb-053|Fugen, die durchlaufen|Helle Wandfliesen im Querformat, jede Fuge trifft die nächste. Dazu ein ruhiger grauer Boden.|/bad/fliesen|bad
77|nb-109|Rauten im Bad|Beige Fliesen, diagonal verlegt, mit Rautenbordüre und gefliester Fensterbank. Das kostet mehr Schnitte und lohnt sich.|/fliesen/verlegemuster|bad
78|nb-063|Heller Flur mit großen Fliesen|Helle Bodenfliesen im Großformat, passend bis an die Treppe geschnitten. Die Treppe bleibt während der Arbeit abgedeckt.|/fliesen/grossformat|fliesen
79|badsanierung-beleg-2|Dunkles Bad mit Mosaikboden|Wanne mit dunkler Verkleidung, daneben die Dusche mit Glaswand. Der Mosaikboden gibt Halt, auch wenn es nass ist.|/bad/badsanierung|bad
80|nb-091|So bleibt jede Platte auf einer Höhe|Dusche im Bau mit großen Fliesen in Anthrazit. Das Nivelliersystem hält die Kanten gleich hoch, bis der Kleber fest ist.|/fliesen/verlegetechnik|bad
81|ort-terrasse-erdtoene|Terrasse in Erdtönen|Rustikale Fliesen in warmen Farben, direkt am Pflanzbeet. Passt zum Garten und bleibt pflegeleicht.|/balkon-terrasse|balkon
82|nb-031|Vier Schnitte, ein Ablauf|Der Duschboden fällt von allen Seiten zum Ablauf. Deshalb laufen die Schnitte diagonal genau auf ihn zu. Graue Fliesen in Betonoptik an Wand und Boden.|/bad/barrierefreies-bad|bad
83|badsanierung-beleg-1|Streifen auf der Badewanne|Ein dunkler Streifen läuft über Wand und Wannenverkleidung. Kleine Idee, große Wirkung.|/bad/fliesen|bad
84|nb-054|Neuer Boden mit Blick ins Feld|Große helle Fliesen in einem Raum im Ausbau. Der Sockel kommt noch, dann ist der Boden fertig.|/fliesen/neubau|fliesen
85|nb-127|Ein Fenster im Rahmen aus Stein|Travertin diagonal verlegt, dunkler Stein als Rahmen und eine Fensterbank aus demselben Material.|/naturstein|naturstein
86|nb-020|Dunkler Boden, helle Wände|Ein klarer Kontrast: große dunkle Bodenfliesen, helle Wandfliesen und eine Dusche mit Rinne. Hier vor dem Einbau der Sanitärteile.|/bad/fliesen|bad
87|nb-096|Holzoptik, quer verlegt|Fliesen in Holzoptik an der Wand, sauber an die weiße Wand daneben angeschlossen. Sieht warm aus und verträgt Wasser.|/fliesen/holzoptik|fliesen
88|nb-060|Dusche in der Nische|Ohne Stufe, mit Duschrinne und gefliester Trennwand. Die großen Wandfliesen in Steinoptik sind hier noch nicht verfugt.|/bad/barrierefreies-bad|bad
89|balkon-beleg-2|Balkon in warmem Rosébraun|Gerade verlegt, Fuge auf Fuge. Eine Farbe, die auch an grauen Tagen freundlich wirkt.|/balkon-terrasse/balkonsanierung|balkon
90|nb-018|Blauer Boden im Bad|Mut zur Farbe: Boden in blauer Marmoroptik, dazu weiße Wände und eine schlichte Duschecke.|/bad/fliesen|bad
91|ort-gaeste-wc|Gäste-WC mit Metrofliesen|Kleine weiße Metrofliesen, WC und Bidet an der Wand. Auch ein kleiner Raum kann etwas hermachen.|/blog/gaeste-wc-fliesen|bad
92|nb-092|Nische mit Profil|Duschecke mit beigen Wandfliesen. Die Metallprofile an Nische und Kanten sind schon drin, die Armatur kommt noch.|/blog/wandnischen-dusche-planen|bad
93|nb-111|Badewanne mit Bordüre|Geflieste Wannenschürze, Rautenbordüre und halbhohe Wände, diagonal verlegt. Klassisch und zeitlos.|/bad/badsanierung|bad
94|nb-118|Glastür, Nische und halbhohe Wand|Links die Dusche mit Glastür und Nische, daneben eine halbhohe Vorwand mit schmalen Fliesen in Anthrazit als Akzent.|/bad/badsanierung|bad
""".strip()

TAGS = {
    "bad": "#badsanierung #badezimmer #dusche #badfliesen #fliesenleger",
    "treppe": "#treppe #außentreppe #treppensanierung #hauseingang #fliesenleger",
    "balkon": "#balkonsanierung #terrasse #terrassenplatten #balkon #fliesenleger",
    "fliesen": "#fliesen #bodenfliesen #fliesenverlegung #feinsteinzeug #fliesenleger",
    "naturstein": "#naturstein #mosaik #marmor #travertin #fliesenleger",
}
# Fotos, bei denen der Boden wichtig ist: Ausschnitt unten statt mittig
UNTEN = {"nb-063", "nb-046", "barrierefrei-einstieg", "leistungen-einstieg", "nb-101", "nb-071", "nb-022"}
ORT_TAGS = ["#aßlar #wetzlar #lahndill #mittelhessen", "#gießen #wetzlar #mittelhessen #hessen",
            "#herborn #dillenburg #solms #lahndill", "#braunfels #limburg #wetzlar #mittelhessen"]
RUF = ["Haben Sie etwas Ähnliches vor? Der Termin vor Ort ist kostenfrei", "Kostenfreier Termin vor Ort und Angebot mit festem Preis",
       "Wir schauen uns Ihr Projekt kostenfrei vor Ort an", "Fragen dazu? Wir beraten Sie gern vor Ort, kostenfrei"]


def eintraege():
    for nr, z in enumerate(DATEN.splitlines()):
        n, bild, kopf, text, pfad, thema = z.split("|")
        i = f"EA-{n}"
        ruf = RUF[nr % 4]
        foto = "Echtes Foto von unserer Arbeit."

        def link(netz):
            return f"{SITE}{pfad}?utm_source={netz}&utm_medium=social&utm_campaign={i.lower()}"
        voll = f"{kopf}\n\n{text} {foto}\n\n{ruf}: "
        yield {"id": i, "titel": kopf, "quellen": bild.split(">"), "bild": f"Tezgel/echte-arbeiten/{i}.jpg", "ziel": pfad,
               "texte": {"instagram": f"{voll}Link in Bio.\n\n{TAGS[thema]} {ORT_TAGS[nr % 4]}",
                         "facebook": voll + link("facebook"), "linkedin": voll + link("linkedin")}}


def katalog():
    t = (WEB / "src/config/arbeiten.ts").read_text(encoding="utf-8")
    pat = r'"([\w-]+)":\s*\{\s*src:\s*"([^"]+)",\s*breite:\s*\d+,\s*hoehe:\s*\d+,\s*alt:\s*"([^"]+)"'
    return {m[0]: (WEB / ("public" + m[1]), m[2]) for m in re.findall(pat, t)}


def html(e, kat):
    logo = (WEB / "public/images/logo/tezgel-logo.png").as_uri()
    font = (WEB / "src/app/fonts/archivo-variabel.woff2").as_uri()
    namen = ["Vorher", "Nachher"] if len(e["quellen"]) == 2 else ["Echte Arbeit"]
    fotos = "".join(f'<figure><img src="{kat[q][0].as_uri()}" style="object-position:50% {"100%" if q in UNTEN else "50%"}"><figcaption class="{"r" if n == "Nachher" else ""}">{n}</figcaption></figure>'
                    for q, n in zip(e["quellen"], namen))
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:A;src:url({font});font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;font-family:A;background:#fff;color:#0f172a;overflow:hidden}}
.f{{display:flex;gap:8px;height:1104px}}figure{{flex:1;position:relative;overflow:hidden}}img{{width:100%;height:100%;object-fit:cover;display:block}}
figcaption{{position:absolute;left:28px;top:28px;background:#fff;padding:12px 20px 13px;font-size:30px;font-weight:650;border-radius:4px}}
figcaption.r{{background:#dc2626;color:#fff}}
.p{{height:246px;display:flex;align-items:center;justify-content:space-between;padding:0 48px;gap:36px;border-top:8px solid #dc2626}}
h1{{font-size:54px;line-height:1.08;font-weight:720;letter-spacing:-.015em;text-wrap:balance}}.p img{{width:290px;height:auto;flex:none}}</style>
<div class=f>{fotos}</div><div class=p><h1>{e["titel"]}</h1><img src="{logo}"></div>"""


def main():
    kat = katalog()
    out = list(eintraege())
    for e in out:
        alt = " / ".join(kat[q][1] for q in e["quellen"])
        if len(e["quellen"]) == 2:
            alt = "Links vorher, rechts nachher. " + kat[e["quellen"][1]][1]
        e["alt"] = f"{alt}. Text im Bild: {e['titel']}"
    (ROOT / "posting/echte-arbeiten.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(out), "Posts")
    if "bilder" in sys.argv:
        tmp = Path(sys.argv[sys.argv.index("bilder") + 1])
        tmp.mkdir(parents=True, exist_ok=True)
        ab = sys.argv[sys.argv.index("bilder") + 2] if len(sys.argv) > sys.argv.index("bilder") + 2 else ""  # nur ab dieser Nummer, z. B. EA-61
        for e in [e for e in out if e["id"] >= ab]:
            (tmp / f"{e['id']}.html").write_text(html(e, kat), encoding="utf-8")
        js = tmp / "r.js"
        js.write_text("""const {chromium}=require('playwright');const fs=require('fs');(async()=>{const[,,d,o]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const f of fs.readdirSync(d).filter(x=>x.endsWith('.html'))){await p.goto('file://'+d+'/'+f);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:o+'/'+f.replace('.html','.jpg'),type:'jpeg',quality:88});}await b.close()})()""")
        subprocess.run(["node", str(js), str(tmp), str(ROOT / "Tezgel/echte-arbeiten")], check=True)


if __name__ == "__main__":
    main()
