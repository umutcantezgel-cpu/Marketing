"""Reihe „Häufige Frage“ (R201 bis R240): eine Frage, drei kurze Antworten. Aufbau der Blöcke wie in reels_daten.py, wird dort eingelesen.

Alle Antworten stammen von tezgel.de (Seiten /faq, /beratung, /foerderung, /schadensanalyse, /leistungen, /fliesen, /untergrund-abdichtung und die Blogartikel).
Ausnahme R216: Dass KfW-Kredit und Steuerbonus nicht für dieselbe Arbeit gehen, steht in § 35a Absatz 3 EStG.
"""
FRAGEN = """
R201|Was kostet der Termin vor Ort?|/beratung|Nichts. Die Beratung am Telefon und der Termin bei Ihnen zu Hause sind kostenfrei und verpflichten Sie zu nichts.|Was möchten Sie als Nächstes fliesen lassen?|#beratung #badsanierung #renovierung #eigenheim
nb-083|Nichts|Beratung und Termin sind kostenfrei.
nb-062|30 bis 45 Minuten|Bei großen Projekten auch eine Stunde.
nb-026|Entscheiden Sie in Ruhe|Der Termin verpflichtet Sie zu nichts.

R202|Bekomme ich einen festen Preis?|/fliesen/festpreisangebot|Ja. Nach dem kostenfreien Termin vor Ort bekommen Sie ein Angebot mit festem Preis, aufgeschlüsselt nach Quadratmetern und Arbeitsaufwand.|Vergleichen Sie gerade Angebote?|#festpreis #angebot #renovierung #hausbau
nb-044|Ja, nach dem Termin|Vorher wäre es nur geraten.
nb-024|Wir prüfen den Boden|Er bestimmt mit, wie viel Arbeit nötig ist.
nb-058|Dann kommt das Angebot|Nach Quadratmetern und Aufwand.

R203|Warum steht im Internet kein Preis?|/fliesen/konfigurator|Weil er selten stimmen würde. Der Aufwand hängt vor allem vom Untergrund, von der Fliesengröße und von Details wie Kanten und Abdichtung ab. Deshalb gibt es nach dem kostenfreien Termin einen festen Preis statt einer Schätzung.|Was soll bei Ihnen gefliest werden?|#festpreis #fliesenverlegung #renovierung #eigenheim
nb-049|Er würde selten stimmen|Jeder Raum ist anders.
nb-006|Der Untergrund zählt|Den sieht man erst vor Ort.
nb-090|Und die Details|Kanten, Sockel und Abdichtung.

R204|Was kostet ein neues Bad?|/bad/badsanierung|Das hängt von der Größe, der Ausstattung und dem Untergrund ab. Nach dem kostenfreien Termin vor Ort bekommen Sie ein Angebot mit festem Preis.|Wie groß ist Ihr Bad?|#badsanierung #neuesbad #badezimmer #badplanung
nb-022|Die Größe zählt|Mehr Fläche bedeutet mehr Arbeit.
nb-084|Die Ausstattung auch|Wanne, Dusche, Nischen, Glaswand.
nb-043|Und der Untergrund|Den prüfen wir beim Termin vor Ort.

R205|Wie lange dauert ein neues Bad?|/bad/badsanierung|Das hängt vom Umfang der Arbeiten ab. Den Ablauf und die Termine stimmen wir vor dem Start mit Ihnen ab, damit Ihr Alltag planbar bleibt.|Wann soll es bei Ihnen losgehen?|#badsanierung #badumbau #badplanung #eigenheim
nb-010|Das kommt darauf an|Auf den Umfang der Arbeiten.
nb-119|Alle Termine klären wir vorher|Bevor der erste Handwerker kommt.
start-beleg-dusche|So können Sie planen|Und der Alltag läuft weiter.

R206|Wer macht Wasser und Strom im Bad?|/bad/bad-aus-einer-hand|Auf Wunsch stimmen wir Ihr Bad mit befreundeten Sanitär- und Elektrobetrieben aus der Region ab, vom Abbruch bis zur Endreinigung.|Möchten Sie alles auf einmal erneuern?|#badsanierung #sanitär #handwerk #badumbau
sanierung-weg-1|Betriebe aus der Region|Für Wasser und für Strom.
nb-002|Wir stimmen alles ab|Auf Wunsch kommt Ihr Bad aus einer Hand.
start-bad|Bis alles sauber ist|Vom Abbruch bis zur Endreinigung.

R207|Kann ich vorab Fotos schicken?|/fliesenreparatur|Ja, gern per WhatsApp. Fotos helfen uns bei der ersten Einschätzung. Schreiben Sie am besten dazu, wie alt die Fliesen sind und ob schon einmal repariert wurde.|Was sollen wir uns ansehen?|#fliesenreparatur #whatsapp #handwerker #eigenheim
nb-080|Ja, per WhatsApp|Fotos helfen bei der ersten Einschätzung.
nb-076|Schreiben Sie dazu|Wie alt? Schon einmal repariert?
kontakt-eingang|Dann kommt der Termin|Kostenfrei bei Ihnen vor Ort.

R208|Eine Fliese kaputt: Muss alles neu?|/schadensanalyse|Nein. Ist nur eine Stelle betroffen und die Ursache klar, reicht oft eine Reparatur. Alles neu wird erst nötig, wenn Untergrund, Halt oder Abdichtung auf großer Fläche beschädigt sind.|Haben Sie noch Ersatzfliesen im Keller?|#fliesenreparatur #fliesenschaden #eigenheim #renovierung
nb-004|Nein, oft reicht eine Reparatur|Wenn nur eine Stelle betroffen ist.
nb-007|Erst die Ursache klären|Sonst kommt der Schaden wieder.
nb-005|Alles neu nur, wenn nötig|Zum Beispiel bei vielen losen Fliesen.

R209|Finden Sie auch ein Leck im Rohr?|/schadensanalyse|Nein. Das machen Installateure oder Firmen, die auf Lecksuche spezialisiert sind. Ist die Ursache behoben und alles trocken, erneuern wir Abdichtung und Fliesen.|Speichern Sie das Video für den Notfall.|#wasserschaden #leck #badsanierung #hausbesitzer
nb-006|Nein, das machen andere|Installateure oder Firmen für Lecksuche.
nb-043|Dann muss alles trocknen|Vorher darf nicht gefliest werden.
nb-048|Danach kommen wir|Mit neuer Abdichtung und neuen Fliesen.

R210|Schreiben Sie auch Gutachten?|/schadensanalyse|Nein. Wir sind ein Fachbetrieb für Fliesen und keine Sachverständigen. Wir beurteilen den Schaden aus Sicht des Handwerks und schlagen eine Lösung vor. Für Versicherung oder Gericht brauchen Sie öffentlich bestellte und vereidigte Sachverständige.|Kannten Sie den Unterschied?|#gutachten #fliesenschaden #bauschaden #eigenheim
nb-003|Nein|Wir sind Handwerker, keine Gutachter.
nb-080|Wir erklären den Schaden|Und schlagen eine Lösung vor.
nb-024|Für Versicherung und Gericht|Dafür gibt es vereidigte Sachverständige.

R211|Was kostet die Schadensanalyse?|/schadensanalyse|Nichts. Sie gehört zum kostenfreien Termin vor Ort. Danach bekommen Sie eine Einschätzung der Ursache und, wenn Sie möchten, ein Angebot mit festem Preis für die Lösung.|Welche Stelle macht Ihnen Sorgen?|#fliesenschaden #schadensanalyse #balkonsanierung #eigenheim
nb-077|Nichts|Sie gehört zum Termin vor Ort.
nb-007|Wir suchen die Ursache|Zum Beispiel klopfen wir die Fliesen ab.
nb-112|Danach wissen Sie Bescheid|Auf Wunsch mit festem Preis.

R212|Warum klingt meine Fliese hohl?|/schadensanalyse|Weil sie nicht mehr überall fest mit dem Boden verbunden ist. Unter Last können Kanten brechen, später lösen sich ganze Fliesen. Mit der Klopfprobe finden wir die Stellen.|Haben Sie schon mal auf Ihre Fliesen geklopft?|#hohlefliese #fliesenschaden #bodenfliesen #bauwissen
nb-063|Darunter fehlt der Halt|Sie klebt nicht mehr überall.
nb-007|Das kann schlimmer werden|Kanten brechen, Fliesen lösen sich.
nb-061|Klopfen zeigt die Stellen|Hohle Fliesen klingen anders.

R213|Zahlt die Pflegekasse eine neue Dusche?|/foerderung|Mit Pflegegrad gibt es bis zu 4.180 € pro Person dazu, zum Beispiel für eine Dusche ohne Stufe statt der Wanne. Wir schreiben den Kostenvoranschlag für Ihren Antrag.|Kennen Sie jemanden, dem das hilft?|#pflegegrad #pflegekasse #barrierefreiesbad #zuschuss
start-dusche|Bis zu 4.180 € dazu|Pro Person mit Pflegegrad.
nb-038|Zum Beispiel ohne Stufe|Eine Dusche statt der Wanne.
nb-105|Wir helfen beim Antrag|Mit dem Kostenvoranschlag für die Kasse.

R214|Reicht Pflegegrad 1 für den Zuschuss?|/foerderung|Ja. Den Zuschuss der Pflegekasse gibt es bei Pflegegrad 1 bis 5: bis zu 4.180 € pro Person, wenn der Umbau das Wohnen leichter macht.|Wussten Sie das schon?|#pflegegrad1 #pflegekasse #zuschuss #barrierefreiwohnen
nb-082|Ja|Es gibt ihn bei Pflegegrad 1 bis 5.
nb-117|Bis zu 4.180 €|Für jede Person mit Pflegegrad.
start-beleg-terrasse|Nicht nur fürs Bad|Auch für Zugänge ohne Schwelle.

R215|Wann muss ich den Zuschuss beantragen?|/foerderung|Möglichst, bevor die Arbeiten beginnen. Wir schreiben den Kostenvoranschlag, den Sie bei Ihrer Pflegekasse einreichen, und begleiten Sie bis zur Abnahme.|Speichern Sie das Video für später.|#pflegekasse #zuschuss #barrierefreiesbad #pflegegrad
nb-085|Bevor die Arbeit beginnt|Stellen Sie den Antrag früh.
nb-010|Wir schreiben auf, was es kostet|Das reichen Sie bei der Pflegekasse ein.
nb-060|Dann geht es los|Wir begleiten Sie bis zur Abnahme.

R216|Geld fürs Bad auch ohne Pflegegrad?|/foerderung|Den Zuschuss der Pflegekasse gibt es nur mit Pflegegrad. Für barrierefreie Bäder gibt es aber den KfW-Förderkredit 159 „Altersgerecht Umbauen“, und bei Handwerkerrechnungen hilft oft der Steuerbonus. Beides für dieselbe Arbeit geht nicht. Allgemeine Übersicht, keine Beratung zu Steuern oder Finanzen.|Haben Sie davon schon Gebrauch gemacht?|#förderung #kfw #handwerkerbonus #barrierefreiesbad
nb-030|Ja, zwei Wege gibt es|Nur die Pflegekasse zahlt ohne Grad nichts.
nb-048|Der KfW-Kredit 159|Für ein barrierefreies Bad.
nb-093|Oder der Steuerbonus|20 % der Arbeitskosten, höchstens 1.200 €.

R217|Braucht das Gäste-WC eine Abdichtung?|/untergrund-abdichtung/din-18534|Ohne Dusche und ohne Ablauf im Boden oft nicht. Bestehen Wand oder Boden aus Gips oder Holz, brauchen sie dort Schutz, wo Wasser spritzt.|Wie sieht Ihr Gäste-WC aus?|#gästewc #abdichtung #badezimmer #bauwissen
ort-gaeste-wc|Oft nicht|Wenn es keine Dusche und keinen Ablauf gibt.
nb-064|Auf Gips und Holz schon|Dort, wo Wasser spritzt.
nb-010|Der Untergrund entscheidet|Wir prüfen ihn vor Ort.

R218|Wer schließt den Duschablauf an?|/untergrund-abdichtung/ausgleich-gefaelle|Den Anschluss an das Abwasser macht der Installateur. Wir stimmen Höhe und Lage vorher ab, bauen das Gefälle und dichten bis an den Ablauf ab.|Rinne oder runder Ablauf?|#duschrinne #duscheohnestufe #badumbau #bauwissen
nb-031|Der Installateur|Er verbindet ihn mit dem Abwasser.
entstehung-dusche-2|Wir bauen das Gefälle|Damit alles Wasser dorthin läuft.
nb-019|Und dichten alles ab|Bis direkt an den Ablauf.

R219|Kann man die Abdichtung prüfen?|/untergrund-abdichtung/din-18534|Ja, aber nur vor dem Fliesen. Dann sieht man die Bänder in den Ecken und die Dichtungen an den Rohren noch. Am besten Fotos machen, später liegt alles unter Kleber und Fliese.|Haben Sie Fotos von Ihrer Baustelle?|#abdichtung #badsanierung #hausbau #bauherren
start-galerie-6|Ja, vor dem Fliesen|Hier an einem Balkon. Später ist sie verdeckt.
nb-056|Auf die Ecken kommt es an|Dort und an den Rohren sitzen Dichtungen.
nb-091|Machen Sie Fotos|So können Sie es später zeigen.

R220|Macht der Fliesenkleber das Gefälle?|/untergrund-abdichtung/ausgleich-gefaelle|Nein. Kleber ist für eine dünne, gleichmäßige Schicht gedacht. Das Gefälle liegt in der Schicht darunter, damit auch die Abdichtung schräg zum Ablauf führt.|Läuft das Wasser bei Ihnen gut ab?|#gefälle #duscheohnestufe #fliesenkleber #bauwissen
nb-011|Nein|Kleber ist nur für eine dünne Schicht da.
nb-043|Das Gefälle liegt darunter|Im Estrich oder mit Gefällemörtel.
entstehung-dusche-1|Dann läuft alles richtig ab|Auch das Wasser unter den Fliesen.

R221|Wie viel Gefälle braucht ein Balkon?|/balkon-terrasse/balkonsanierung|Wir planen mindestens 1,5 bis 2 % vom Haus weg. Das sind 1,5 bis 2 cm Höhe auf einen Meter. So läuft Regen schnell ab und die Türschwelle bleibt geschützt.|Bleiben bei Ihnen Pfützen stehen?|#balkon #gefälle #balkonsanierung #bauwissen
nb-078|1,5 bis 2 cm pro Meter|Das sind 1,5 bis 2 %.
nb-074|Immer vom Haus weg|So bleibt die Türschwelle geschützt.
ueber-einstieg|Auch die Abdichtung|Sie liegt darunter und braucht es genauso.

R222|Alte Badfliesen einfach überkleben?|/untergrund-abdichtung/fliesen-auf-fliesen|An der Wand geht das, wenn die alten Fliesen fest sitzen und gut vorbereitet werden. An Dusche und Wanne ersetzen alte Fliesen aber keine Abdichtung. Dort kommt eine neue darauf.|Wie alt sind Ihre Badfliesen?|#badsanierung #fliesenauffliesen #renovierung #badfliesen
nb-053|An der Wand geht das oft|Wenn die alten Fliesen fest sitzen.
nb-100|In der Dusche neu abdichten|Alte Fliesen sind keine Abdichtung.
nb-087|Auch an allen Rohren|Jeder Anschluss wird neu gedichtet.

R223|Fliese auf Fliese: Wie hoch wird das?|/untergrund-abdichtung/fliesen-auf-fliesen|So hoch wie die neue Fliese und ihr Kleber, manchmal kommt noch Ausgleich dazu. Beim Termin messen wir an Türen und Übergängen nach.|Wie viel Platz ist unter Ihren Türen?|#fliesenauffliesen #renovierung #bodenfliesen #altbau
nb-009|Neue Fliese plus Kleber|Manchmal kommt noch Ausgleich dazu.
nb-112|Wir messen an den Türen|Und an jedem Übergang.
nb-023|So passt am Ende alles|Wir klären es vor dem ersten Tag.

R224|Große Fliesen ganz ohne Fuge?|/fliesen/grossformat|Nein, eine Fuge braucht es immer. Bei großen Fliesen ist sie aber schmal, oft nur wenige Millimeter. Die genaue Breite hängt vom Format, von der Kante und vom Hersteller ab.|Mögen Sie wenige Fugen?|#großformatfliesen #fugen #bodenfliesen #feinsteinzeug
nb-001|Nein, eine Fuge muss sein|Auch bei sehr großen Fliesen.
nb-046|Aber sie ist schmal|Nur wenige Millimeter.
nb-044|Wie breit genau?|Das hängt von Fliese und Hersteller ab.

R225|Große Fliesen auf Fußbodenheizung?|/fliesen/grossformat|Ja, das passt gut, denn Keramik leitet Wärme gut. Wichtig sind ein trockener Estrich, ein Kleber, der Bewegungen mitmacht, und keine hohlen Stellen unter der Fliese.|Haben Sie schon eine Fußbodenheizung?|#fußbodenheizung #großformatfliesen #neubau #bodenfliesen
nb-062|Ja, das passt gut|Fliesen leiten Wärme gut.
nb-054|Der Estrich muss trocken sein|Das messen wir vorher.
nb-093|Alles voll verklebt|Ohne hohle Stellen darunter.

R226|Reicht mein Boden für große Fliesen?|/untergrund-abdichtung/ausgleich-gefaelle|Nicht automatisch. Was die Norm an Unebenheiten erlaubt, kann für sehr große Fliesen zu viel sein. Dann gleichen wir den Boden vorher aus.|Welche Größe soll Ihre Fliese haben?|#großformatfliesen #estrich #renovierung #bauwissen
nb-058|Nicht automatisch|Kleine Unebenheiten sind normal.
nb-061|Große Fliesen zeigen sie|An den Kanten entstehen Stufen.
nb-023|Deshalb gleichen wir aus|Dann liegt später alles eben.

R227|Wie bleiben große Fliesen eben?|/fliesen/grossformat|Mit kleinen Klemmen zwischen den Fliesen. Sie halten die Kanten auf einer Höhe, bis der Kleber fest ist. So geht das auch bei Fliesen von 120 x 278 cm.|Hätten Sie das gewusst?|#großformatfliesen #handwerk #fliesenverlegen #baustelle
nb-091|Mit kleinen Klemmen|Sie halten die Kanten auf einer Höhe.
nb-094|Bis der Kleber fest ist|Danach kommen sie wieder weg.
nb-020|Auch bei sehr großen|Zum Beispiel 120 x 278 cm.

R228|Reicht ein Messgerät für den Estrich?|/untergrund-abdichtung/estrich-belegreife|Nein. Elektronische Geräte zeigen, wo es feuchter ist als anderswo. Als Nachweis vor dem Fliesen zählt die CM-Messung.|Bauen Sie gerade?|#estrich #neubau #hausbau #bauwissen
nb-006|Nein|Es zeigt nur, wo es feuchter ist.
nb-024|Sicher ist die CM-Messung|Sie zählt als Nachweis.
nb-044|Erst dann wird gefliest|Sonst drohen Risse und hohle Stellen.

R229|Wie lange muss Estrich trocknen?|/untergrund-abdichtung/estrich-belegreife|Eine feste Regel gibt es nicht. Raumklima, Dicke, Art des Estrichs und Lüften ändern die Zeit stark. Verlässlich ist nur die Messung.|Wie alt ist Ihr Estrich?|#estrich #neubau #bauherren #hausbau
nb-054|Eine feste Regel fehlt|Faustregeln in Wochen sind nur grob.
nb-006|Vieles spielt mit|Dicke, Raumklima und Lüften.
nb-062|Nur Messen ist sicher|Das machen wir vor dem Verlegen.

R230|Wer heizt den Estrich auf?|/untergrund-abdichtung/estrich-belegreife|Das machen Estrichleger oder Heizungsbauer. Wir prüfen das Protokoll und messen vor dem Verlegen, wie feucht der Estrich noch ist.|Steht das bei Ihnen gerade an?|#estrich #fußbodenheizung #neubau #hausbau
nb-024|Nicht der Fliesenleger|Sondern Estrichleger oder Heizungsbauer.
nb-061|Wir prüfen das Protokoll|Und messen die Feuchte nach.
nb-058|Dann kommen die Fliesen|Auf einen trockenen Boden.

R231|Verhindert eine Matte jeden Riss?|/untergrund-abdichtung/entkopplung|Nein, eine Garantie gibt es nicht. Eine Entkopplungsmatte unter den Fliesen fängt kleine Bewegungen ab. Große Bewegungen oder ein Boden, der sich durchbiegt, bleiben ein Problem.|Haben Sie Risse im Boden?|#entkopplungsmatte #altbau #bodenfliesen #bauwissen
nb-049|Nein, aber viele kleine|Sie liegt unter den Fliesen.
nb-006|Große Bewegungen nicht|Zum Beispiel, wenn der Boden sich biegt.
nb-063|Trotzdem oft sinnvoll|Etwa auf Decken aus Holzbalken.

R232|Macht eine Matte den Boden leiser?|/untergrund-abdichtung/entkopplung|Nicht automatisch. Entkopplung und Schutz vor Trittschall sind zwei verschiedene Aufgaben. Einige Matten helfen etwas. Wer es wirklich leise braucht, sollte es beim ganzen Bodenaufbau einplanen.|Hört man bei Ihnen jeden Schritt?|#trittschall #bodenfliesen #altbau #bauwissen
nb-097|Nicht automatisch|Entkoppeln und Dämpfen sind zweierlei.
nb-009|Einige helfen etwas|Aber nicht jede Matte.
nb-112|Leise braucht einen Plan|Sprechen Sie uns früh darauf an.

R233|Steckt Asbest im alten Kleber?|/untergrund-abdichtung/fliesen-auf-fliesen|Bei älteren Böden und Klebern ist das nicht auszuschließen. Bei einem Verdacht nicht schleifen, stemmen oder bohren, sondern eine zugelassene Fachfirma prüfen lassen. Die Fotos zeigen neue Böden von uns.|Wie alt ist Ihr Haus?|#asbest #altbau #altbausanierung #renovierung
nb-013|Das ist möglich|Bei älteren Böden und Klebern.
nb-004|Dann nichts anrühren|Nicht schleifen, stemmen oder bohren.
nb-023|Erst prüfen lassen|Von einer zugelassenen Fachfirma.

R234|Wie zähle ich meine Treppenstufen?|/fliesen/konfigurator|Zählen Sie die Höhensprünge von unten nach oben. So viele senkrechte Flächen hat Ihre Treppe. Waagerechte Stufen sind es meist eine weniger, weil die oberste schon der Boden ist.|Wie viele Stufen hat Ihre Treppe?|#treppe #treppefliesen #außentreppe #heimwerken
kontakt-eingang|Zählen Sie jeden Höhensprung|Von unten nach oben.
nb-008|Das sind die senkrechten Flächen|Fachleute sagen Setzstufen.
start-beleg-treppe|Waagerecht: eine weniger|Ganz oben ist meist schon der Boden.

R235|Was hält auf dem Balkon Frost aus?|/balkon-terrasse/stelzlager|Frostfeste Keramikplatten mit 2 cm Dicke. Auf Stelzlagern liegen sie ohne Mörtel, und Regen läuft durch die offenen Fugen auf die Abdichtung darunter.|Was liegt auf Ihrem Balkon?|#balkon #terrassenplatten #stelzlager #frost
nb-088|Platten mit 2 cm Dicke|Aus frostfester Keramik.
balkon-stelzlager|Auf Stelzlagern|Ganz ohne Mörtel darunter.
nb-089|Mit offenen Fugen|Der Regen läuft einfach durch.

R236|Kann der alte Balkonbelag bleiben?|/balkon-terrasse/balkonsanierung|Oft ja, wenn er trägt und an der Balkontür genug Höhe bleibt. Dann wird das Gefälle verbessert und die neuen Platten kommen auf Stelzlagern darüber.|Wie hoch ist die Schwelle an Ihrer Balkontür?|#balkonsanierung #balkon #stelzlager #renovierung
nb-079|Oft ja|Wenn er fest ist und trägt.
balkon-beleg-aluprofil|Die Tür entscheidet mit|Darunter muss genug Höhe bleiben.
balkon-stelzlager|Neue Platten darüber|Auf Stelzlagern, mit besserem Gefälle.

R237|Woher kommen weiße Ränder am Balkon?|/balkon-terrasse/balkonsanierung|Das ist meist Kalk. Wasser wandert durch Fugen, Mörtel oder Beton und bringt ihn an die Oberfläche. Deshalb muss zuerst das Wasser wegbleiben. Die Fotos zeigen fertige Balkone von uns.|Sehen Sie das auch bei sich?|#balkon #ausblühungen #balkonsanierung #bauwissen
balkon-beleg-2|Das ist meist Kalk|Wasser bringt ihn nach oben.
nb-073|Also läuft Wasser hinein|Durch Fugen, Mörtel oder Beton.
ueber-einstieg|Erst das Wasser stoppen|Eine neue Abdichtung hält es ab.

R238|Rinne oder Ablauf in der Mitte?|/blog/duschrinne-oder-punktablauf|Bei der Rinne läuft das Wasser in eine Richtung, große Fliesen gehen ohne schräge Schnitte durch. Beim Ablauf in der Fläche braucht es Gefälle von allen Seiten, das passt gut zu Mosaik.|Was gefällt Ihnen besser?|#duschrinne #bodengleichedusche #badplanung #duscheohnestufe
nb-060|Rinne: ruhige Fläche|Gefälle in nur eine Richtung.
nb-085|Ablauf: schräge Schnitte|Gefälle von allen vier Seiten.
nb-038|Tipp: Mosaik am Ablauf|Kleine Fliesen passen sich gut an.

R239|Kann ich mein Bad selbst planen?|/bad/badplaner|Die ersten Schritte ja: Raum ausmessen, Ausstattung aufschreiben, Farben und Fliesen überlegen. Auf tezgel.de finden Sie Musterbäder und einen Projektcheck, den Sie uns direkt schicken können.|Was darf in Ihrem Bad nicht fehlen?|#badplanung #badideen #neuesbad #badezimmer
nb-014|Die ersten Schritte ja|Messen Sie Länge, Breite und Höhe.
nb-017|Schreiben Sie Wünsche auf|Dusche, Wanne, Licht und Farben.
start-beleg-bad|Den Rest machen wir|Musterbäder finden Sie auf tezgel.de.

R240|Rechnet mir jemand die Fliesen aus?|/fliesen/konfigurator|Ja. Der Konfigurator auf tezgel.de nennt Ihnen einen Richtwert mit Verschnitt für Ihr Muster. Die genaue Menge ermitteln wir beim kostenfreien Termin vor Ort.|Wie viele Quadratmeter sind es bei Ihnen?|#fliesenkaufen #fliesenrechner #hausbau #renovierung
nb-097|Ja, auf tezgel.de|Der Konfigurator nennt einen Richtwert.
fliesen-fischgraet|Das Muster zählt mit|Fischgrät braucht mehr Verschnitt.
nb-044|Ganz genau vor Ort|Dort messen wir selbst nach.
"""
