"""Weitere Reels (R17 bis R84) mit Texten. Nur echte Fotos, Aussagen von tezgel.de. Wird von reels.py eingelesen.

Je Block: Nr|Titel|Zielseite|Satz im Text|Frage|Hashtags, danach je Szene Foto|Zeile oder Foto|Überschrift|Satz (Paar a>b = vorher und nachher).
Tipp-Reels beginnen ab R37.
"""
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
"""


def bloecke():
    for b in DATEN.strip().split("\n\n"):
        kopf, *szenen = b.strip().split("\n")
        rid, titel, ziel, satz, frage, tags = kopf.split("|")
        yield {"id": rid, "titel": titel, "ziel": ziel, "satz": satz, "frage": frage, "tags": tags, "szenen": szenen}


REELS_NEU = {b["id"]: (b["titel"], b["szenen"]) for b in bloecke()}


def texte():
    out = {}
    for b in bloecke():
        anfang = f"{b['titel']}\n\n{b['satz']}\n\n{b['frage']}\n\n"
        out[b["id"]] = {"titel": b["titel"], "ziel": b["ziel"], "instagram": anfang + f"Kostenfreier Termin vor Ort: Link in Bio.\n\n{b['tags']} {STANDARD}",
                        "facebook": anfang + f"Mehr dazu und kostenfreier Termin vor Ort: https://www.tezgel.de{b['ziel']}?utm_source=facebook&utm_medium=social&utm_campaign=reel-{b['id'].lower()}"}
    return out
