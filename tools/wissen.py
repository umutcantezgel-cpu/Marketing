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

13|/fliesen/grossformat|Große Fliesen: Passt das bei Ihnen?|nb-054|Fünf Dinge, die vorher klar sein müssen
Der Boden muss sehr eben sein|Große Platten gleichen nichts aus. Über Dellen liegen sie hohl oder die Kanten stehen über.
Kleber auf Boden und Platte|Bei großen Formaten kommt Kleber auf beide Seiten. So liegt die Platte fast ohne Hohlräume.
Der Weg ins Haus|Die Platte muss heil durch Treppenhaus, Türen und Flure. Enge Wendeltreppen schließen manche Formate aus.
Kleine Räume mit vielen Ecken|Dort entstehen schmale Reststreifen. Ein etwas kleineres Format wirkt dann ruhiger.
Ganz ohne Fugen geht es nicht|Weniger Fugen ja, keine Fugen nein. Am Rand und an Übergängen müssen sie bleiben.

14|/fliesen/verlegemuster|Welches Muster passt zu Ihrem Boden?|nb-004|Fünf Muster und wie sie wirken
Gerade Fugen|Alle Fugen laufen durch. Ruhig, klar und für fast jedes Format geeignet.
Um ein Drittel versetzt|Die übliche Wahl für lange Fliesen, zum Beispiel in Holzoptik.
Schräg verlegt|Lässt schmale Räume breiter wirken und verzeiht schiefe Wände. Dafür fällt mehr Verschnitt an.
Fischgrät|Ausdrucksstark und klassisch, vor allem in Holzoptik. Der Startpunkt muss genau geplant sein.
Unregelmäßig wie Dielen|Wirkt natürlich. Die kurzen Fugen sollten sich dabei nicht zu nahe kommen.

15|/fliesen/auf-fussbodenheizung|Fliesen auf der Fußbodenheizung|nb-061|Fünf Punkte, damit der Boden lange hält
Fliesen leiten Wärme gut|Die Wärme kommt zügig oben an. Fliesen quellen und schwinden dabei nicht.
Erst aufheizen, dann fliesen|Der Estrich wird vorher aufgeheizt und es gibt ein Protokoll. Das übernimmt der Heizungsbau.
Kleber, der mitgeht|Ein beheizter Boden dehnt sich aus. Der Kleber muss diese Bewegung aufnehmen.
Fugen an den richtigen Stellen|Die Fugen aus dem Estrich kommen auch in den Fliesenboden. Sie bleiben elastisch.
Danach langsam hochheizen|Erst wenn Kleber und Fugen fest sind, wird die Heizung Schritt für Schritt wieder wärmer.

16|/fliesen/kueche|Küche fliesen: vor oder nach dem Einbau?|nb-013|Boden, Rückwand und Reihenfolge
Den Boden am besten vorher|Läuft er unter den Schränken durch, können Sie die Küche später frei umbauen.
Nur bis zum Sockel?|Das spart Material, legt aber fest, wo die Schränke stehen.
Die Rückwand danach|Erst Unterschränke und Arbeitsplatte, dann die Fliesen. So schließen sie genau an.
Die Höhe früh mitteilen|Die Küchenplanung muss wissen, wie hoch der fertige Boden liegt.
Matt ist praktisch|Matte Fliesen sind schnell gewischt. Glatte werden rutschig, wenn Wasser oder Öl daneben geht.

17|/fliesen/flur-diele|Flur fliesen: erst planen, dann legen|nb-112|Fünf Dinge vor der ersten Fliese
Eine robuste Fliese|Sand und Nässe kommen jeden Tag herein. Feinsteinzeug ist dicht und kratzfest.
Die Richtung|Längs führt den Blick in die Tiefe. Quer lässt einen schmalen Flur breiter wirken.
Gleich breite Ränder|Wir teilen so ein, dass links und rechts möglichst gleich breite Stücke liegen.
Platz für die Fußmatte|Eine eingelassene Matte hält viel Schmutz ab. Die Aussparung muss vorher feststehen.
Übergang zu Parkett und Vinyl|Sind die Höhen früh geplant, gibt es keine Stolperkante.

18|/treppen/aussentreppe|Warum Außentreppen kaputtgehen|start-beleg-treppe|Und woran Sie es früh erkennen
Wasser unter den Platten|Dringt Regen durch die Fugen, fehlt ihm oft der Weg nach draußen.
Frost sprengt Kanten|Gefriert das Wasser, dehnt es sich aus. Dann platzen Kanten ab oder Platten lösen sich.
Hohler Klang|Klingt eine Platte hohl oder wackelt sie, hält sie nicht mehr am Untergrund.
Weiße Schleier|Kalk an den Fugen zeigt: Hier wandert Wasser durch die Treppe.
Bröselnde Fugen|Sie lassen noch mehr Wasser hinein. Der Schaden wächst von Winter zu Winter.
Gut zu wissen|Wir klären zuerst vor Ort die Ursache. Danach schlagen wir eine Lösung vor.

19|/treppen/innentreppe|Treppe fliesen: Welche Kante passt?|kontakt-eingang|Drei Lösungen und zwei Tipps
Kante ohne Metall|Beide Fliesen werden schräg geschnitten und genau zusammengesetzt. Schön, aber aufwendig und stoßempfindlicher.
Kante mit Metallprofil|Das Profil schützt die Fliese vor Abplatzungen. Die Stufe ist gut zu sehen.
Fertige Stufenplatte|Die Vorderkante ist ab Werk bearbeitet. Robust, aber nicht in jedem Dekor zu haben.
Jede Stufe einzeln messen|Treppen haben Maßabweichungen. Deshalb wird jede Stufe einzeln zugeschnitten.
Matt statt glänzend|Glänzende Stufen werden mit Socken rutschig. Matte Fliesen geben mehr Halt.

20|/balkon-terrasse/stelzlager|Terrasse ganz ohne Mörtel|balkon-stelzlager|So funktionieren Platten auf Stelzlagern
Die Platten stehen auf Füßen|Jedes Lager trägt die Ecken von bis zu vier Platten. Die Höhe lässt sich einstellen.
Regen läuft durch|Das Wasser läuft durch die offenen Fugen und fließt darunter ab.
Frost hat wenig Angriff|Ohne Mörtel gibt es keine nasse Schicht, die der Frost aufsprengen kann.
Sofort begehbar|Nichts muss trocknen. Die Fläche ist direkt nach dem Verlegen nutzbar.
Alles bleibt erreichbar|Einzelne Platten lassen sich anheben, zum Beispiel um den Ablauf zu reinigen.
Gut zu wissen|Darunter muss eine dichte Abdichtung mit Gefälle liegen. Stelzlager ersetzen sie nicht.

21|/balkon-terrasse/balkonsanierung|Braucht Ihr Balkon Hilfe?|nb-073|Fünf Zeichen, auf die Sie achten sollten
Weiße Krusten|Kalk an den Fugen oder unter dem Balkon zeigt: Hier wandert Wasser durch.
Abgeplatzte Kanten|Meist ist Wasser eingedrungen und im Winter gefroren.
Hohl oder lose|Klingt es beim Klopfen hohl, hat sich die Fliese vom Untergrund gelöst.
Pfützen und dunkle Fugen|Bleibt der Balkon lange nass, kann die Abdichtung fehlen oder undicht sein.
Risse|Durch Risse kommt Wasser hinein. Das führt oft zu weiteren Schäden.
Gut zu wissen|Platzt Beton ab oder rostet Stahl, muss zuerst eine Fachplanung ran. Das sagen wir Ihnen vor Beginn.

22|/untergrund-abdichtung/fliesen-auf-fliesen|Neue Fliesen auf die alten?|nb-005|Wann es geht und wann nicht
Geht, wenn alles fest sitzt|Der alte Belag muss überall gut haften. Das zeigt die Klopfprobe.
Vorteil: weniger Schutt|Die alten Fliesen bleiben drin. Das spart Lärm und Staub.
Nachteil: Der Boden wird höher|Türen müssen meist gekürzt werden. Zum Nachbarraum entsteht eine Kante.
Im Bad neu abdichten|Auch über alten Fliesen braucht der Nassbereich eine neue Abdichtung.
Manchmal muss alles raus|Bei großen hohlen Stellen, Rissen im Untergrund oder Feuchteschäden hilft nur der Rückbau.

23|/fliesen/fugensanierung|Silikonfuge erneuern, aber richtig|nb-042|So gehen wir Schritt für Schritt vor
Altes Silikon ganz raus|Neues Silikon hält nicht auf altem. Auch dünne Reste müssen weg.
Reinigen und trocknen|Die Fuge muss sauber, fettfrei und trocken sein. Sonst hält das Silikon schlecht.
Tiefe Fugen füllen|Eine Einlage sorgt dafür, dass das Silikon nur an den Seiten haftet. So reißt es nicht so schnell.
Einbringen und glätten|Ohne Blasen und glatt abgezogen. Dann muss es aushärten, bevor wieder geduscht wird.
Gut zu wissen|Wird die neue Fuge schnell wieder dunkel, kann Wasser dahinter stecken. Dann klären wir zuerst die Ursache.

24|/naturstein/marmor-kalkstein|Marmor und Travertin zu Hause|nb-125|Wo sie passen und wo besser nicht
Wohnzimmer: sehr gut|Im trockenen Raum wirkt Marmor am besten. Eine Matte am Eingang hält kratzenden Sand fern.
Dusche: nur ohne Säure putzen|An der Wand geht Marmor gut. Übliche Kalkreiniger sind aber tabu.
Küche: mit Vorsicht|Essig, Zitrone, Wein und Saft hinterlassen matte Stellen.
Draußen: eher nicht|Viele Sorten vertragen Frost und Regen nicht gut.
Gut zu wissen|Eine matte Stelle durch Zitrone ist kein Fleck. Die Säure hat den Stein selbst angegriffen.

25|/balkon-terrasse/terrassenplatten|Terrassenplatten richtig wählen|balkon-einstieg-hell|Worauf es draußen ankommt
Frostfest muss die Platte sein|Lassen Sie sich den Nachweis zeigen. Bei Naturstein kommt es auf die Sorte an.
Griffig, auch bei Regen|Strukturierte Platten geben bei Nässe mehr Halt. Welche passt, sagen wir Ihnen vor Ort.
Zwei Zentimeter dick|Diese Stärke braucht Keramik auf Stelzlagern oder im Splitt.
Keramik macht wenig Arbeit|Sie nimmt Rotwein und Grillfett kaum auf. Wasser und milder Reiniger genügen.
Naturstein ist ein Unikat|Jede Platte sieht anders aus. Offenporige Sorten brauchen eine Imprägnierung.

26|/untergrund-abdichtung/estrich-belegreife|Estrich: Wann darf gefliest werden?|nb-024|Warum wir vor dem Fliesen messen
Trocken aussehen reicht nicht|Innen kann noch zu viel Wasser stecken, obwohl die Oberfläche trocken wirkt.
Was sonst passiert|Der Estrich arbeitet unter den Fliesen weiter. Es drohen Risse und hohle Stellen.
Wir messen nach|Eine kleine Probe zeigt direkt auf der Baustelle, wie viel Feuchte noch im Estrich ist.
Mit Fußbodenheizung|Der Estrich wird trocken geheizt. Das Protokoll dazu möchten wir vorher sehen.
Abwarten lohnt sich|Ein Boden hält nur so gut wie der Untergrund, auf dem er liegt.

27|/fliesen/abnahme|Sind Ihre Fliesen gut verlegt?|nb-049|Fünf Dinge, die Sie selbst prüfen können
Kanten fühlen|Stehen benachbarte Fliesen spürbar über? Dann nachfragen.
Fugen ansehen|Gleich breit, gerade und ganz gefüllt: So soll es sein.
Ist der Boden eben?|Eine lange, gerade Latte zeigt Mulden und Buckel. Kleine Abweichungen sind erlaubt.
Klopfen|Ein hohler Klang ist ein Hinweis, aber noch kein Urteil. Es kommt auf Stelle und Größe an.
Silikonfugen prüfen|Sie sollen glatt sein und an beiden Seiten haften.
Gut zu wissen|Heben Sie ein paar Restfliesen auf. So lässt sich ein Schaden später passend reparieren.

28|/foerderung|Dusche ohne Stufe: bis zu 4.180 € Zuschuss|start-dusche|Geld von der Pflegekasse, kurz erklärt
Mit Pflegegrad 1 bis 5|Den Zuschuss können Menschen mit einem anerkannten Pflegegrad bekommen.
Für den Umbau im Bad|Zum Beispiel, wenn eine Dusche ohne Stufe die Badewanne ersetzt.
Bis zu 4.180 € pro Person|Das gilt für jede pflegebedürftige Person, für die umgebaut wird.
Erst der Antrag, dann der Umbau|Stellen Sie den Antrag möglichst, bevor die Arbeiten beginnen.
Wir helfen beim Antrag|Wir schreiben den Kostenvoranschlag für die Pflegekasse und begleiten Ihren Antrag.
Gut zu wissen|Ob und wie viel gezahlt wird, entscheidet Ihre Pflegekasse.

29|/fliesen/fliesenarten|Fliesen kaufen: Darauf sollten Sie achten|nb-023|Fünf Tipps, die Ärger ersparen
Feinsteinzeug oder Steingut?|Feinsteinzeug passt an Boden und Wand, innen und außen. Steingut gehört nur an die Wand im Haus.
Alles aus einer Charge|Der Farbton kann je nach Produktion leicht abweichen. Die Charge steht auf dem Karton.
Gleiches Kaliber|Das Kaliber steht für die genaue Größe. Gemischt laufen die Fugen nicht mehr gerade.
Abriebklasse 1 bis 5|Sie gilt für glasierte Bodenfliesen. Flur und Eingang brauchen eine höhere Klasse.
Ein paar Fliesen aufheben|Nach Jahren ist dieselbe Serie oft nicht mehr zu bekommen.

30|/fliesen/holzoptik|Holzoptik aus Keramik: Was spricht dafür?|nb-097|Der Dielenlook, der Wasser verträgt
Auch in Küche, Flur und Bad|Feinsteinzeug nimmt kaum Wasser auf. Echtes Holz würde bei Nässe quellen.
Weniger Kratzer|Stuhlbeine, Straßenschuhe und Krallen hinterlassen deutlich weniger Spuren als auf Parkett.
Gut mit Fußbodenheizung|Keramik leitet Wärme gut und arbeitet nicht wie Holz.
Kein Schleifen, kein Ölen|Im Alltag genügt feuchtes Wischen. Gepflegt werden vor allem die Fugen.
Lange Dielen brauchen Ebenheit|Auf unebenem Boden stehen die Enden schnell über. Deshalb gleichen wir vorher aus.

31|/fliesen/renovierung|Wann lohnt sich ein neuer Boden?|nb-007|Fünf Zeichen, dass Ausbessern nicht mehr reicht
Risse oder hohle Stellen|Mehrere Fliesen sind gerissen, lose oder klingen beim Klopfen hohl.
Fugen bleiben verfärbt|Sie sind ausgewaschen oder werden auch nach dem Putzen nicht mehr sauber.
Der Stil passt nicht mehr|Format, Farbe und Oberfläche gehören zu einer anderen Zeit.
Ein Boden für mehrere Räume|Sie wünschen sich eine durchgehende Fläche ohne Übergänge.
Küche oder Flur wird ohnehin neu|Dann lässt sich der Boden gleich mitplanen.
Gut zu wissen|Trifft nur ein Punkt zu, reicht oft eine Reparatur oder eine neue Fuge.

32|/fliesen/neubau|Neubau: Was vor den Fliesen fertig sein muss|start-lage-neubau|Die Liste für Bauherren
Estrich drin und trocken|Vor dem Fliesen wird die Restfeuchte gemessen.
Wände verputzt|Oder beplankt, dazu gerade und im Lot.
Leitungen verlegt und geprüft|Auch die Elemente für WC und Waschtisch sind montiert.
Abläufe auf richtiger Höhe|Bodenabläufe und Duschrinnen sitzen so, wie es geplant ist.
Fenster eingebaut|Die Räume sind vor Regen und Frost geschützt.
Höhe angezeichnet|Der Meterriss an der Wand zeigt allen Firmen dieselbe Höhe.
Gut zu wissen|Lassen Sie den Randstreifen am Estrich stehen. Er wird erst nach dem Verfugen abgeschnitten.

33|/untergrund-abdichtung/din-18534|Was im Bad unter den Fliesen steckt|entstehung-dusche-1|Die Abdichtung, kurz erklärt
Fliesen allein sind nicht dicht|Wasser kann über Fugen und Anschlüsse nach hinten gelangen. Dafür gibt es die Abdichtung darunter.
Eine Regel für innen|Die DIN 18534 beschreibt, wie Wand und Boden in Bad und Dusche geschützt werden.
Jede Fläche zählt einzeln|Die Wand über dem Waschtisch bekommt weniger Wasser ab als der Boden der Dusche.
Drei Wege zum Ziel|Flüssig gestrichen, als Bahn geklebt oder als fertige Platte. Alle drei sind erlaubt.
Balkon ist anders|Für Balkone und Terrassen gilt eine eigene Norm.
Gut zu wissen|Abgedichtet wird immer vor dem Fliesen. Später sieht man davon nichts mehr.

34|/untergrund-abdichtung/entkopplung|Fliesen auf Holzboden: Geht das?|bad-einstieg|Ja, wenn der Aufbau stimmt
Holz arbeitet|Es quillt und schwindet mit der Luftfeuchte. Fliesen sind hart und geben kaum nach.
Eine Matte dazwischen hilft|Die Entkopplungsmatte nimmt kleine Bewegungen auf, damit sie nicht in der Fliese ankommen.
Der Boden muss steif sein|Federt er beim Gehen, wird er zuerst verstärkt und fest verschraubt.
Auch bei gemischtem Untergrund|Wo Estrich auf Holz trifft, überbrückt die Matte den Übergang.
Alte Risse im Estrich|Sie werden zuerst mit Harz geschlossen, dann kommt die Matte darüber.
Gut zu wissen|Ob Ihr Holzboden geeignet ist, prüfen wir vor Ort. Der Termin ist kostenfrei.

35|/untergrund-abdichtung/ausgleich-gefaelle|Ist Ihr Boden eben genug?|nb-093|Warum das bei großen Fliesen zählt
So wird gemessen|Eine lange, gerade Latte auf den Boden legen und den größten Spalt darunter messen.
Große Fliese, großer Anspruch|Je länger die Kante, desto deutlicher sieht man jede Welle im Boden.
Kleine Mulden|Sie werden mit Spachtelmasse gefüllt.
Ganze Flächen|Hier hilft Ausgleichsmasse, die sich fast von selbst eben verteilt.
Klemmen sind kein Ersatz|Sie halten Kanten auf einer Höhe. Einen schiefen Boden gleichen sie nicht aus.

36|/naturstein/granit|Granit oder Marmor?|nb-126|Der Unterschied im Alltag
Granit verträgt Säure|Essig und Zitrone greifen Granit praktisch nicht an. Marmor bekommt davon matte Stellen.
Flecken gibt es bei beiden|Öl oder Rotwein können in die Poren ziehen. Eine Imprägnierung hilft.
Granit für den Eingang|Er ist sehr hart und dicht. Gut für viel genutzte Böden und Treppen.
Nicht alles ist Granit|Im Handel heißen auch andere harte Steine so. Entscheidend sind die Prüfwerte.
Für draußen nachfragen|Viele Sorten vertragen Frost, aber nicht jede. Lassen Sie es sich bestätigen.

37|/treppen/treppenhaus|Treppenhaus sanieren, ohne das Haus zu sperren|nb-004|Für Eigentümer und Hausverwaltungen
Abschnitt für Abschnitt|Wir arbeiten nach Absprache Geschoss für Geschoss. So bleibt ein Weg frei.
Kanten, die man sieht|Matte, rutschhemmende Stufen mit klarer Kante sind im Gemeinschaftsflur besonders wichtig.
Belag, der viel aushält|Splitt und Straßenschmutz schleifen. Gefragt sind harte, durchgefärbte Fliesen.
Leicht zu reinigen|Volle Fugen und ein Sockel halten das Wischwasser von der Wand fern.
Angebot für die Versammlung|Es ist so gegliedert, dass Eigentümer und Verwaltung es gut besprechen können.

38|/schadensanalyse|Was Ihnen Ihre Fliesen verraten|nb-080|Fünf Schäden und was dahintersteckt
Ein Riss über mehrere Fliesen|Das deutet fast immer auf Bewegung im Untergrund hin, nicht auf einen Stoß.
Hohler Klang|Die Fliese liegt nicht mehr voll auf. Später brechen Kanten oder sie löst sich.
Weiße Ränder draußen|Kalk zeigt: Durch Fugen oder Mörtel wandert Wasser. Typisch auf Balkon und Außentreppe.
Dunkle Fugen im Bad|Bleiben sie feucht, kann Wasser hinter die Fliesen laufen.
Abgeplatzte Kanten|Oft fehlt an Stufe oder Übergang ein schützendes Profil.
Gut zu wissen|Erst die Ursache klären, dann reparieren. Sonst kommt der Schaden wieder.

39|/fliesenreparatur|Eine Fliese ist gesprungen. Was nun?|bad-beleg-3|So tauschen wir eine einzelne Fliese
Fugen öffnen|Rundherum werden die Fugen vorsichtig ausgekratzt. Das schützt die Nachbarfliesen.
Von der Mitte aus lösen|Die kaputte Fliese wird innen zerlegt, nie von der Kante her.
Abdichtung schützen|Im Bad liegt sie oft direkt darunter. Sie bleibt heil oder wird ergänzt.
Neue Fliese setzen|Voll im Kleber, bündig zu den Nachbarn, danach verfugt.
Gut zu wissen|Schauen Sie in Keller und Garage nach Restfliesen. Dieselbe Serie sieht nach Jahren oft anders aus.

40|/fliesenreparatur|Wasserschaden im Bad? Das zuerst|nb-010|Speichern, bevor Sie es brauchen
Hahn zu|Absperrventil schließen, notfalls den Haupthahn hinter dem Wasserzähler.
Vorsicht mit Strom|Geräte im nassen Bereich nur ausschalten, wenn das gefahrlos geht.
Fotos machen|Wasser aufnehmen und den Schaden für die Versicherung fotografieren.
Installateur rufen|Er repariert die Leitung. Das ist nicht unser Handwerk.
Gut zu wissen|Ist die Leitung dicht und alles trocken, erneuern wir Abdichtung und Fliesen.

41|/fliesen/festpreisangebot|Was Fliesenlegen teurer macht|nb-094|Vier Dinge, die den Preis bestimmen
Viele Ecken und Nischen|Kleine, verwinkelte Flächen brauchen je Quadratmeter mehr Arbeit als große, offene.
Sehr groß oder sehr klein|Riesenplatten brauchen Hebetechnik, Mosaik viel Handarbeit. Normale Größen liegen dazwischen.
Das Muster|Diagonal und Fischgrät bedeuten mehr Schnitte als eine gerade Verlegung.
Der Untergrund|Ein guter Boden spart Geld. Ein schiefer braucht Vorarbeit.
Gut zu wissen|Nach dem kostenfreien Termin vor Ort bekommen Sie ein Angebot mit festem Preis.

42|/bad/badsanierung|Aus der Wanne wird eine Dusche|nb-083|So läuft der Umbau
Die Wanne kommt raus|Danach wird der Boden vorbereitet.
Der Boden bekommt Gefälle|Er neigt sich leicht zum Ablauf. Der Einstieg bleibt eben.
Abdichten|Eine wasserdichte Schicht kommt direkt unter die Fliesen.
Rutschfeste Fliesen|Je nach Raum mit R10 oder R11. Je höher die Zahl, desto sicherer.
Fertig und sauber|Wohnen Sie weiter zu Hause, schützen wir Ihre Räume vor Staub.

43|/fliesen/verlegetechnik|Was bedeutet C2 TE S1?|nb-119|Der Code auf dem Klebersack, einfach erklärt
C heißt Zement|Der Kleber ist auf Zementbasis. Das ist im Haus der Normalfall.
2 heißt: haftet stärker|Mindestens doppelt so fest wie Klasse 1. Standard für Feinsteinzeug und große Fliesen.
T heißt: rutscht nicht|Fliesen an der Wand bleiben beim Ansetzen dort, wo sie sollen.
E heißt: mehr Zeit|Der Kleber bleibt länger offen. Das hilft bei großen Platten.
S1 heißt: verformbar|Er gibt etwas nach, zum Beispiel auf der Fußbodenheizung.
""".strip()

TAGS = {"01": "#handwerkerbonus #steuertipp #renovieren #badsanierung", "02": "#dusche #wasserschaden #abdichtung #badsanierung", "03": "#fliesen #bodenbelag #wohnen #renovieren",
        "04": "#schimmel #badezimmer #fugen #putztipps", "05": "#duschrinne #begehbaredusche #badsanierung #dusche", "06": "#gästewc #kleinesbad #badfliesen #badideen",
        "07": "#duschnische #badideen #badsanierung #dusche", "08": "#rutschfest #bodenfliesen #barrierefrei #treppe", "09": "#putztipps #haushaltstipps #fliesen #fugen",
        "10": "#naturstein #feinsteinzeug #marmor #fliesen", "11": "#balkon #barrierefrei #balkonsanierung #terrasse", "12": "#allergie #hausstauballergie #bodenbelag #fliesen",
        "13": "#großformat #bodenfliesen #wohnzimmer #neubau", "14": "#fischgrät #bodenfliesen #wohnideen #mosaik", "15": "#fußbodenheizung #neubau #hausbau #bodenbelag", "16": "#küche #küchenboden #küchenplanung #renovieren", "17": "#flur #diele #eingangsbereich #bodenfliesen", "18": "#außentreppe #hauseingang #frostschaden #sanierung", "19": "#treppe #treppensanierung #innentreppe #renovieren", "20": "#terrasse #stelzlager #terrassenbau #garten", "21": "#balkon #balkonsanierung #altbau #sanierung", "22": "#renovieren #badsanierung #altbau #fliesen", "23": "#silikonfuge #badezimmer #fugen #putztipps", "24": "#marmor #travertin #naturstein #wohnideen", "25": "#terrasse #terrassenplatten #garten #feinsteinzeug", "26": "#neubau #estrich #hausbau #bauherr", "27": "#bauherr #hausbau #fliesen #handwerk", "28": "#barrierefrei #pflegegrad #pflegekasse #badumbau", "29": "#fliesenkauf #feinsteinzeug #renovieren #hausbau", "30": "#holzoptik #bodenbelag #wohnideen #feinsteinzeug", "31": "#renovieren #bodenfliesen #altbau #bodenbelag", "32": "#neubau #hausbau #bauherr #estrich", "33": "#abdichtung #badsanierung #dusche #hausbau", "34": "#holzboden #altbau #renovieren #dachausbau", "35": "#großformat #bodenfliesen #estrich #renovieren", "36": "#granit #marmor #naturstein #wohnideen", "37": "#treppenhaus #hausverwaltung #mehrfamilienhaus #treppensanierung", "38": "#fliesen #wasserschaden #sanierung #hausbesitzer", "39": "#fliesenreparatur #reparieren #fliesen #hausbesitzer", "40": "#wasserschaden #haushaltstipps #badezimmer #hausbesitzer", "41": "#festpreis #renovieren #badsanierung #hausbau", "42": "#badsanierung #wannezurdusche #barrierefrei #dusche", "43": "#fliesenkleber #handwerk #heimwerken #fliesen"}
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
        blog = not slug.startswith("/")  # sonst Leistungsseite von tezgel.de
        mehr, wo = ("Den ganzen Artikel lesen", "tezgel.de/blog") if blog else ("Mehr dazu auf unserer Website", "tezgel.de")
        n = len(s) + 2
        namen = [f"Tezgel/wissen/{i}-{k + 1}.jpg" for k in range(n)]
        seiten[f"{i}-1"] = f'<div class=k><img src="{kat[foto][0].as_uri()}"></div><div class=u><h1>{titel.replace('Gäste-WC', '<span style="white-space:nowrap">Gäste-WC</span>')}</h1><p>{zeile}</p></div><img class=l src="{logo}"><div class=w>Weiter wischen</div>'
        letzter = s[-1][0]
        zaehlt = len(s) if letzter not in ("Allgemeine Übersicht", "Was jetzt hilft", "Gut zu wissen") else len(s) - 1
        for k, (h, t) in enumerate(s):
            num = f"<b>{k + 1}</b>" if k < zaehlt else ""
            fug = '<div class=g style="left:0;right:0;top:200px;height:3px"></div><div class=g style="left:0;right:0;bottom:170px;height:3px"></div><div class=g style="right:330px;top:0;height:200px;width:3px"></div><div class=g style="left:430px;bottom:0;height:170px;width:3px"></div>'
            seiten[f"{i}-{k + 2}"] = f'<div class=s>{fug}<div class=z>{num}<h2>{h}</h2><p>{t}</p></div><img class=l src="{logo}"></div>'
        seiten[f"{i}-{n}"] = f'<div class=e><img src="{logo}"><h2>{mehr}</h2><p><i>{wo}</i><br>Termin vor Ort, kostenfrei:<br>06441 / 44 83 567</p></div>'
        liste = "\n".join(f"{k + 1}. {h}" for k, (h, _) in enumerate(s[:zaehlt]))
        extra = f"\n\n{s[-1][1]}" if zaehlt < len(s) and letzter != "Was jetzt hilft" else ""
        voll = f"{titel}\n\n{zeile}:\n{liste}{extra}"
        link = f"{SITE}{'/blog/' + slug if blog else slug}?utm_source=%s&utm_medium=social&utm_campaign={i.lower()}"
        ig = f"{voll}\n\nSpeichern Sie den Beitrag für später. {'Den ganzen Artikel finden Sie im Blog auf tezgel.de' if blog else 'Mehr dazu auf tezgel.de'}, Link in Bio.\n\n{TAGS[nr]} #fliesenleger #wetzlar #gießen #lahndill #mittelhessen"
        out.append({"id": i, "titel": titel, "bilder": namen, "pdf": f"Tezgel/wissen/{i}.pdf", "alt": [f"{titel}. {zeile}"] + [f"{h}: {t}" for h, t in s] + [f"{mehr}, {wo}, Telefon 06441 / 44 83 567"],
                    "texte": {"instagram": ig, "facebook": f"{voll}\n\n{mehr if blog else 'Mehr dazu und kostenfreier Termin vor Ort'}: {link % 'facebook'}", "linkedin": f"{voll}\n\n{mehr if blog else 'Mehr dazu und kostenfreier Termin vor Ort'}: {link % 'linkedin'}"}})
    (ROOT / "posting/wissen.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(out), "Posts,", len(seiten), "Bilder")
    if "bilder" in sys.argv:
        tmp = Path(sys.argv[sys.argv.index("bilder") + 1]).resolve()
        tmp.mkdir(parents=True, exist_ok=True)
        ziel = ROOT / "Tezgel/wissen"
        ziel.mkdir(parents=True, exist_ok=True)
        for k, v in seiten.items():
            (tmp / f"{k}.html").write_text(kopf + v.replace(" €", "\u00a0€"), encoding="utf-8")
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
