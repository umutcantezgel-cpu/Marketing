"""Texte der Kurzvideos (tools/kurzvideos.py). Von keinem Foto ist der Ort bestätigt, deshalb steht nie ein Ortsname bei einem Foto."""

# Zu EA-47 bis EA-94: der Satz im Video. Überschrift und Beitragstext kommen aus tools/echte_arbeiten.py.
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

# KV: Fotos, die bis 31.12. nur als Einzelbild liefen, mit neuer Überschrift und neuem Text.
# Nr | Foto(s) | Überschrift | Satz im Video | Beitragstext | Zielseite | Thema
NEU = """
01|ref-vorher>ref-nachher|Dieselbe Treppe. Nur neu.|Erst Beton, dann Terrakotta mit hellen Kanten.|Aus ausgebessertem Beton wird eine Treppe in Terrakotta. Draußen lohnt sich vorher immer der Blick auf den Untergrund: Nur wenn er trägt, halten auch die neuen Fliesen.|/treppen/aussentreppe|treppe
02|start-dusche|Einfach hineingehen|Keine Stufe, nur eine feste Glaswand.|Keine Kante, über die man steigen muss, und wenig Glas zum Abziehen. So eine Dusche ist heute praktisch und später bequem. Hätten Sie lieber mit oder ohne Glaswand?|/bad/barrierefreies-bad|bad
03|nb-080>nb-077|Auch die Kellertreppe zählt|Alter Belag herunter, Beige mit dunklen Kanten darauf.|Kellertreppen kommen oft zuletzt dran. Dabei geht man sie jede Woche: Dunkle Profile an hellen Stufen helfen, sicher unten anzukommen.|/treppen/aussentreppe|treppe
04|nb-083|Wanne oder Dusche? Beides!|Eine halbhohe Trennwand macht es möglich.|Dusche ohne Stufe und daneben die Badewanne, getrennt durch eine halbhohe Wand mit Glas. Was würden Sie behalten, wenn nur eins davon passt?|/bad/badsanierung|bad
05|nb-003>nb-004|Sterne im Treppenhaus|Ornamentfliesen, passend bis an die Holztreppe.|Die alte Holztreppe bleibt, der Boden ist neu. An der runden Antrittstufe ist jede Fliese einzeln zugeschnitten. Gefällt Ihnen alt und neu zusammen?|/treppen/treppenhaus|treppe
06|nb-001|Trauen Sie sich Grün?|Eine Wand in Grün, der Rest bleibt ruhig.|Grüne Marmoroptik an einer Wand, ruhige Töne rundherum. So wird Farbe im Bad nicht zu viel. Wäre das etwas für Sie oder lieber alles hell?|/bad/fliesen|bad
07|balkon-stelzlager|Was liegt unter den Platten?|Verstellbare Stelzlager. Regen läuft darunter ab.|Unter den Platten sitzen kleine Füße, die man in der Höhe verstellen kann. Die Fläche wird eben, der Regen läuft darunter weg und einzelne Platten lassen sich wieder anheben.|/balkon-terrasse/stelzlager|balkon
08|nb-085|Warum diese schrägen Schnitte?|Der Boden fällt von allen Seiten zum Ablauf.|Damit das Wasser von jeder Seite zum Ablauf läuft, wird der Duschboden in vier flache Dreiecke geteilt. Die Schnitte müssen sich genau in der Mitte treffen. Kannten Sie den Grund?|/blog/duschrinne-oder-punktablauf|bad
09|nb-013|Achtecke für die Küche|Dunkle Fliesen rahmen das Muster ein.|Ein Muster wirkt am besten, wenn es einen Rahmen bekommt. Hier laufen dunkle Fliesen rund um die Achtecke. Wäre so ein Boden in Ihrer Küche denkbar?|/fliesen/kueche|fliesen
10|nb-071|Ist das Holz in der Dusche?|Nein, Fliesen in Holzoptik. Wasser macht ihnen nichts aus.|Von Weitem sieht die Rückwand aus wie Holz. Es sind Fliesen: kein Ölen, kein Aufquellen, einfach abwischen. Hätten Sie es erkannt?|/fliesen/holzoptik|bad
11|nb-043>nb-038|Nur die Dusche neu? Geht.|Die Fliesen drumherum sind geblieben.|Manchmal ist nur ein Teil vom Bad in die Jahre gekommen. Hier ist die Duschfläche neu, mit Mosaik und Bodenablauf. Ob das bei Ihnen auch geht, sehen wir vor Ort.|/bad/barrierefreies-bad|bad
12|nb-102|Eine Wand aus Bruchstücken|Jedes Stück von Hand gesetzt.|Kein Stück ist wie das andere, und trotzdem ergibt es ein Bild. So eine Wand hinter dem Ofen entsteht nur in Handarbeit. Wo könnten Sie sich so etwas vorstellen?|/naturstein|naturstein
13|nb-093|Wozu die vielen Klemmen?|Sie halten große Fliesen auf einer Höhe, bis der Kleber fest ist.|Je größer die Fliese, desto eher sieht man eine kleine Kante. Die Klemmen ziehen alle Platten auf eine Höhe. Ist der Kleber fest, kommen sie weg.|/fliesen/verlegetechnik|fliesen
14|nb-022|Die Wanne unter die Schräge|Zum Stehen zu niedrig, zum Baden genau richtig.|Unter der Dachschräge ist oft Platz, den keiner nutzt. Für eine Badewanne reicht die Höhe meistens aus. Haben Sie auch so eine Ecke im Bad?|/bad/badsanierung|bad
15|start-beleg-treppe|Der erste Eindruck zählt|Stufen und Brüstung in Anthrazit, helle Kanten.|Bevor jemand Ihre Küche oder Ihr Bad sieht, steht er auf Ihrer Treppe. Anthrazit mit hellen Linien wirkt aufgeräumt, und jede Stufe ist gut zu erkennen.|/treppen/aussentreppe|treppe
16|nb-045|Klein trifft groß|Schmale grüne Fliesen neben großen grauen.|Eine Wand mit schmalen Fliesen, daneben große Platten: Das kleine Format fällt auf, das große hält den Raum ruhig. Welche Farbe hätten Sie genommen?|/bad/fliesen|bad
17|ueber-einstieg|Das Wichtigste sieht man später nicht|Die Abdichtung kommt vor den Fliesen.|Auf dem Balkon schützt nicht die Fliese vor Wasser, sondern die Abdichtung darunter. Das blaue Band sichert die Ränder. Danach verschwindet alles unter dem neuen Belag.|/balkon-terrasse/balkonsanierung|balkon
18|nb-070|Schwarz in der Dusche?|Dunkle Platten mit heller Äderung und Duschrinne.|Dunkle Fliesen wirken edel, zeigen aber auch Kalk. Wer nach dem Duschen kurz abzieht, hat lange Freude daran. Wäre Schwarz etwas für Ihr Bad?|/fliesen/grossformat|bad
19|nb-049|Muster statt Teppich|Patchworkfliesen in Grau, Blau und Braun.|Der Boden bringt das Muster schon mit, da braucht es keinen Teppich mehr. Auch der Sockel ist passend dazu gefliest. Zu bunt oder genau richtig?|/fliesen/verlegemuster|fliesen
20|nb-084|Wohin mit dem Shampoo?|In die Trennwand: zwei geflieste Nischen.|Flaschen auf dem Wannenrand stehen immer im Weg. Zwei Nischen in der Trennwand schaffen Platz, ohne dass etwas an die Wand gebohrt wird. Am besten gleich mitplanen.|/blog/wandnischen-dusche-planen|bad
21|nb-088|Große Platten, offene Fuge|So wirkt die Terrasse ruhig.|Große Platten in Betonoptik, dazwischen offene Fugen. Das Auge hat wenig Linien, die Terrasse wirkt größer. Groß oder klein, was liegt bei Ihnen?|/balkon-terrasse/terrassenplatten|balkon
22|bad-beleg-1|Licht am Wannenrand|Dazu Ornamentfliesen am Boden.|Abends reicht oft ein kleines Licht. Hier läuft es als Linie direkt am Wannenrand. Solche Leitungen gehören in den Plan, bevor gefliest wird.|/bad/fliesen|bad
23|nb-123|Marmor für den Kamin|Weiß mit kleinen schwarzen Einlegern.|Weißer Marmor, schwarze Akzente, dazu eine Ablage aus dunklem Stein. Am Kamin darf Naturstein zeigen, was er kann. Heller oder dunkler Stein, was passt zu Ihnen?|/naturstein/marmor-kalkstein|naturstein
25|nb-094|Fischgrät geht auch an der Wand|Holzoptik neben großen grauen Platten.|Fischgrät kennt man vom Parkett. Als Fliese passt das Muster auch an die Wand. Boden oder Wand, wo gefällt es Ihnen besser?|/fliesen/verlegemuster|fliesen
26|referenzen-einstieg|Weiß bis unter die Decke|Sieht aus wie Marmor, ist aber Fliese.|Raumhoch gefliest, in Weiß mit grauer Äderung. Als Fliese muss die Marmoroptik nicht imprägniert werden. Echter Marmor oder Fliese, was wäre Ihre Wahl?|/bad/fliesen|bad
27|nb-078|Terrasse über den Dächern|Viele Kanten, eine saubere Fläche.|Hier treffen Ziegel, Metall und Geländer auf die neuen Fliesen. An solchen Übergängen entscheidet sich, ob eine Dachterrasse dicht bleibt.|/balkon-terrasse/balkonsanierung|balkon
29|nb-061|Ein Boden für alle Räume|Große helle Fliesen laufen einfach durch.|Kein Wechsel an der Tür, keine Schiene zum Hängenbleiben. Wenn der Boden durchläuft, wirken die Räume größer. Bauen Sie gerade?|/fliesen/neubau|fliesen
30|barrierefrei-beleg-1|Hinsetzen beim Duschen|Eine geflieste Bank in der Ecke, Mosaik am Boden.|Die Bank in der Ecke braucht wenig Platz und hilft jeden Tag, vom Füßewaschen bis zum Abstellen. Hätten Sie gern eine in Ihrer Dusche?|/bad/barrierefreies-bad|bad
31|nb-076|Sehen Sie jede Stufe?|Dunkle Kanten auf hellen Fliesen.|Auf langen Treppen verschwimmen helle Stufen schnell zu einer Fläche. Eine dunkle Kante ändert das. Kleiner Aufwand beim Fliesen, großer Unterschied beim Gehen.|/treppen/aussentreppe|treppe
32|nb-095|Hier zählt jeder Millimeter|Die Ausschnitte fürs WC müssen genau sitzen.|Schwarze Platten verzeihen keinen schiefen Schnitt. Rund um Drückerplatte und Abfluss wird deshalb zweimal gemessen und einmal geschnitten.|/bad/fliesen|bad
33|nb-110|Eine Dusche mit Rundung|Mosaik folgt jeder Form.|Große Fliesen lassen sich nicht biegen, Mosaik schon: Viele kleine Steine legen sich um die runde Wand. Rund oder eckig, was gefällt Ihnen?|/bad/fliesen|bad
34|start-bad|Neues Bad unterm Dach|Glaswand, große beige Fliesen, viel Tageslicht.|Im Dachgeschoss ist jede Wand ein bisschen anders. Mit großen Fliesen in einem Ton kommt Ruhe hinein, und die Glaswand lässt das Licht durch.|/bad/badsanierung|bad
35|nb-112|Durcheinander? Nein, ein Muster|Römischer Verband: mehrere Formate, ein Bild.|Große und kleine Fliesen scheinbar bunt gemischt, dabei wiederholt sich alles nach Plan. Das nennt sich Römischer Verband. Haben Sie das Muster erkannt?|/fliesen/flur-diele|fliesen
36|leistungen-einstieg|Licht in der Duschwand|Zwei Lichtleisten, Sitzbank und Mosaik.|Die Lichtleisten sitzen bündig in der Wand. Dafür müssen Kabel und Tiefe feststehen, lange bevor gefliest wird. Fragen Sie am besten früh danach.|/bad/fliesen|bad
37|balkon-einstieg-hell|Tür auf, Terrasse|Große hellgraue Platten direkt am Haus.|Wer im Sommer auf der neuen Terrasse sitzen will, plant sie im Winter. Helle Platten werden in der Sonne außerdem weniger heiß als dunkle.|/balkon-terrasse/terrassenplatten|balkon
38|nb-048|Dusche ganz ohne Tür|Eine geflieste Trennwand reicht.|Eine Wand mit Nische, die Rinne hinten, keine Stufe vorne. Ohne Tür gibt es auch keine Dichtung, die mit der Zeit gelb wird. Mit oder ohne Tür, was mögen Sie lieber?|/bad/barrierefreies-bad|bad
39|nb-125|Baden zwischen Naturstein|Travertin, diagonal verlegt, mit Rautenbordüre.|Travertin hat kleine Poren und viele Töne. Deshalb sieht jede Wand anders aus. Damit er schön bleibt, wird er geschützt und mild gereinigt.|/naturstein|naturstein
40|nb-082|Wenig Platz? Alles drin!|Dusche, WC und zwei Nischen auf wenig Raum.|Ohne Stufe und mit Nischen statt Regalen bleibt auch im kleinen Bad Platz zum Drehen. Wie groß ist Ihr Bad?|/bad/badsanierung|bad
41|start-beleg-terrasse|Blaugrau am Steingarten|Passt zu Holzfenstern und Garten.|Die Farbe der Terrasse darf sich am Haus orientieren. Hier greift Blaugrau den Steingarten auf. Bringen Sie beim Aussuchen ruhig ein Foto vom Haus mit.|/balkon-terrasse/terrassenplatten|balkon
42|nb-101|Mosaik im kleinsten Raum|Stäbchen in Natursteinoptik hinter dem WC.|Im Gäste-WC reicht eine einzige Wand für den großen Auftritt. Weil die Fläche klein ist, darf es hier auch ein besonderes Mosaik sein.|/blog/gaeste-wc-fliesen|bad
43|barrierefrei-einstieg|Metrofliesen gehen immer|Weiß und versetzt, dazu ein gemusterter Boden.|Weiße Metrofliesen passen zu fast jedem Boden, auch zu einem mit Muster. Mit heller Fuge wirken sie ruhig, mit dunkler sieht man jede Reihe. Welche Fuge nehmen Sie?|/bad/fliesen|bad
44|nb-098|Baustelle oder schon Dusche?|Beides. Fugen, Glas und Armaturen kommen noch.|Große Platten in Anthrazit, zwei Nischen, überall Klemmen. Noch sieht es wild aus, aber alle Kanten sitzen schon. Zeigen Sie gern Ihre eigene Baustelle.|/blog/wandnischen-dusche-planen|bad
45|kontakt-eingang|Kanten, die etwas aushalten|Helle Profile schützen jede Stufe.|An der Vorderkante einer Stufe wird am meisten getreten. Ein Profil schützt die Fliese genau dort und macht die Stufe gut sichtbar.|/treppen/aussentreppe|treppe
46|badsanierung-einstieg|Ein Streifen Blau genügt|Große helle Fliesen lassen ihn wirken.|Muster muss nicht überall sein. Ein Streifen mit blauen Ornamenten an der Wanne, der Rest bleibt hell. Welche Farbe hätte Ihr Streifen?|/bad/badsanierung|bad
""".strip()
