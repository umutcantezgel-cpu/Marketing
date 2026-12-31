"""Weitere Reels (R17 bis R192) mit Texten. Nur echte Fotos, Aussagen von tezgel.de. Wird von reels.py eingelesen.

Je Block: Nr|Titel|Zielseite|Satz im Text|Frage|Hashtags, danach je Szene Foto|Zeile oder Foto|Überschrift|Satz (Paar a>b = vorher und nachher).
Tipp-Reels beginnen ab R37.
"""
from orte import KARTE, LEISTUNG, lade
from reels_fragen import FRAGEN
from reels_runde2 import RUNDE2

STANDARD = "#fliesenleger #wetzlar #gießen #lahndill #mittelhessen"
DATEN = """
R31|Noch fünf Duschen ohne Stufe|/bad/barrierefreies-bad|Fünf Duschen ohne Stufe, alles echte Fotos von unserer Arbeit.|Welche passt zu Ihrem Bad?|#duscheohnestufe #bodengleichedusche #walkindusche #badsanierung
nb-019|Rinne und dunkler Boden
nb-046|Große graue Fliesen
nb-060|Dusche in der Nische
nb-082|Mit zwei Wandnischen
nb-083|Und eine Wanne daneben

R37|Handwerkerbonus: bis zu 1.200 €|/blog/handwerkerbonus-fliesenarbeiten|Für Fliesenarbeiten im eigenen Zuhause gibt es einen Steuerbonus. Wer noch 2026 überweist, setzt die Kosten für 2026 an. Allgemeine Übersicht, keine Steuerberatung.|Kannten Sie den Bonus schon?|#handwerkerbonus #steuertipp #badsanierung #eigenheim
start-bad|20 % der Arbeitskosten|Höchstens 1.200 € pro Jahr und Haushalt.
nb-093|Arbeit ja, Material nein|Fliesen und Kleber zählen nicht.
nb-061|Das Jahr der Zahlung zählt|Noch 2026 überweisen, für 2026 ansetzen.
nb-083|Überweisen, nicht bar zahlen|Rechnung und Kontoauszug aufheben.
nb-004|Renovierung ja, Neubau nein|Für Eigentümer und Mieter.

R24|Fünf Duschen mit Sitzbank|/bad/barrierefreies-bad|Im Sitzen duschen ist bequem und sicher. Fünf geflieste Sitzbänke, alles echte Fotos.|Hätten Sie gern eine Bank in der Dusche?|#dusche #sitzbank #barrierefreiesbad #badideen
barrierefrei-beleg-1|Eckbank und Mosaikboden
leistungen-einstieg|Mit Lichtleisten
start-galerie-1|Mosaik bis auf die Bank
nb-105|Rinne vor der Bank
bereich-dusche-streifen-sitzbank|Dunkler Streifen

R30|Vorher und nachher, Teil 2|/referenzen|Dreimal vorher und nachher, alles echte Fotos von unserer Arbeit.|Was sollen wir bei Ihnen verwandeln?|#vorhernachher #renovierung #fliesenverlegung #badsanierung
nb-024>nb-023|Boden in Betonoptik
nb-119>nb-117|Dusche mit Glastür
nb-003>nb-004|Treppenhaus

R19|Fünf Nischen in der Dusche|/blog/wandnischen-dusche-planen|Platz für Shampoo, ganz ohne Regal. Fünf Nischen, alles echte Fotos von unserer Arbeit.|Eine Nische oder zwei?|#duschnische #dusche #badideen #badsanierung
nb-082|Zwei nebeneinander
nb-098|Zwei, noch im Bau
badsanierung-zweier-1|In Metalloptik
nb-092|Mit Metallprofil
nb-048|In der Trennwand

R18|Fünf Bäder in Beige|/bad/badsanierung|Warm, hell und ruhig: fünf Bäder in Beige, alles echte Fotos von unserer Arbeit.|Beige oder doch lieber Grau?|#badezimmer #beige #badfliesen #badsanierung
nb-083|Dusche und Wanne
nb-084|Zwei Nischen an der Wanne
start-bad|Bad im Dachgeschoss
nb-022|Wanne unter der Dachschräge
nb-109|Mit Rautenbordüre

R42|Aus der Wanne wird eine Dusche|/bad/badsanierung|So läuft der Umbau von der Badewanne zur Dusche ohne Stufe. Echte Fotos von unserer Arbeit.|Steht bei Ihnen auch eine Wanne, die keiner nutzt?|#wannezurdusche #badsanierung #duscheohnestufe #barrierefreiesbad
nb-010|Erst kommt das Alte raus|Danach wird der Boden vorbereitet.
nb-031|Der Boden bekommt Gefälle|Er neigt sich leicht zum Ablauf.
ueber-einstieg|Dann wird abgedichtet|Direkt unter den Fliesen, wie hier auf einem Balkon.
nb-038|Rutschfeste Fliesen|Mosaik gibt durch viele Fugen Halt.
start-dusche|Fertig, ganz ohne Stufe|Einfach reingehen.

R17|Fünf Bäder in Grau|/bad/badsanierung|Grau geht immer: fünf Räume, alles echte Fotos von unserer Arbeit.|Hell oder dunkel, was gefällt Ihnen?|#badezimmer #badfliesen #badezimmerideen #badsanierung
nb-026|Dusche unter dem Fenster
nb-046|Rinne an der Wand
nb-082|Zwei Wandnischen
nb-060|Dusche in der Nische
nb-064|Gäste-WC, halbhoch

R22|Fünf echte Terrassen|/balkon-terrasse|Betonoptik, Blaugrau oder Erdtöne: fünf Terrassen, alles echte Fotos von unserer Arbeit.|Welche Farbe passt zu Ihrem Haus?|#terrasse #terrassenplatten #terrassengestaltung #garten
nb-088|Betonoptik, offene Fugen
balkon-einstieg-hell|Hellgrau am Haus
start-beleg-terrasse|Blaugrau
ort-terrasse-erdtoene|Erdtöne
balkon-beleg-aluprofil|Kante mit Aluprofil

R39|Fünf Mythen über Fliesen|/blog/fliesen-mythen-faktencheck|Was stimmt und was nicht? Fünf Sätze, die wir oft hören.|Welchen Satz kannten Sie?|#fliesen #faktencheck #renovierung #wohnen
nb-061|„Immer kalt“|Im Sommer ist genau das angenehm.
nb-046|„Fugen werden immer schmutzig“|Schmale Fugen in Mittelgrau helfen.
nb-112|„Nie auf alte Fliesen“|Falsch. Sitzt alles fest, geht es oft.
nb-064|„Groß nur in großen Räumen“|Falsch. Kleine Räume wirken ruhiger.
nb-013|„Nur fürs Bad“|Küche, Flur und Terrasse passen auch.

R20|Fünf Badewannen, neu gefliest|/bad/badsanierung|Travertin, Mosaik oder Licht am Rand: fünf Badewannen, alles echte Fotos von unserer Arbeit.|Baden oder duschen, was ist Ihnen lieber?|#badewanne #badezimmer #badideen #badsanierung
nb-125|Travertin
start-beleg-bad|Dunkles Mosaik
badsanierung-beleg-1|Dunkle Streifen
bad-beleg-1|Lichtlinie am Rand
nb-111|Rautenbordüre

R38|Schimmel in den Fugen? Fünf Tipps|/blog/schimmel-fliesenfugen-vermeiden|Fünf einfache Gewohnheiten gegen Schimmel in den Fugen.|Was hilft bei Ihnen?|#schimmel #fugen #putztipps #badezimmer
start-dusche|Wand und Glas abziehen|Dauert nur eine Minute.
nb-086|Silikonfuge trockenwischen|Unten bleibt Wasser am längsten stehen.
nb-026|Fenster ganz auf|Kurz und kräftig statt gekippt.
nb-084|Seifenreste entfernen|Seife und Kalk sind Nährboden.
nb-053|Dunkle Punkte im Silikon?|Dann hilft nur eine neue Fuge.

R21|Balkon und Dachterrasse: fünf Beispiele|/balkon-terrasse/balkonsanierung|Neuer Belag für draußen: fünf Beispiele, alles echte Fotos von unserer Arbeit.|Hell, dunkel oder Rosébraun?|#balkon #balkonsanierung #dachterrasse #balkonfliesen
start-galerie-3|Anthrazit
nb-074|Helle Steinoptik
nb-073|Kante zur Treppe
balkon-beleg-2|Warmes Rosébraun
nb-079|Dachterrasse von oben

R34|Was Sie später nicht mehr sehen|/untergrund-abdichtung|Unter den Fliesen steckt die meiste Arbeit. Alles echte Fotos von unseren Baustellen.|Hätten Sie gedacht, wie viel darunter steckt?|#baustelle #handwerk #abdichtung #fliesenverlegung
nb-007|Der alte Boden muss raus
nb-010|Der Estrich liegt frei
ueber-einstieg|Dichtband an den Rändern
entstehung-dusche-1|Laschen für eine Höhe
nb-093|Klemmen bis alles fest ist

R43|Dusche ohne Stufe: bis zu 4.180 € Zuschuss|/foerderung|Mit Pflegegrad 1 bis 5 kann die Pflegekasse den Umbau im Bad mit bis zu 4.180 € pro Person bezuschussen. Ob und wie viel gezahlt wird, entscheidet Ihre Pflegekasse.|Kennen Sie jemanden, dem das hilft? Leiten Sie es gern weiter.|#pflegegrad #barrierefreiesbad #zuschuss #pflege
start-dusche|Mit Pflegegrad 1 bis 5|Zum Beispiel für die Dusche ohne Stufe.
barrierefrei-beleg-1|Bis zu 4.180 € pro Person|Für jede pflegebedürftige Person.
nb-085|Erst der Antrag, dann der Umbau|Am besten, bevor die Arbeiten beginnen.
leistungen-einstieg|Wir helfen beim Antrag|Wir schreiben den Kostenvoranschlag.
nb-048|Gut zu wissen|Die Entscheidung trifft die Pflegekasse.

R25|Marmoroptik in fünf Farben|/fliesen/fliesenarten|Grün, Schwarz, Weiß, Blau und Braun: alles Fliesen, alles echte Fotos von unserer Arbeit.|Welche Farbe wäre Ihre?|#marmoroptik #badfliesen #badideen #feinsteinzeug
nb-001|Grün
nb-070|Schwarz
referenzen-einstieg|Weiß
nb-017|Blau
nb-105|Braun

R44|Neue Fliesen auf die alten?|/untergrund-abdichtung/fliesen-auf-fliesen|Oft geht es, aber nicht immer. Darauf kommt es an.|Möchten Sie es bei sich wissen? Wir prüfen es vor Ort.|#fliesenauffliesen #renovierung #sanierung #badsanierung
nb-004|Geht, wenn alles fest sitzt|Das zeigt die Klopfprobe.
nb-112|Weniger Lärm und Staub|Die alten Fliesen bleiben drin.
nb-061|Der Boden wird höher|Türen müssen meist gekürzt werden.
nb-046|Im Bad neu abdichten|Auch über alten Fliesen.
nb-007|Manchmal muss alles raus|Zum Beispiel bei großen hohlen Stellen.

R23|Fünf echte Hauseingänge|/treppen/aussentreppe|Der erste Eindruck zählt: fünf Eingänge und Treppen, alles echte Fotos von unserer Arbeit.|Wie sieht Ihr Eingang aus?|#hauseingang #außentreppe #treppensanierung #fassade
nb-008|Zwei Stufen in Beige
start-lage-treppe|Stufen und Podest
kontakt-eingang|Helle Profilkanten
start-beleg-treppe|Anthrazit
ref-nachher|Terrakotta

R40|Rutschfest: Welche Fliese wohin?|/blog/rutschfeste-fliesen-r-klassen|Die R-Klasse sagt, wie griffig eine Fliese ist. Eine Orientierung für zu Hause.|Wussten Sie, was R10 heißt?|#rutschfest #fliesen #sicherheitzuhause #badsanierung
nb-061|Wohnen: R9|Glatter und leichter zu putzen.
nb-013|Küche und Flur: R9 bis R10|Im Eingang hilft eine Fußmatte.
nb-038|Dusche: R10 oder B|Mosaik gibt extra Halt.
nb-088|Draußen: R10 bis R11|Und frostfest muss die Platte sein.
nb-085|So rau wie nötig|Je rauer, desto mehr Arbeit beim Putzen.

R27|Mosaik im Bad: fünf Beispiele|/fliesen/verlegemuster|Kleine Steine, große Wirkung: fünf Bäder, alles echte Fotos von unserer Arbeit.|Mosaik am Boden oder an der Wand?|#mosaik #mosaikfliesen #badideen #badezimmer
barrierefrei-beleg-1|Boden und Eckbank
start-galerie-1|Bis auf die Sitzbank
nb-110|Runde Wand
start-beleg-bad|Rund um die Wanne
badsanierung-beleg-2|Boden im dunklen Bad

R41|Fliesen putzen: fünf Fehler|/blog/fliesen-reinigen-pflegen|Fünf Fehler, die viele machen, und was sie anrichten.|Hand aufs Herz: Welchen kennen Sie?|#putztipps #haushalt #fliesenreinigen #sauber
nb-061|Zu viel Reiniger|Macht Schlieren statt Sauberkeit.
nb-054|Schmierseife auf Feinsteinzeug|Der Boden wirkt nach einiger Zeit grau.
nb-013|Essig auf Zementfugen|Säure löst die Fuge langsam an.
nb-001|Scheuermilch auf Glanz|Glänzende Fliesen verkratzen dauerhaft.
nb-123|Säure auf Marmor|Zitrone und Essig machen matte Stellen.

R35|Fünf Bäder mit dunklen Fliesen|/bad/badsanierung|Dunkle Fliesen wirken edel und ruhig. Fünf Bäder, alles echte Fotos von unserer Arbeit.|Trauen Sie sich dunkle Fliesen zu?|#dunklesbad #badezimmer #badideen #badfliesen
badsanierung-beleg-2|Mit Mosaikboden
nb-020|Dunkler Boden, helle Wände
badsanierung-zweier-1|Metalloptik in der Dusche
nb-070|Schwarze Marmoroptik
nb-014|Taupe und Licht am Spiegel

R45|Küche fliesen: vor oder nach dem Einbau?|/fliesen/kueche|Boden, Rückwand und Reihenfolge, kurz erklärt.|Planen Sie gerade eine neue Küche?|#küche #küchenboden #küchenplanung #renovierung
nb-013|Der Boden am besten vorher|Dann können Sie später frei umbauen.
nb-061|Die Höhe früh mitteilen|Die Küchenplanung braucht dieses Maß.
nb-094|Die Rückwand danach|So schließen die Fliesen genau an.
nb-112|Matt ist praktisch|Schnell gewischt und weniger rutschig.

R33|Fünf Bäder, noch im Bau|/bad/badsanierung|So sieht es kurz vor dem Ziel aus: fünf Bäder, alles echte Fotos von unseren Baustellen.|Welches würden Sie gern fertig sehen?|#baustelle #badsanierung #handwerk #badezimmer
nb-045|Grüne Stäbchen
nb-047|Altrosa und Steinoptik
nb-030|WC und Dusche, ein Boden
nb-095|Ausschnitte fürs WC
nb-053|Fugen in einer Linie

R46|Was Fliesenlegen teurer macht|/fliesen/festpreisangebot|Vier Dinge, die den Preis bestimmen. Nach dem kostenfreien Termin vor Ort bekommen Sie ein Angebot mit festem Preis.|Was möchten Sie fliesen lassen?|#festpreis #renovierung #hausbau #fliesenverlegung
nb-098|Viele Ecken und Nischen|Sie brauchen mehr Arbeit je Quadratmeter.
nb-110|Sehr groß oder sehr klein|Mosaik ist viel Handarbeit.
nb-094|Das Muster|Fischgrät bedeutet mehr Schnitte.
nb-007|Der Untergrund|Ein schiefer Boden braucht Vorarbeit.

R36|Muster im Bad: fünf Beispiele|/fliesen/verlegemuster|Ornamente, Bordüren und Landhaus: fünf Bäder, alles echte Fotos von unserer Arbeit.|Muster am Boden oder an der Wand?|#ornamentfliesen #landhausstil #badideen #badfliesen
bad-beleg-3|Landhaus mit Ornamentboden
badsanierung-einstieg|Blaue Ornamente
barrierefrei-einstieg|Muster unter weißer Wand
bad-beleg-1|Ornamente vor der Wanne
nb-109|Rautenbordüre

R47|Fliesen kaufen: fünf Tipps|/fliesen/fliesenarten|Fünf Tipps, die beim Fliesenkauf Ärger ersparen.|Speichern Sie das Video für den nächsten Einkauf.|#fliesenkaufen #hausbau #renovierung #feinsteinzeug
nb-061|Feinsteinzeug passt überall|Steingut gehört nur an die Wand im Haus.
nb-063|Alles aus einer Charge|Sie steht auf dem Karton.
nb-082|Gleiches Kaliber|Sonst laufen die Fugen nicht gerade.
nb-112|Abriebklasse 1 bis 5|Der Flur braucht eine höhere.
nb-049|Ein paar Fliesen aufheben|Die Serie gibt es oft bald nicht mehr.

R29|Alles Fliesen: Holz, Beton, Marmor|/fliesen/holzoptik|Sieht aus wie Holz, Beton oder Marmor und ist doch Fliese. Alles echte Fotos von unserer Arbeit.|Hätten Sie es erkannt?|#holzoptik #betonoptik #marmoroptik #feinsteinzeug
nb-071|Holzoptik in der Dusche
nb-096|Holzoptik, quer verlegt
nb-023|Betonoptik auf dem Boden
nb-001|Marmoroptik in Grün
badsanierung-zweier-1|Metalloptik in der Dusche

R48|Fliesen auf der Fußbodenheizung|/fliesen/auf-fussbodenheizung|Fliesen leiten Wärme gut. Damit der Boden lange hält, zählen fünf Punkte.|Haben Sie schon eine Fußbodenheizung?|#fußbodenheizung #neubau #hausbau #bodenfliesen
nb-061|Fliesen leiten Wärme gut|Sie kommt zügig oben an.
nb-024|Erst aufheizen, dann fliesen|Das übernimmt der Heizungsbau.
nb-093|Kleber, der mitgeht|Ein beheizter Boden dehnt sich aus.
nb-063|Fugen an den richtigen Stellen|Sie bleiben elastisch.
nb-054|Danach langsam hochheizen|Erst wenn Kleber und Fugen fest sind.

R26|Fünf Ideen fürs WC|/blog/gaeste-wc-fliesen|Auch der kleinste Raum darf schön sein. Fünf Beispiele, alles echte Fotos von unserer Arbeit.|Welche Idee gefällt Ihnen?|#gästewc #kleinesbad #badideen #wc
nb-064|Halbhoch gefliest
ort-gaeste-wc|Weiße Metrofliesen
nb-101|Mosaik hinter dem WC
nb-095|Schwarz, noch im Bau
referenzen-einstieg|Marmoroptik in Weiß

R49|Marmor zu Hause: wo er passt|/naturstein/marmor-kalkstein|Marmor ist schön, aber empfindlich gegen Säure. Wo er passt und wo besser nicht.|Echter Stein oder Marmoroptik?|#marmor #naturstein #travertin #wohnen
nb-123|Wohnzimmer: sehr gut|Im trockenen Raum wirkt er am besten.
nb-125|Bad: nur ohne Säure putzen|Kalkreiniger sind tabu.
nb-013|Küche: mit Vorsicht|Zitrone und Wein machen matte Stellen.
nb-088|Draußen: eher nicht|Viele Sorten vertragen keinen Frost.

R28|Große Fliesen, wenige Fugen|/fliesen/grossformat|Ruhige Flächen in Bad, Flur und Neubau: alles echte Fotos von unserer Arbeit.|Würden Sie große Fliesen nehmen?|#großformatfliesen #feinsteinzeug #bodenfliesen #neubau
nb-063|Heller Flur
nb-054|Raum mit Blick ins Feld
nb-086|Wanne und Dusche
start-dusche|Dusche mit Glaswand
nb-061|Neubau: ein Boden für alles

R50|Treppenhaus sanieren|/treppen/treppenhaus|Für Eigentümer und Hausverwaltungen: So bleibt das Haus beim Fliesen begehbar.|Verwalten Sie ein Haus? Wir sehen es uns kostenfrei an.|#treppenhaus #hausverwaltung #eigentümer #treppensanierung
nb-003>nb-004|Echte Arbeit von uns
kontakt-eingang|Abschnitt für Abschnitt|Nach Absprache bleibt ein Weg frei.
nb-076|Kanten, die man sieht|Wichtig für alle, die hier gehen.
nb-049|Belag, der viel aushält|Splitt und Straßenschmutz schleifen.

R32|Travertin und Marmor: echter Stein|/naturstein|Jeder Stein ist ein Einzelstück. Alles echte Fotos von unserer Arbeit.|Wo hätten Sie gern Naturstein?|#naturstein #travertin #marmor #kamin
nb-125|Travertin an der Wanne
nb-126|Diagonal mit dunklem Rahmen
nb-127|Rahmen am Fenster
nb-123|Kamin aus weißem Marmor

R51|Undichte Dusche? Fünf Warnzeichen|/blog/undichte-dusche-warnzeichen|Fünf Zeichen, dass Wasser hinter die Fliesen läuft. Die Bilder zeigen Bäder während unserer Arbeit.|Haben Sie eines davon bei sich entdeckt?|#undichtedusche #wasserschaden #badsanierung #fugen
nb-043|Fugen bleiben dunkel|Tagelang nass? Dann ist die Wand dahinter vermutlich feucht.
nb-010|Schimmel im Silikon|Kommt er schnell zurück, steckt oft Wasser dahinter.
sanierung-weg-1|Fliesen klingen hohl|Vorsichtig mit dem Knöchel klopfen.
nb-006|Flecken im Nachbarraum|Auch an der Decke darunter nachsehen.
sanierung-weg-3|Es riecht muffig|Trotz Lüften? Dann die Ursache klären lassen.

R52|Warum Außentreppen kaputtgehen|/treppen/aussentreppe|Meist steckt Wasser dahinter. Alle Bilder sind echte Fotos von unserer Arbeit.|Wie sieht Ihre Treppe nach dem Winter aus?|#außentreppe #treppensanierung #frostschaden #hauseingang
ref-vorher|Wasser dringt ein|Oft fehlt ihm der Weg nach draußen.
nb-080|Frost sprengt Kanten|Gefriert das Wasser, dehnt es sich aus.
nb-077|Erst die Ursache klären|Dann hält die neue Treppe.
ref-nachher|So sieht es danach aus|Terrakotta mit heller Kante.

R53|Flur fliesen: fünf Tipps|/fliesen/flur-diele|Fünf Dinge, die Sie vor dem Verlegen klären sollten.|Wie groß ist Ihr Flur?|#flur #diele #bodenfliesen #wohnideen
nb-063|Eine robuste Fliese|Feinsteinzeug ist dicht und kratzfest.
nb-097|Die Richtung|Quer lässt einen schmalen Flur breiter wirken.
nb-112|Gleich breite Ränder|Links und rechts möglichst gleiche Stücke.
start-lage-treppe|Platz für die Fußmatte|Die Aussparung muss vorher feststehen.
nb-009|Der Übergang|Höhen früh planen, dann stolpert niemand.

R54|Terrasse ganz ohne Mörtel|/balkon-terrasse/stelzlager|Platten auf Stelzlagern: So funktioniert es. Darunter muss eine dichte Abdichtung mit Gefälle liegen.|Kannten Sie diese Bauweise?|#terrasse #stelzlager #terrassenplatten #balkon
balkon-stelzlager|Platten auf Füßen|Die Höhe lässt sich genau einstellen.
nb-088|Regen läuft durch|Er fließt unter den Platten ab.
nb-089|Sofort begehbar|Nichts muss trocknen.
balkon-stelzlager|Alles bleibt erreichbar|Einzelne Platten lassen sich anheben.

R56|Neubau: fünf Dinge vor den Fliesen|/fliesen/neubau|Das muss fertig sein, bevor im Neubau gefliest wird.|Bauen Sie gerade?|#neubau #hausbau #bauherren #estrich
nb-024|Estrich drin und trocken|Die Restfeuchte wird vorher gemessen.
nb-006|Wände verputzt|Gerade und im Lot.
nb-045|Leitungen geprüft|Auch die Elemente für WC und Waschtisch sitzen.
nb-020|Abläufe auf richtiger Höhe|So wie es geplant ist.
nb-054|Fenster eingebaut|Die Räume sind vor Regen und Frost geschützt.

R58|Fliesen auf Holzboden: Geht das?|/untergrund-abdichtung/entkopplung|Ja, wenn der Untergrund stimmt. Ob Ihr Holzboden geeignet ist, prüfen wir vor Ort.|Haben Sie Holzdielen im Haus?|#holzboden #altbau #altbausanierung #bodenfliesen
nb-097|Holz arbeitet|Es quillt und schwindet. Fliesen geben kaum nach.
nb-005|Der Boden muss steif sein|Federt er, wird er zuerst verstärkt.
nb-024|Eine Matte dazwischen|Sie nimmt kleine Bewegungen auf.
nb-004|Dann kommt die Fliese|Der Termin vor Ort ist kostenfrei.

R59|Ist Ihr Boden eben genug?|/untergrund-abdichtung/ausgleich-gefaelle|So prüfen Sie Ihren Boden, bevor große Fliesen kommen.|Welche Größe soll Ihre Fliese haben?|#estrich #großformatfliesen #renovierung #bodenfliesen
nb-006|So wird gemessen|Lange Latte auflegen, größten Spalt messen.
nb-061|Große Fliese, großer Anspruch|Lange Kanten zeigen jede Welle.
nb-024|Mulden ausgleichen|Mit Spachtelmasse oder Ausgleichsmasse.
nb-093|Klemmen sind kein Ersatz|Einen schiefen Boden gleichen sie nicht aus.

R62|Wasserschaden im Bad: fünf Schritte|/fliesenreparatur|Was zuerst zu tun ist. Die Leitung repariert der Installateur, danach erneuern wir Abdichtung und Fliesen.|Speichern Sie das Video für den Notfall.|#wasserschaden #notfall #badsanierung #hausbesitzer
nb-010|Hahn zu|Notfalls den Haupthahn am Wasserzähler.
nb-043|Vorsicht mit Strom|Geräte nur ausschalten, wenn es gefahrlos geht.
nb-006|Fotos machen|Für Ihre Versicherung.
sanierung-weg-1|Installateur rufen|Er repariert die Leitung.
nb-021|Danach kommen wir|Mit neuer Abdichtung und neuen Fliesen.

R63|Fliesenkleber: Was heißt C2 TE S1?|/fliesen/verlegetechnik|Das steht auf fast jedem Sack Fliesenkleber. Hier ist die Übersetzung.|Haben Sie das schon mal gelesen?|#fliesenkleber #heimwerken #handwerk #bauwissen
nb-093|C heißt Zement|Im Haus der Normalfall.
nb-091|2 heißt: haftet stärker|Mindestens doppelt so fest.
nb-094|T heißt: rutscht nicht|Wichtig an der Wand.
entstehung-dusche-1|E heißt: mehr Zeit|Der Kleber bleibt länger offen.
nb-061|S1 heißt: verformbar|Gut auf der Fußbodenheizung.

R64|Hausstauballergie? Tipps zum Boden|/blog/fliesen-fuer-allergiker|Ein Boden heilt keine Allergie, aber er kann das Putzen leichter machen. Was in Ihrem Fall hilft, sagt Ihnen Ihre Ärztin oder Ihr Arzt.|Teppich oder Fliese?|#hausstauballergie #allergie #wohnen #bodenfliesen
nb-097|Keine Fasern|Staub und Tierhaare bleiben oben liegen.
nb-013|Feucht wischen|Fliesen vertragen das regelmäßig.
nb-062|Große Fliesen, schmale Fugen|Weniger Stellen für Schmutz.
start-lage-treppe|Matte am Eingang|Sie hält Pollen und Straßenstaub draußen.

R65|Ohne Stufe auf den Balkon?|/blog/barrierefreier-balkonaustritt|Was an der Balkontür möglich ist und warum man es früh planen muss.|Haben Sie eine Stufe an der Balkontür?|#balkon #barrierefrei #terrasse #balkonsanierung
start-beleg-terrasse|Die Tür ist die Schwachstelle|Regen darf nicht nach innen drücken.
balkon-beleg-aluprofil|Normal: etwa 15 cm|So hoch reicht die Abdichtung an der Tür.
balkon-beleg-anthrazit|Mit Rinne: etwa 5 cm|Die Rinne liegt direkt vor der Tür.
start-lage-balkon|Ganz ohne Schwelle|Geht als Sonderlösung, früh geplant.

R67|Vier Böden in Holzoptik|/fliesen/holzoptik|Sieht aus wie Holz und ist doch Fliese: kein Schleifen, kein Ölen. Alles echte Fotos von unserer Arbeit.|Hätten Sie es erkannt?|#holzoptik #holzoptikfliesen #bodenfliesen #wohnideen
bad-einstieg|Warm und hell im Bad
nb-097|Wie lange Dielen
sanierung-weg-2|Dunkel, neben der Wanne
nb-009|Bis an die Zimmertür

R68|Vom Abbruch zum neuen Boden|/treppen/treppenhaus|Ein Treppenhaus in vier Bildern, alles echte Fotos von unserer Arbeit.|Wie gefällt Ihnen das Sternmuster?|#vorhernachher #treppenhaus #altbau #renovierung
nb-007|Der alte Boden
nb-005|Alles muss raus
nb-003|Der Untergrund liegt frei
nb-004|Der neue Boden

R69|Drei Nischen an der Badewanne|/bad/badsanierung|Platz für Shampoo und Seife, direkt neben der Wanne. Alles echte Fotos von unserer Arbeit.|Wanne oder Dusche, was nutzen Sie öfter?|#badewanne #badnische #badideen #badezimmer
nb-086|Zwei in der Trennwand
nb-065|Lang über der Wanne
start-beleg-bad|Dunkel gerahmt

R70|Fliesen und Stein am Ofen|/naturstein|Warm und besonders: drei Ansichten rund um Ofen und Kamin, alles echte Fotos von unserer Arbeit.|Mosaik oder Marmor?|#kaminofen #kamin #naturstein #mosaik
nb-102|Bruchmosaik hinter dem Holzofen
nb-103|Passend um die Tür
nb-123|Weißer Marmor am Kamin

R72|Gut verlegt? Fünf Tests für Ihre Fliesen|/fliesen/abnahme|So prüfen Sie einen neuen Boden selbst, bevor Sie ihn abnehmen.|Speichern Sie das Video für die Abnahme.|#abnahme #hausbau #fliesenverlegung #bauherren
nb-044|Kanten fühlen|Steht eine spürbar über? Nachfragen.
nb-053|Fugen ansehen|Gleich breit, gerade und ganz gefüllt.
nb-062|Lange Latte auflegen|Sie zeigt Mulden und Buckel.
nb-063|Klopfen|Hohler Klang ist ein Hinweis, kein Urteil.
nb-085|Silikonfugen prüfen|Glatt und an beiden Seiten fest.

R73|Zeit für einen neuen Boden?|/fliesen/renovierung|Vier Zeichen, dass sich ein neuer Boden lohnt.|Welcher Raum ist bei Ihnen dran?|#renovierung #bodenfliesen #altbau #wohnideen
nb-007|Fliesen lose oder gerissen|Mehrere klingen beim Klopfen hohl.
nb-005|Der Stil passt nicht mehr|Farbe und Format aus einer anderen Zeit.
nb-058|Ein Boden für mehrere Räume|Eine Fläche, keine Übergänge.
nb-013|Die Küche wird ohnehin neu|Dann den Boden gleich mitplanen.
nb-004|Nur ein Punkt trifft zu?|Dann reicht oft eine Reparatur.

R74|Silikonfuge erneuern: fünf Schritte|/fliesen/fugensanierung|So hält die neue Fuge an Wanne und Dusche. Wird sie schnell wieder dunkel, kann Wasser dahinter stecken.|Selbst machen oder machen lassen?|#silikonfuge #fugen #heimwerken #badezimmer
nb-042|Altes Silikon ganz raus|Neues hält nicht auf altem.
nb-086|Reinigen und trocknen|Sauber, fettfrei und trocken.
nb-022|Tiefe Fugen füllen|Mit Einlage reißt die Fuge nicht so schnell.
nb-065|Einbringen und glätten|Ohne Blasen, glatt abgezogen.
nb-083|Aushärten lassen|Erst danach wieder duschen.

R76|Eine Dusche ohne Stufe entsteht|/bad/barrierefreies-bad|Vom Umbau bis zur fertigen Dusche. Echte Fotos von mehreren unserer Baustellen.|Wäre das etwas für Ihr Bad?|#duscheohnestufe #badsanierung #baustelle #barrierefreiesbad
nb-043|Der alte Belag ist raus|Untergrund und Ablauf sind neu.
nb-031|Gefälle zum Ablauf|Schräge Schnitte führen das Wasser.
entstehung-dusche-1|Alles auf einer Höhe|Laschen halten die Kanten bündig.
nb-056|Kurz vor dem Verfugen|Die Rinne sitzt an der Wand.
start-dusche|Fertig|Ohne Stufe, mit Glaswand.

R78|Fünf Duschen mit Streifen|/bad/fliesen|Ein Streifen macht aus einer weißen Dusche etwas Eigenes. Alles echte Fotos von unserer Arbeit.|Senkrecht oder waagerecht?|#dusche #mosaik #badideen #badfliesen
nb-100|Mosaik hinter der Brause
start-lage-dusche|Dunkel auf Weiß
bad-beleg-4|Schmal bis zur Decke
start-beleg-dusche|Mosaik neben der Glastür
nb-117|Hinter Glastüren

R82|Rund ums Badfenster: fünf Ideen|/bad/fliesen|So wird das Fenster Teil des Bades. Alles echte Fotos von unserer Arbeit.|Wo ist das Fenster in Ihrem Bad?|#badfenster #badideen #badfliesen #badezimmer
nb-082|Laibung mitgefliest
nb-109|Geflieste Fensterbank
nb-127|Rahmen aus dunklerem Stein
nb-026|Rinne direkt darunter
nb-022|Wanne unter dem Dachfenster

R83|Holzoptik oder Parkett?|/fliesen/holzoptik|Was für Holzoptik aus Keramik spricht und worauf es beim Verlegen ankommt.|Was liegt bei Ihnen?|#holzoptik #parkett #bodenfliesen #wohnideen
bad-einstieg|Auch im Bad|Feinsteinzeug nimmt kaum Wasser auf.
nb-009|Weniger Kratzer|Auch mit Hund, Stuhl und Straßenschuh.
nb-097|Kein Schleifen, kein Ölen|Feuchtes Wischen genügt.
sanierung-weg-2|Der Boden muss eben sein|Deshalb gleichen wir vorher aus.

R84|Estrich: Wann darf gefliest werden?|/untergrund-abdichtung/estrich-belegreife|Warum wir messen, bevor die erste Fliese liegt.|Wie alt ist Ihr Estrich?|#estrich #neubau #hausbau #bauwissen
nb-006|Trocken aussehen reicht nicht|Innen kann noch Wasser stecken.
nb-010|Wir messen nach|Eine kleine Probe zeigt die Feuchte.
nb-024|Zu früh gefliest?|Dann drohen Risse und hohle Stellen.
nb-023|Abwarten lohnt sich|Ein Boden hält so gut wie sein Untergrund.

R85|Braucht Ihr Balkon Hilfe? Fünf Zeichen|/balkon-terrasse/balkonsanierung|Wer früh hinschaut, kann größere Schäden vermeiden. Die Fotos zeigen fertige Balkone von uns.|Was sehen Sie auf Ihrem Balkon?|#balkon #balkonsanierung #eigenheim #bauwissen
start-lage-balkon|Weiße Krusten|Kalk zeigt: Hier wandert Wasser durch.
balkon-beleg-aluprofil|Abgeplatzte Kanten|Oft ist Wasser eingedrungen und gefroren.
balkon-beleg-2|Hohler Klang|Die Fliese hat sich vom Untergrund gelöst.
nb-074|Pfützen und dunkle Fugen|Die Abdichtung kann fehlen oder undicht sein.
nb-079|Risse|Durch sie kommt noch mehr Wasser hinein.

R86|Balkon: Wohin mit dem Regenwasser?|/balkon-terrasse/balkonsanierung|Ein Balkon bleibt nur heil, wenn das Wasser weg kann. Darauf achten wir.|Bleiben bei Ihnen Pfützen stehen?|#balkon #terrasse #abdichtung #bauwissen
nb-078|Weg vom Haus|Wir planen 1,5 bis 2 cm Gefälle pro Meter.
ueber-einstieg|Dicht bis zum Rand|Undicht werden Balkone meist an den Rändern.
balkon-stelzlager|Das Wasser braucht ein Ziel|Eine Rinne oder ein Ablauf nimmt es auf.
balkon-beleg-aluprofil|An der Kante abtropfen|Ein Profil schließt den Rand sauber ab.

R87|Eine Fliese ist gesprungen. Was nun?|/fliesenreparatur|So tauschen wir eine einzelne Fliese, ohne gleich alles neu zu machen.|Haben Sie noch Restfliesen im Keller?|#fliesenreparatur #reparatur #heimwerken #bauwissen
nb-053|Fugen öffnen|Das schützt die Fliesen daneben.
nb-044|Von der Mitte aus lösen|Nie von der Kante her.
nb-093|Neue Fliese setzen|Voll im Kleber und auf einer Höhe.
nb-062|Tipp: Restfliesen aufheben|Nach Jahren gibt es die Serie oft nicht mehr.

R88|Fünf Zeichen, die Ihre Fliesen geben|/schadensanalyse|Erst die Ursache klären, dann reparieren. Sonst kommt der Schaden wieder. Die Fotos zeigen fertige Arbeiten von uns.|Welches Zeichen kennen Sie?|#schadensanalyse #bauwissen #eigenheim #fliesenreparatur
nb-058|Ein Riss über mehrere Fliesen|Oft bewegt sich der Untergrund.
nb-061|Hohler Klang|Die Fliese liegt nicht mehr voll auf.
nb-077|Weiße Ränder draußen|Durch Fugen oder Mörtel wandert Wasser.
nb-085|Dunkle Fugen im Bad|Wasser kann hinter die Fliesen laufen.
nb-008|Abgeplatzte Kanten|Oft fehlt ein Profil, das schützt.

R89|Sind Fliesen wasserdicht?|/untergrund-abdichtung/din-18534|Die Antwort überrascht viele: Fliesen allein halten das Bad nicht trocken.|Hätten Sie das gewusst?|#abdichtung #badsanierung #bauwissen #badezimmer
nb-082|Nein, nicht allein|Wasser kann durch Fugen und Anschlüsse dringen.
nb-043|Darunter liegt die Abdichtung|Sie kommt immer vor den Fliesen.
nb-026|Drei Wege sind erlaubt|Gestrichen, als Bahn oder als Platte.
nb-048|Die Dusche braucht mehr Schutz|Am Waschtisch kommt weniger Wasser an.

R90|Kleines WC, große Wirkung: fünf Tipps|/blog/gaeste-wc-fliesen|So wirkt ein kleiner Raum ruhiger und größer. Alles echte Fotos von unserer Arbeit.|Wie groß ist Ihr Gäste-WC?|#gästewc #kleinesbad #badideen #wohnideen
nb-030|Größere Fliesen nehmen|Weniger Fugen, ruhigere Flächen.
nb-053|Fugenfarbe anpassen|Dann wirkt die Wand wie eine Fläche.
nb-064|Boden und Wand gleich|So wirkt der Raum weniger eng.
nb-101|Halbhoch oder raumhoch?|Raumhoch ist besonders pflegeleicht.
nb-095|Drückerplatte früh planen|Mittig in der Fliese oder auf der Fuge.

R91|Außentreppe im Winter: fünf Punkte|/treppen/aussentreppe|Wasser und Frost sind für Stufen draußen die größte Prüfung. Darauf kommt es an.|Wie geht es Ihrer Treppe nach dem Winter?|#außentreppe #winter #hauseingang #frostschutz
nb-077|Wasser muss ablaufen|Jede Stufe braucht ein leichtes Gefälle.
ref-nachher|Frostfeste Fliesen|Das muss der Hersteller angeben.
nb-076|Kanten gut sichtbar|Zum Beispiel mit dunklen Profilen.
start-beleg-treppe|Griffig, auch bei Nässe|Als Richtwert gilt draußen R11.
kontakt-eingang|Fugen dicht halten|Offene Fugen lassen Wasser unter die Fliesen.

R92|Fliesenkarton lesen: fünf Angaben|/fliesen/fliesenarten|Ein Blick auf den Karton erspart Ärger beim Verlegen.|Welche Angabe war Ihnen neu?|#fliesenkaufen #fliesen #hausbau #bauwissen
nb-062|Farbcharge|Alles aus einer Charge bestellen.
nb-061|Kaliber|Nur ein Kaliber je Fläche, sonst verlaufen die Fugen.
nb-063|Rektifiziert|Die Kanten sind geschliffen. Schmale Fugen sind möglich.
nb-112|Abriebklasse|Im Flur darf sie höher sein.
nb-088|Frostbeständig|Wichtig für Balkon und Terrasse.

R93|Feinsteinzeug oder Naturstein?|/blog/feinsteinzeug-oder-naturstein-vergleich|Beides ist schön. Im Alltag gibt es Unterschiede.|Was passt besser zu Ihnen?|#naturstein #feinsteinzeug #marmor #travertin
nb-125|Naturstein: ein Unikat|Jede Platte sieht anders aus.
nb-062|Feinsteinzeug: gleichmäßig|Und mit riesiger Auswahl.
nb-123|Marmor mag keine Säure|Essig und Zitrone machen matte Stellen.
nb-084|Feinsteinzeug ist pflegeleicht|Wasser und Reiniger genügen.

R94|Terrassenplatten: vier Dinge vor dem Kauf|/balkon-terrasse/terrassenplatten|Was drinnen gut ist, hält draußen nicht immer. Darauf sollten Sie achten.|Was liegt bei Ihnen auf der Terrasse?|#terrasse #terrassenplatten #garten #terrassengestaltung
start-galerie-4|Frostfest|Lassen Sie sich den Nachweis zeigen.
nb-089|Griffig bei Regen|Raue Platten geben mehr Halt.
balkon-stelzlager|Zwei Zentimeter dick|Für Stelzlager oder Splitt.
nb-088|Keramik macht wenig Arbeit|Rotwein und Grillfett ziehen kaum ein.

R95|Fünf Duschen mit Duschwanne|/bad/fliesen|Es muss nicht immer ohne Stufe sein. Fünf Beispiele, alles echte Fotos von unserer Arbeit.|Welche gefällt Ihnen am besten?|#dusche #duschwanne #badideen #badfliesen
nb-001|Grüne Marmoroptik
nb-092|Mit Nische
nb-042|Extra lang
nb-071|Rückwand in Holzoptik
nb-087|Helle Marmoroptik

R96|Fünf Bäder in Weiß|/bad/fliesen|Weiß muss nicht langweilig sein. Fünf Beispiele, alles echte Fotos von unserer Arbeit.|Weiß oder Farbe: Was mögen Sie lieber?|#weißesbad #badideen #badezimmer #badfliesen
barrierefrei-einstieg|Metrofliesen
start-lage-dusche|Mit dunklem Streifen
bad-beleg-2|Im Landhausstil
nb-011|Weiße Marmoroptik
nb-018|Mit blauem Boden

R97|Fünf Muster für die Wand|/fliesen/verlegemuster|Nicht nur der Boden kann Muster tragen. Alles echte Fotos von unserer Arbeit.|Welches Muster wäre Ihres?|#fischgrät #verlegemuster #wandfliesen #wohnideen
fliesen-fischgraet|Fischgrät mit hellen Fugen
nb-094|Fischgrät in Holzoptik
nb-120|Römischer Verband
nb-126|Schräg verlegt
nb-101|Stäbchenmosaik

R98|Saubere Kanten: fünf Beispiele|/fliesen/verlegemuster|An der Kante sieht man gute Arbeit. Alles echte Fotos von uns.|Achten Sie auf solche Details?|#handwerk #details #fliesenverlegung #badideen
nb-065|Nische an der Wanne
nb-068|Nische in Schwarz
nb-120|Trennwand aus Travertin
kontakt-eingang|Stufen am Eingang
balkon-beleg-aluprofil|Rand der Terrasse

R99|Dusche ohne Stufe: fünf gute Gründe|/bad/barrierefreies-bad|Schön für alle und eine Hilfe, wenn der Wannenrand zu hoch wird.|Wer in Ihrer Familie hätte etwas davon?|#duscheohnestufe #barrierefreiesbad #badsanierung #wohnenimalter
start-dusche|Kein Rand zum Stolpern|Sie gehen einfach hinein.
nb-085|Wasser läuft von selbst ab|Ein leichtes Gefälle führt zum Ablauf.
start-galerie-1|Platz für eine Sitzbank|Im Sitzen duschen ist bequem.
bad-beleg-4|Griffiger Boden|Mit rutschhemmenden Fliesen, je nach Raum.
nb-082|Auch später gut nutzbar|Heute schön, morgen eine Hilfe.

R100|Riss im Estrich: Was jetzt?|/untergrund-abdichtung/entkopplung|Ein Riss im Boden muss nicht das Ende sein. So gehen wir vor.|Haben Sie so einen Riss entdeckt?|#estrich #bauwissen #renovierung #neubau
nb-006|Erst die Ursache klären|Arbeitet der Riss noch oder ruht er?
nb-010|Ruhende Risse verharzen|Dann wirkt der Estrich wieder wie eine Platte.
nb-024|Eine Matte dazwischen|Sie nimmt kleine Bewegungen auf.
nb-023|Dann kommen die Fliesen|Große Setzungen gleicht keine Matte aus.

R101|Angebote vergleichen: fünf Fragen|/fliesen/festpreisangebot|Der niedrigste Preis ist nicht immer das beste Angebot. Diese Fragen helfen beim Vergleich.|Speichern Sie das Video für später.|#angebot #hausbau #renovierung #bauherren
nb-054|Sind es gleiche Leistungen?|Gleiche Flächen, gleiche Vorarbeiten?
nb-063|Sind die Fliesen dabei?|Oder kaufen Sie das Material selbst?
nb-026|Steht die Abdichtung drin?|Und nach welcher Norm?
nb-005|Wer entfernt das Alte?|Sind Entsorgung und Staubschutz dabei?
nb-083|Gibt es Termine?|Für Beginn und Fertigstellung?

R102|Neuer Boden im bewohnten Haus?|/fliesen/renovierung|Ja, das geht. Mit guter Planung bleibt der Alltag möglich.|Welcher Raum wäre bei Ihnen zuerst dran?|#renovierung #altbau #fliesenboden #wohnen
nb-063|Alles auf einmal|Meist schneller, aber alles muss leer sein.
nb-009|Oder Raum für Raum|Ein Teil bleibt benutzbar.
nb-005|Staubschutz gehört dazu|Wir schützen Wege und Räume daneben.
nb-004|Türen mitdenken|Der neue Boden kann höher liegen.

R103|Wie viele Fliesen brauchen Sie?|/fliesen/verlegemuster|Beim Schneiden bleibt immer etwas übrig. Richtwerte für die Bestellung, die genaue Menge ergibt das Aufmaß.|Speichern Sie das Video für den Einkauf.|#fliesenkaufen #verlegemuster #hausbau #heimwerken
nb-054|Gerade verlegt|Etwa 5 bis 10 % mehr bestellen.
start-galerie-3|Versetzt verlegt|Auch etwa 5 bis 10 % mehr.
nb-038|Schräg verlegt|Etwa 10 bis 15 % mehr.
nb-094|Fischgrät|Auch etwa 10 bis 15 % mehr.
nb-061|Plus ein paar Reservefliesen|Für spätere Reparaturen.

R104|Welche Fugenfarbe passt?|/fliesen/verlegemuster|Die Fuge ist schmal, verändert aber den ganzen Raum. Alles echte Fotos von unserer Arbeit.|Hell oder dunkel: Was ist Ihr Geschmack?|#fugen #fugenfarbe #wohnideen #badideen
nb-046|Ton in Ton|Die Fläche wirkt ruhig.
fliesen-fischgraet|Mit Kontrast|Dann sieht man das Muster.
start-galerie-3|Sehr hell am Boden|Schmutz fällt schneller auf.
nb-112|Ganz ohne Fuge?|Geht nicht. Sie gleicht kleine Unterschiede aus.

R106|Küchenboden: Was muss er aushalten?|/fliesen/kueche|Fett, Wasser, ein Topf, der herunterfällt: In der Küche ist viel los.|Was ist Ihnen schon heruntergefallen?|#küche #küchenboden #bodenfliesen #wohnideen
nb-013|Fett und Rotwein|Feinsteinzeug nimmt kaum etwas auf.
nb-044|Ein Topf fällt herunter|Ohne Hohlstellen hält der Boden mehr aus.
nb-062|Wasser auf dem Boden|Eine leicht raue Oberfläche gibt Halt.
nb-097|Tägliches Wischen|Matte Fliesen sind schnell sauber.

R107|Fünf Badewannen mit Muster|/bad/fliesen|Die Wanne muss nicht weiß verkleidet sein. Alles echte Fotos von unserer Arbeit.|Welche hätten Sie gern?|#badewanne #mosaik #badideen #badezimmer
badsanierung-einstieg|Blaue Ornamente
badsanierung-beleg-1|Dunkler Streifen
nb-111|Rautenbordüre
start-beleg-bad|Dunkles Mosaik
nb-125|Travertin mit Rauten

R108|A, B, C oder D: Welches Bad?|/bad/badsanierung|Vier Bäder, vier Richtungen, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#badezimmer #badideen #badfliesen #badsanierung
nb-001|A: Grün|Große Fliesen in Marmoroptik.
nb-083|B: Beige|Warm, hell und ruhig.
nb-070|C: Schwarz|Dunkel mit heller Äderung.
badsanierung-einstieg|D: Gemustert|Blaue und beige Ornamente.

R109|Was kostet Fliesenlegen? Fünf Teile|/preise|Der Preis setzt sich aus fünf Teilen zusammen. Den festen Preis bekommen Sie nach dem kostenfreien Termin vor Ort.|Welcher Raum ist bei Ihnen dran?|#kosten #renovierung #fliesenverlegen #badsanierung
nb-006|Boden und Wand vorbereiten|Prüfen, schleifen, ausgleichen.
leistungen-untergrund|Abdichten|Im Bad nach DIN 18534. Hier ein Balkon.
nb-093|Verlegen|Große Platten machen mehr Arbeit.
nb-112|Verfugen|Dazu elastische Fugen am Rand.
kontakt-eingang|Zuschnitt und Profile|Nur, wenn es nötig ist.

R110|Echt oder Fliese? Raten Sie mit|/fliesen/fliesenarten|Holz, Marmor, Travertin oder Beton? Manches ist echt, manches ist eine Fliese. Alles Fotos von unserer Arbeit.|Wie viele hatten Sie richtig?|#feinsteinzeug #naturstein #holzoptik #quiz
nb-009|Holz?|Nein, eine Fliese in Dielenform.
nb-123|Marmor?|Ja, echter weißer Marmor.
nb-070|Schwarzer Marmor?|Nein, eine Fliese in Marmoroptik.
nb-125|Travertin?|Ja, echter Naturstein.
nb-023|Beton?|Nein, eine Fliese in Betonoptik.

R111|Zwei alte Treppen, neu gefliest|/treppen/aussentreppe|Zweimal vorher und nachher, alles echte Fotos von unserer Arbeit.|Wie sieht Ihre Treppe aus?|#vorhernachher #außentreppe #treppensanierung #renovierung
ref-vorher>ref-nachher|Stufen am Haus
start-galerie-5|Mit hellen Kanten
nb-080>nb-077|Treppe zum Keller
nb-076|Mit dunklen Kanten

R112|Was passiert beim Termin vor Ort?|/termin|Meist dauert der Termin 30 bis 45 Minuten. Er ist für Sie kostenfrei.|Welcher Raum soll neu werden?|#beratung #badsanierung #renovierung #bauherren
nb-006|Wir schauen uns den Raum an|Boden und Wände werden geprüft.
nb-062|Wir messen aus|Jede Fläche genau.
nb-064|Wir beraten Sie|Zu Fliesen, Größe und Fugenfarbe.
nb-083|Danach kommt das Angebot|Mit festem Preis.

R113|A, B, C oder D: Welche Dusche?|/bad/barrierefreies-bad|Vier Duschen, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#dusche #badideen #walkindusche #badsanierung
start-dusche|A: Große graue Fliesen|Mit Glaswand, ganz ohne Stufe.
start-galerie-1|B: Mosaik und Sitzbank|Kleine Steine am Boden und an der Bank.
barrierefrei-einstieg|C: Weiß und Muster|Weiße Wand, gemusterter Boden.
nb-110|D: Runde Wand|Gebogen und mit Mosaik belegt.

R114|Neues Bad planen: fünf Schritte|/bad/badplaner|So wird aus einer Idee ein Plan. Eine einfache Skizze und ein paar Fotos reichen für den Anfang.|Speichern Sie das Video für später.|#badplanung #badezimmer #badsanierung #hausbau
nb-030|Raum ausmessen|Länge, Breite und Höhe.
nb-026|Fenster und Türen eintragen|Auch Heizkörper und Dachschrägen.
nb-053|Anschlüsse markieren|Wo kommt das Wasser her, wo läuft es ab?
nb-084|Wünsche aufschreiben|Dusche, Wanne, Waschtisch, WC.
start-bad|Farben und Licht aussuchen|Am besten alles zusammen.

R115|Warum kosten große Fliesen mehr? Fünf Gründe|/preise|Große Platten sehen ruhig aus, machen beim Verlegen aber mehr Arbeit.|Groß oder klein: Was gefällt Ihnen?|#grossformat #großefliesen #fliesenverlegen #badsanierung
nb-093|Schwere Platten|Sehr große wiegen oft 30 bis 50 kg.
nb-091|Zwei Handwerker pro Platte|Dazu ein Heber mit Saugern.
nb-024|Der Boden muss eben sein|Oft wird er vorher ausgeglichen.
nb-095|Genaue Schnitte|Für Anschlüsse und Kanten.
nb-046|Das bekommen Sie dafür|Weniger Fugen und eine ruhige Fläche.

R116|A, B, C oder D: Welcher Boden?|/fliesen/fliesenarten|Vier Böden, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#bodenfliesen #wohnideen #fliesenboden #interior
nb-013|A: Achtecke|Grau und Weiß mit dunklem Rahmen.
nb-049|B: Patchwork|Jede Fliese ein anderes Muster.
nb-009|C: Holzoptik|Lange Dielen aus Keramik.
nb-044|D: Hell und groß|Mit schmalen Fugen.

R117|Staub beim Umbau? Das tun wir|/fliesen/renovierung|Sie wohnen während der Arbeiten im Haus? Dann schützen wir Ihre Räume.|Was stört Sie beim Umbau am meisten?|#renovierung #umbau #staubschutz #altbau
nb-007|Wände gegen Staub|Sie trennen die Baustelle vom Rest.
nb-005|Luftreiniger|Sie holen feinen Staub aus der Luft.
nb-063|Wege abdecken|Folie schützt die Treppe.
nb-004|Besenrein übergeben|Und alles gemeinsam ansehen.

R118|Fünf Extras für Ihre Dusche|/bad/badsanierung|Kleine Dinge, die man jeden Tag merkt. Alles echte Fotos von unserer Arbeit.|Welches Extra hätten Sie gern?|#dusche #badideen #duschnische #badsanierung
nb-082|Eine Nische|Platz fürs Shampoo, ganz ohne Regal.
leistungen-einstieg|Licht in der Wand|Hier als zwei schmale Leisten.
start-galerie-1|Eine Sitzbank|Mit Mosaik belegt wie der Boden.
nb-048|Eine Duschrinne|Das Gefälle geht nur in eine Richtung.
start-dusche|Eine Glaswand|Der Raum bleibt offen.

R119|Fünf Wände mit schmalen Fliesen|/fliesen/verlegemuster|Grün, Altrosa oder Weiß: fünf Wände, alles echte Fotos von unserer Arbeit.|Mutige Farbe oder klassisch Weiß?|#metrofliesen #badfliesen #badideen #wandfliesen
nb-045|Grüne Stäbchen
fliesen-fischgraet|Graugrün im Fischgrät
nb-047|Stäbchen in Altrosa
barrierefrei-einstieg|Weiß in der Dusche
ort-gaeste-wc|Weiß im Gäste-WC

R120|A, B, C oder D: Welche Terrasse?|/balkon-terrasse/terrassenplatten|Vier Terrassen, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#terrasse #terrassenplatten #gartenideen #balkon
nb-088|A: Betonoptik|Graue Platten mit offenen Fugen.
start-beleg-terrasse|B: Blaugrau|Passt gut zu Holz.
ort-terrasse-erdtoene|C: Erdtöne|Rustikal, mit Beet am Rand.
balkon-einstieg-hell|D: Hellgrau|Große Platten, viel Licht.

R121|Geld zurück beim Umbau: zwei Wege|/foerderung|Steuerbonus und Zuschuss der Pflegekasse kurz erklärt. Allgemeine Übersicht, keine Steuerberatung. Über den Zuschuss entscheidet Ihre Pflegekasse.|Kannten Sie beide Wege?|#handwerkerbonus #zuschuss #badsanierung #barrierefreiesbad
nb-083|Der Steuerbonus|20 % der Arbeitskosten, höchstens 1.200 € im Jahr.
nb-061|Wichtig: überweisen|Bar bezahlt zählt beim Steuerbonus nicht.
start-dusche|Der Zuschuss der Pflegekasse|Mit Pflegegrad bis zu 4.180 € pro Person.
nb-085|Wichtig: erst der Antrag|Danach beginnt der Umbau.

R122|Diagonal verlegt: fünf Beispiele|/fliesen/verlegemuster|Schräg verlegte Fliesen bringen Schwung in den Raum. Alles echte Fotos von unserer Arbeit.|Gerade oder schräg?|#verlegemuster #diagonal #badfliesen #travertin
nb-038|Weiße Fliesen am Boden
nb-109|Beige an der Wand
nb-111|Halbhoch an der Wanne
nb-126|Travertin mit Rahmen
nb-127|Travertin am Fenster

R123|Fünf Dinge, die Sie aufheben sollten|/fliesen/abnahme|Nach dem Fliesen ist vor der nächsten kleinen Reparatur. Diese fünf Dinge helfen später.|Haben Sie noch Reservefliesen im Keller?|#tipps #eigenheim #fliesen #renovierung
nb-061|Ein paar Restfliesen|Für spätere Reparaturen.
nb-092|Name und Farbe der Fliese|Beides steht auf dem Karton.
nb-097|Die Chargennummer|So passt auch später der Farbton.
nb-112|Fugenfarbe und Kleber|Am besten gleich notieren.
nb-084|Die Pflegehinweise|Damit alles lange schön bleibt.

R124|A, B, C oder D: Welche Wanne?|/bad/fliesen|Vier Badewannen, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#badewanne #badideen #mosaik #badezimmer
badsanierung-einstieg|A: Blaue Ornamente|Gemustert bis an die Wand.
nb-125|B: Travertin|Naturstein mit Rautenbordüre.
start-beleg-bad|C: Dunkles Mosaik|Rund um die Wanne.
bad-beleg-1|D: Weiß mit Licht|Eine Lichtlinie am Rand.

R125|So läuft Ihre Badsanierung: fünf Schritte|/referenzen/badsanierung-grossformat|Vom alten Bad zum neuen: So gehen wir meistens vor. Alles echte Fotos von unserer Arbeit.|Bei welchem Schritt würden Sie gern zusehen?|#badsanierung #baustelle #badezimmer #handwerk
nb-010|Das Alte kommt raus|Mit möglichst wenig Staub.
nb-043|Der Untergrund wird vorbereitet|Ausgleichen und grundieren.
ueber-einstieg|Dann wird abgedichtet|Im Bad nach DIN 18534. Hier ein Balkon.
nb-098|Jetzt kommen die Fliesen|Klemmen halten alles auf einer Höhe.
nb-085|Fugen und fertig|Zum Schluss sehen wir alles gemeinsam an.

R126|Fünf dunkle Böden|/fliesen/fliesenarten|Schiefer, Beton oder Anthrazit: fünf dunkle Böden, alles echte Fotos von unserer Arbeit.|Dunkler Boden: ja oder nein?|#bodenfliesen #dunklefliesen #badideen #wohnideen
nb-020|Große Fliesen im Bad
nb-019|Bis in die Dusche
badsanierung-zweier-2|Schieferoptik
nb-023|Dunkle Betonoptik
nb-021|Vor weißer Wand

R127|A, B, C oder D: Welche Treppe?|/treppen/aussentreppe|Vier Außentreppen, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#außentreppe #hauseingang #treppe #fassade
nb-008|A: Beige am Eingang|Große Fliesen, zwei Stufen.
start-beleg-treppe|B: Anthrazit|Mit Handlauf bis zur Tür.
start-galerie-5|C: Terrakotta|Mit hellen Kanten.
nb-076|D: Beige und Schwarz|Dunkle Profile an jeder Stufe.

R128|Termin vor Ort: fünf Dinge, die helfen|/beratung|Nichts davon ist Pflicht. Es hilft nur, schneller zum Angebot zu kommen.|Speichern Sie das Video für Ihren Termin.|#beratung #renovierung #badsanierung #bauherren
nb-053|Ungefähre Maße|Dazu ein paar Fotos vom Raum.
nb-003|Das Baujahr|Und was jetzt auf dem Boden liegt.
nb-063|Eine einfache Skizze|Oder ein Grundriss, falls vorhanden.
nb-094|Ideen zu Fliesen|Größe, Farbe oder ein Bild, das Ihnen gefällt.
nb-044|Wunschtermin und Budget|Ein grober Rahmen genügt.

R129|Fünf Bordüren im Bad|/fliesen/verlegemuster|Ein schmales Band verändert die ganze Wand. Alles echte Fotos von unserer Arbeit.|Bordüre: schön oder von gestern?|#bordüre #mosaik #badfliesen #badideen
nb-109|Rauten rundherum
nb-111|Rauten über der Wanne
nb-099|Schmale Stäbchen oben
start-beleg-dusche|Mosaikband in der Dusche
nb-110|Rauten an der runden Wand

R130|Balkon sanieren: So gehen wir vor|/referenzen/balkon-stelzlager|Platten auf Stelzlagern liegen ohne Mörtel. Regen läuft darunter ab. Alles echte Fotos von unserer Arbeit.|Wann waren Sie zuletzt gern auf Ihrem Balkon?|#balkonsanierung #stelzlager #balkon #terrassenplatten
start-galerie-6|Abdichtung und Gefälle|Beides wird zuerst geprüft.
balkon-stelzlager|Stelzlager setzen|Kleine Füße, in der Höhe verstellbar.
nb-089|Platten auflegen|Mit offenen Fugen dazwischen.
balkon-beleg-aluprofil|Der Rand|Ein Profil schließt sauber ab.

R131|Ein ganzes Haus fliesen: fünf Räume|/referenzen/einfamilienhaus-komplett|Von der Dusche bis zum Flur: So passt am Ende alles zusammen. Beispiele aus unserer Arbeit.|Wie viele Räume sind es bei Ihnen?|#neubau #hausbau #einfamilienhaus #bodenfliesen
nb-058|Wohnräume|Die Fugen laufen von Raum zu Raum.
nb-063|Flur|Ein heller Boden bis zur Treppe.
nb-013|Küche|Hier darf es gern gemustert sein.
nb-064|Gäste-WC|Hier halbhoch gefliest.
nb-060|Dusche|Mit Rinne und ohne Stufe.

R184|A, B, C oder D: Welcher Balkon?|/balkon-terrasse/balkonsanierung|Vier Balkone, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#balkon #balkonsanierung #balkonideen #bodenfliesen
start-galerie-3|A: Anthrazit|Rechteckig und versetzt verlegt.
start-lage-balkon|B: Hellgrau|Große Fliesen, weißes Geländer.
balkon-beleg-2|C: Rosébraun|Mit geraden Fugen.
nb-074|D: Beige|In Steinoptik, mit passendem Sockel.

R185|A, B, C oder D: Welches Muster?|/fliesen/verlegemuster|Vier Muster, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#verlegemuster #fischgrät #ornamentfliesen #wohnideen
nb-004|A: Sterne|Braun und Rosé im Treppenhaus.
fliesen-fischgraet|B: Fischgrät|Schmale grüne Fliesen an der Wand.
nb-112|C: Römischer Verband|Mehrere Größen, ein Muster.
nb-038|D: Schräg verlegt|Weiße Fliesen, daneben Mosaik.

R186|A, B, C oder D: Welche Nische?|/blog/wandnischen-dusche-planen|Vier Wandnischen, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#duschnische #badideen #badfliesen #badsanierung
nb-082|A: Zwei nebeneinander|In großen grauen Fliesen.
nb-068|B: Schwarz|Marmoroptik mit Metallkante.
nb-099|C: Weiß|Oben ein Band aus Mosaik.
nb-065|D: Über der Wanne|Beige mit Metallkante.

R187|A, B, C oder D: Welche Duschwand?|/bad/fliesen|Vier Duschen, vier Wände, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#dusche #wandfliesen #badideen #badfliesen
nb-117|A: Mosaikstreifen|Von oben nach unten.
nb-071|B: Holzoptik|Eine Fliese, die wie Holz aussieht.
start-lage-dusche|C: Dunkler Streifen|Dazu große weiße Fliesen.
nb-087|D: Marmoroptik|Hell und glänzend.

R188|A, B, C oder D: Welches WC?|/blog/gaeste-wc-fliesen|Vier Ideen für die Wand am WC, alles echte Fotos von unserer Arbeit.|A, B, C oder D? Schreiben Sie es in die Kommentare.|#gästewc #badideen #wandfliesen #metrofliesen
ort-gaeste-wc|A: Weiß|Schmale Fliesen, versetzt verlegt.
nb-101|B: Mosaik|Kleine Stäbchen in Steinoptik.
nb-064|C: Grau|Große Fliesen, halbhoch.
nb-109|D: Beige|Schräg verlegt, mit Rauten.

R189|Wozu ist das da? Raten Sie mit|/fliesen/verlegetechnik|Vier Dinge von unseren Baustellen. Alles echte Fotos von unserer Arbeit.|Was hätten Sie gewusst?|#quiz #handwerk #baustelle #fliesenverlegen
nb-093|Wozu die Klemmen?|Sie halten alle Fliesen auf einer Höhe.
balkon-stelzlager|Wozu die kleinen Füße?|Sie tragen die Platten. Regen läuft darunter ab.
ueber-einstieg|Wozu das blaue Band?|Es macht die Ränder dicht.
nb-024|Wozu der Streifen an der Wand?|Er lässt dem Boden Platz zum Dehnen.

R190|Echt oder Fliese? Teil 2|/blog/feinsteinzeug-oder-naturstein-vergleich|Manches ist echter Stein, manches eine Fliese. Alles Fotos von unserer Arbeit.|Wie viele hatten Sie richtig?|#quiz #naturstein #feinsteinzeug #travertin
nb-097|Echtes Holz?|Nein, eine Fliese in Dielenform.
nb-120|Echter Travertin?|Ja, echter Naturstein.
nb-105|Brauner Marmor?|Nein, eine Fliese in Marmoroptik.
nb-112|Travertin im Flur?|Nein, eine Fliese in Travertinoptik.

R191|Barrierefreie Dusche: Was gehört dazu?|/referenzen/barrierefreies-duschbad|Diese Punkte planen wir bei einer Dusche ohne Stufe immer mit. Alles echte Fotos von unserer Arbeit.|Für wen wäre so eine Dusche eine Hilfe?|#barrierefreiesbad #duscheohnestufe #wohnenimalter #badsanierung
start-dusche|Kein Einstieg mehr|Der Boden läuft ohne Stufe durch.
nb-085|Gefälle|Der Boden neigt sich zum Ablauf.
barrierefrei-beleg-1|Halt für die Füße|Mosaik hat viele Fugen und ist griffiger.
leistungen-untergrund|Abdichtung|Im Bad nach DIN 18534. Hier ein Balkon.

R192|Fliesen im Wohnzimmer: So gehen wir vor|/referenzen/wohnbereich-fussbodenheizung|Vom Estrich bis zum fertigen Boden, auch mit Fußbodenheizung. Alles echte Fotos von unserer Arbeit.|Fliesen im Wohnzimmer: ja oder nein?|#wohnzimmer #bodenfliesen #fußbodenheizung #neubau
nb-024|Feuchte messen|Erst muss der Boden trocken genug sein.
nb-058|Fugen planen|Sie laufen von Raum zu Raum.
nb-093|Verlegen|Klemmen halten alles auf einer Höhe.
nb-061|Fertig|Ein heller Boden, leicht zu wischen.
"""

# Orts-Reels R132 bis R144: erst die Karte, dann vier Beispiele. Kein Ortsname steht auf einem Foto (siehe orte.py).
ORTE = """wetzlar bad:nb-084 dusche:nb-085 treppe:kontakt-eingang wohnen:nb-061
giessen bad:start-bad dusche:nb-026 wohnen:nb-044 terrasse:balkon-einstieg-hell
herborn bad:nb-083 gross:nb-054 balkon:balkon-beleg-2 dusche:nb-046
asslar dusche:nb-082 bad:nb-022 treppe:ref-nachher balkon:nb-079
marburg bad:badsanierung-beleg-2 dusche:nb-060 dicht:leistungen-untergrund terrasse:nb-088
solms gross:nb-062 bad:nb-109 fugen:nb-053 terrasse:nb-089
dillenburg dusche:bad-beleg-4 treppe:start-beleg-treppe fugen:nb-051 wohnen:nb-097
limburg dusche:start-dusche gross:nb-058 stein:nb-120 balkon:start-lage-balkon
braunfels bad:nb-086 stein:nb-127 dusche:nb-048 terrasse:start-galerie-4
butzbach wohnen:nb-009 bad:nb-030 dusche:leistungen-einstieg terrasse:start-beleg-terrasse
bad-nauheim bad:referenzen-einstieg stein:nb-125 dusche:nb-110 terrasse:nb-079
haiger bad:bad-einstieg wohnen:nb-013 dusche:nb-011 balkon:nb-074
friedberg bad:nb-045 grund:nb-006 dusche:barrierefrei-beleg-1 treppe:nb-008"""
KURZ = {"bad": "Von der Abdichtung bis zur Fuge.", "dusche": "Flacher Einstieg, Gefälle zum Ablauf.", "gross": "Wenige Fugen, ruhige Fläche.",
        "treppe": "Mit sauberen Kanten an jeder Stufe.", "terrasse": "Auf Wunsch auf Stelzlagern.", "balkon": "Gefälle, Abdichtung und neuer Belag.",
        "stein": "Für Wand, Boden und Kamin.", "wohnen": "Hält viel aus und ist leicht zu wischen.", "fugen": "Fliesen tauschen, Fugen erneuern.",
        "dicht": "Damit kein Wasser in Wand und Boden zieht.", "grund": "Erst prüfen, dann ausgleichen."}


def orte():
    daten = {s: (k, satz, tags) for s, _, k, satz, _, tags in lade()}
    for nr, z in enumerate(ORTE.split("\n"), 132):
        slug, *teile = z.split()
        karte, satz, tags = daten[slug]
        ort = KARTE[slug][0]
        yield {"id": f"R{nr}", "titel": f"Fliesenleger in {ort}", "ziel": f"/standorte/{slug}", "satz": satz + " Die Fotos zeigen Beispiele unserer Arbeit.",
               "frage": "Was möchten Sie neu fliesen lassen?", "tags": tags,
               "szenen": [f"karte:{slug}|{karte.replace(': ', '|') if ': ' in karte else (karte + '|Von hier aus fahren wir zu Ihnen.' if slug == 'asslar' else karte.replace(' von', '|von'))}".replace("|unser", "|Unser").replace("|von", "|Von").rstrip(".") + "."]
               + [f"{f}|{LEISTUNG[a][0]}|{KURZ[a]}" for a, f in (t.split(":") for t in teile)]}


# Leistung und Ort R145 bis R183, passend zu den Seiten /leistungen/<bad|aussen|wohnen>/<ort>: Karte, dann vier Beispiele.
# Je Leistung: Titel, Titel über den Fotos, Hashtags, Sätze, Fragen, danach Fotos (Blickfang | Einzelheit | Arbeitsschritt).
LEISTUNG_ORT = [("bad", "Badsanierung in", "Unsere Bäder: echte Fotos", "#badsanierung #badezimmer #badideen",
                 ["Wir erneuern Bäder und bauen Duschen ohne Stufe.", "Aus dem alten Bad wird ein neues, von der Abdichtung bis zur letzten Fuge.",
                  "Statt der Wanne bauen wir auf Wunsch eine Dusche ohne Stufe.", "Wohnen Sie während der Arbeit im Haus? Dann schützen wir die Räume vor Staub."],
                 ["Was stört Sie an Ihrem Bad am meisten?", "Wanne oder Dusche: Was hätten Sie gern?"], """
nb-083|Dusche und Wanne|Beides in einem Bad.
start-dusche|Dusche ohne Stufe|Mit Glaswand und großen Fliesen.
nb-110|Runde Duschwand|Mit Mosaik belegt.
start-bad|Bad im Dachgeschoss|Dusche hinter Glas, beige Fliesen.
nb-070|Schwarze Marmoroptik|Dunkel mit heller Äderung.
nb-026|Dusche unter dem Fenster|Mit Rinne und Nische.
leistungen-einstieg|Licht in der Dusche|Zwei schmale Leisten in der Wand.
nb-001|Grüne Marmoroptik|Eine Wand als Blickfang.
badsanierung-einstieg|Blaue Ornamente|Rund um die Badewanne.
referenzen-einstieg|Weiße Marmoroptik|Hell und ruhig.
nb-125|Travertin an der Wanne|Echter Naturstein.
bad-einstieg|Helles Bad|Mit Dusche hinter Glas.
nb-045|Grüne Stäbchen|Schmale Fliesen an der Rückwand.
--
nb-085|Punktablauf|Der Boden neigt sich zum Ablauf.
nb-098|Zwei Nischen|Platz fürs Shampoo, ganz ohne Regal.
nb-048|Duschrinne|Das Gefälle geht nur in eine Richtung.
nb-064|Gäste-WC|Hier halbhoch gefliest.
start-galerie-1|Sitzbank in der Dusche|Mit Mosaik belegt.
nb-109|Bordüre aus Rauten|Schräg verlegte Fliesen in Beige.
nb-022|Wanne unter der Schräge|So wird der Platz genutzt.
nb-046|Große Fliesen|Weniger Fugen, weniger putzen.
nb-101|Eine Wand betonen|Mit Mosaik hinter dem WC.
barrierefrei-einstieg|Muster am Boden|Dazu weiße Fliesen an der Wand.
nb-082|Bis ans Fenster gefliest|Dazu zwei Nischen und ein Punktablauf.
nb-099|Nische mit Metallkante|Oben ein Band aus Mosaik.
nb-014|Boden in Holzoptik|Dazu große Fliesen in der Dusche.
--
ueber-einstieg|Abdichtung|Im Bad nach DIN 18534. Hier ein Balkon.
nb-043|Vorbereiten|Erst der Untergrund, dann die Fliesen.
nb-093|Eben verlegen|Klemmen halten alles auf einer Höhe.
nb-031|Gefälle zum Ablauf|Mit schrägen Schnitten im Boden.
nb-095|Genaue Ausschnitte|Für Spülung und Anschlüsse."""),
                ("aussen", "Balkon und Terrasse in", "Balkon und Terrasse: echte Fotos", "#balkon #terrasse #balkonsanierung",
                 ["Wir machen Balkone und Terrassen dicht und verlegen einen neuen Belag.", "Ein Balkon braucht Gefälle vom Haus weg. Das prüfen wir zuerst.",
                  "Platten für die Terrasse legen wir auch auf Stelzlager. Regen läuft darunter ab.", "Auch Außentreppen und Eingänge fliesen wir neu."],
                 ["Balkon oder Terrasse: Was ist bei Ihnen dran?", "Wann waren Sie zuletzt gern auf Ihrem Balkon?"], """
balkon-einstieg-hell|Terrasse in Hellgrau|Große Platten, viel Licht.
start-galerie-3|Balkon in Anthrazit|Versetzt verlegt.
nb-078|Dachterrasse|Graue Fliesen, versetzt verlegt.
start-beleg-terrasse|Terrasse in Blaugrau|Passt gut zu Holz.
nb-088|Platten in Betonoptik|Regen läuft durch die offenen Fugen ab.
ort-terrasse-erdtoene|Terrasse in Erdtönen|Mit Beet am Rand.
start-lage-balkon|Balkon in Hellgrau|Große Fliesen, weißes Geländer.
start-galerie-4|Terrasse mit Geländer|Große Platten in Hellgrau.
balkon-beleg-2|Balkon in Rosébraun|Mit geraden Fugen.
nb-074|Balkon in Steinoptik|Mit passendem Sockel.
nb-089|Terrasse mit Podest|Graue Platten mit offenen Fugen.
balkon-beleg-3|Rustikale Terrasse|Mit einem Rost für das Wasser.
nb-079|Dachterrasse von oben|Graue Fliesen, weißes Geländer.
--
kontakt-eingang|Stufen am Eingang|Ein Profil schützt die Kante.
start-beleg-treppe|Außentreppe|Anthrazit, bis zur Haustür.
balkon-beleg-aluprofil|Sauberer Rand|Mit einem Profil aus Aluminium.
ref-nachher|Treppe in Terrakotta|Mit hellen Kanten.
nb-073|Übergang zur Treppe|Mit Kantenprofil und Sockel.
nb-076|Treppe zum Keller|Dunkle Kanten, gut zu sehen.
balkon-beleg-anthrazit|Balkon am Haus|Dunkle Fliesen bis an die Wand.
nb-008|Hauseingang|Podest und Stufen aus großen Fliesen.
nb-077|Ablauf an der Treppe|Damit kein Wasser stehen bleibt.
--
ueber-einstieg|Erst abdichten|Dichtband schließt die Ränder.
balkon-stelzlager|Platten auf Stelzlagern|Ganz ohne Mörtel.
start-galerie-6|Gefälle vom Haus weg|Mindestens 1,5 bis 2 %."""),
                ("wohnen", "Fliesen verlegen in", "Böden und Wände: echte Fotos", "#fliesenverlegen #bodenfliesen #wohnideen",
                 ["Wir verlegen Fliesen in Wohnräumen, Küchen, Fluren und auf Treppen.", "Große Fliesen haben weniger Fugen. Sie sind seit 2014 ein Schwerpunkt bei uns.",
                  "Haben Sie eine Fußbodenheizung? Dann stimmen wir den Aufbau darauf ab.", "Vor dem Verlegen prüfen wir, ob der Boden eben und trocken genug ist."],
                 ["Welcher Raum soll neu werden?", "Fliesen im Wohnzimmer: ja oder nein?"], """
nb-061|Wohnraum|Große helle Fliesen bis zum Fenster.
nb-013|Küche|Achtecke in Grau und Weiß.
nb-009|Holzoptik|Dielen aus Keramik.
nb-004|Treppenhaus|Sterne rund um die Treppe.
nb-044|Große Fliesen|Schmale Fugen, ruhige Fläche.
nb-049|Patchwork|Viele Muster, ein Boden.
nb-112|Flur|Mehrere Größen, ein Muster.
nb-058|Zwei Räume, ein Boden|Die Fugen laufen durch.
nb-023|Betonoptik|Ein dunkler, ruhiger Boden.
nb-063|Heller Flur|Große Fliesen bis zur Treppe.
nb-054|Neubau|Große helle Fliesen, frisch verlegt.
nb-097|Frisch verfugt|Boden in Holzoptik.
nb-062|Gerade Fugen|Durch den ganzen Raum.
--
nb-102|Wand am Ofen|Aus Bruchmosaik, von Hand gesetzt.
fliesen-fischgraet|Fischgrät|Schmale Fliesen an der Wand.
nb-123|Kamin|Echter weißer Marmor.
ort-gaeste-wc|Gäste-WC|Schmale weiße Fliesen.
nb-103|Türrahmen|Eingefasst mit Mosaik.
nb-096|Holz? Nein, Fliese|Hier an der Wand.
kontakt-eingang|Treppe|Saubere Kanten an jeder Stufe.
nb-127|Naturstein|Travertin rund ums Fenster.
nb-064|Kleine Räume|Auch hier passen große Fliesen.
--
nb-006|Boden prüfen|Erst prüfen, dann ausgleichen.
nb-093|Eben verlegen|Klemmen halten alles auf einer Höhe.
nb-024|Vorbereiten|Mit Randstreifen an den Wänden.
nb-005|Alter Boden raus|Mit möglichst wenig Staub.""")]
FOLGE = {titel: folge for _, titel, folge, *_ in LEISTUNG_ORT}  # Titel über den Fotos, ohne Ortsnamen


def leistung_ort():
    daten, nr = {s: (k, tags) for s, _, k, _, _, tags in lade()}, 145
    slugs = [z.split()[0] for z in ORTE.split("\n")]
    for li, (kurz, titel, _, htags, saetze, fragen, fotos) in enumerate(LEISTUNG_ORT):
        blick, einzel, arbeit = [t.strip().split("\n") for t in fotos.split("\n--\n")]
        for i, slug in enumerate(slugs):
            karte, tags = daten[slug]
            weg = {"asslar": "Unser Betrieb sitzt hier in Aßlar.", "wetzlar": "Unser Betrieb sitzt gleich nebenan in Aßlar, unser Lager im Dillfeld."}.get(slug, f"Nach {KARTE[slug][0]} sind es {karte[0].lower() + karte[1:]}.")
            tags = " ".join(h for h in tags.split() if h not in ("#naturstein", "#barrierefreiesbad", "#küchenboden", "#marmor", "#neubau") and (kurz == "bad" or "badsanierung" not in h))
            j = i + li * 4  # je Leistung versetzt, damit ein Ort nicht dreimal dieselbe Stelle bekommt
            yield {"id": f"R{nr}", "titel": f"{titel} {KARTE[slug][0]}", "ziel": f"/leistungen/{kurz}/{slug}", "satz": f"{saetze[i % 4]} {weg} Die Fotos zeigen Beispiele unserer Arbeit.",
                   "frage": fragen[i % 2], "tags": f"{tags} {htags}",
                   "szenen": [f"karte:{slug}|" + ("Hier ist unser Betrieb|Von hier aus fahren wir zu Ihnen." if slug == "asslar" else "Gleich nebenan|Unser Lager liegt im Dillfeld." if slug == "wetzlar" else karte.replace(" von", "|Von") + "."),
                              blick[j % len(blick)], einzel[j % len(einzel)], arbeit[j % len(arbeit)], einzel[(j + 5) % len(einzel)]]}
            nr += 1


def bloecke():
    for b in (DATEN.strip() + "\n\n" + FRAGEN.strip() + "\n\n" + RUNDE2.strip()).split("\n\n"):
        kopf, *szenen = b.strip().split("\n")
        rid, titel, ziel, satz, frage, tags = kopf.split("|")
        yield {"id": rid, "titel": titel, "ziel": ziel, "satz": satz, "frage": frage, "tags": tags, "szenen": szenen}
    yield from orte()
    yield from leistung_ort()


REELS_NEU = {b["id"]: (b["titel"], b["szenen"]) for b in bloecke()}


def texte():
    out = {}
    for b in bloecke():
        tags = " ".join(dict.fromkeys(f"{b['tags']} {STANDARD}".split()))
        anfang = f"{b['titel']}\n\n{b['satz']}\n\n{b['frage']}\n\n"
        out[b["id"]] = {"titel": b["titel"], "ziel": b["ziel"], "instagram": anfang + f"Kostenfreier Termin vor Ort: Link in Bio.\n\n{tags}",
                        "facebook": anfang + f"Mehr dazu und kostenfreier Termin vor Ort: https://www.tezgel.de{b['ziel']}?utm_source=facebook&utm_medium=social&utm_campaign=reel-{b['id'].lower()}"}
    return out
