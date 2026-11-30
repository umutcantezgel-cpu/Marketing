# Tägliches Posten über Buffer

Claude Code plant jeden Morgen die Coday-Posts in Buffer ein: 3 Feed-Posts pro Tag auf allen verbundenen Coday-Kanälen,
heute und die nächsten 2 Tage. Buffer veröffentlicht sie zur geplanten Zeit. Mittags kommt ein Website-Showcase (Video
einer Kunden-Website), solange freigegebene Showcase-Posts da sind. Bad & Energie und Tezgel sind vorbereitet, haben aber
noch keinen Kanal; für sie wird nichts angelegt (alter Metricool-Weg, unverändert).

| Datei | Inhalt |
| --- | --- |
| [einstellungen.json](einstellungen.json) | Uhrzeiten, Slots, Kanäle, Links, Wiederholung und Vorlauf pro Firma, zurückgehaltene Posts |
| [plan.json](plan.json) | Tagesplan aller Firmen |
| Tagesplan pro Firma | [Coday](../Coday/tagesplan.md) · [Bad & Energie](../Bad-und-Energie/tagesplan.md) · [Tezgel](../Tezgel/tagesplan.md): Bild oder Video und Text pro Slot, dazu alles, was auf eine Freigabe wartet |
| [geprueft.txt](geprueft.txt) | freigegebene Posts (auch Showcase-Posts) |
| [log.csv](log.csv) | was in Buffer (oder noch in Metricool) liegt und ob es veröffentlicht wurde; pro Post und Kanal zählt der letzte Eintrag |
| [ANLEITUNG.md](ANLEITUNG.md) | Ablauf der täglichen Aufgabe |
| [UEBERGABE.md](UEBERGABE.md) | Stand, offene Punkte und Aufgaben in dieser Sitzung |
| [../Coday/showcase/](../Coday/showcase/) | Showcase: Quellen aus codayweb.de/de/work, Posts und Texte |

## Was die Automation macht

- **Slots:** Coday hat 3 feste Slots pro Tag, werktags 7:30, 12:30 und 18:00 Uhr, am Wochenende 10:00, 14:00 und
  18:30 Uhr (`feed_zeiten`). Jeder Slot wird gefüllt, in dieser Reihenfolge:
  1. **Mittags-Slot** (`showcase_slot`): ein freigegebener Showcase-Post, falls einer passt.
  2. Posts, die noch nie draußen waren, im Wechsel der Themen. Saison-Posts kommen nur in ihrem Zeitfenster und gehen
     vor, wenn das Fenster bald endet.
  3. **Wiederholungen:** zeitlose Bild-Posts frühestens nach `wiederholung_tage` (90) Tagen, der älteste zuerst.
     Zeitlos heißt: ohne Zeitfenster, ohne Faktencheck (⚠️), nicht in `zurueckhalten`, ohne Datum, Monat oder Jahreszeit
     im Text. Liste: `python3 tools/posting.py zeitlos`. Einzelne Posts schließt `nicht_wiederholen` aus.
  4. Bleibt ein Slot trotzdem leer, darf ein Showcase-Post auch dort laufen.
  5. Reicht der Vorrat nicht, bleibt der Slot leer. `vorrat` und der Tagesplan warnen ab 14 Tagen vorher und nennen,
     wie viele Posts fehlen.
- **Täglich neu geplant:** Was im Log steht, behält Tag und Slot. Was der vorige Lauf für die Vorlauf-Tage geplant hat,
  ebenfalls; so findet die Duplikat-Prüfung einen angelegten, aber nicht eingetragenen Post, statt ihn an einem anderen
  Tag ein zweites Mal anzulegen.
- **Vorlauf:** Buffer gratis erlaubt 10 geplante Posts pro Kanal. Bei 3 Posts pro Tag passen heute plus 2 Tage
  (`vorlauf_tage` 2 bei Coday). Meldet Buffer trotzdem ein Limit, senkt die Aufgabe den Wert mit
  `posting.py vorlauf coday N` und meldet es. Mit Buffer Essentials (unbegrenzt) kann er zurück auf 7.
- **Kontrolle:** Jeden Morgen gleicht die Aufgabe die Posts der Vortage mit `list_posts` ab und trägt
  `veroeffentlicht`, `gescheitert` (mit der Meldung von Buffer) oder `fehlt` ein. Ganz gescheiterte oder fehlende
  Feed-Posts kommen wieder in den Plan. Ein Post, der zweimal scheitert, bleibt liegen.
- **Übergang von Metricool:** Posts mit rein numerischer ID im Log (zurzeit CD-100 am 3.12.) liegen noch in Metricool.
  Metricool veröffentlicht sie selbst, sie belegen ihren Slot und werden nie zusätzlich über Buffer angelegt.
  Kontrolliert werden sie mit `getScheduledPosts`; ein Fehler dort stoppt den Buffer-Weg nicht.
- **Kanäle:** Jeder Coday-Kanal, der in Buffer verbunden ist, wird automatisch übernommen (`posting.py kanaele`),
  außer denen unter `buffer_ausgeschlossen`. Instagram muss ein Business-Konto sein und Facebook eine Seite, sonst
  verschickt Buffer nur Erinnerungen.
- **Texte pro Netzwerk:**
  - Instagram: Caption mit allen Hashtags und „Link in Bio“.
  - Facebook und LinkedIn: Link mit UTM-Parametern und 3 Hashtags.
  - Google-Unternehmensprofil: ohne Hashtags, 1 Bild, Button „Mehr erfahren“. Posts mit Telefonnummer, DM- oder
    Kommentar-Aufruf lässt es aus. Texte über 1500 Zeichen kürzt `short()`.
  - Threads, Bluesky und X: kurz, mit Link.
  - Captions selbst bleiben unverändert.
- **Limits:** `python3 tools/posting.py pruefen` prüft jeden geplanten Post auf jedem Netzwerk gegen die Limits von
  Buffer: Zeichen in UTF-16, Instagram 2196 Zeichen und 30 Hashtags, Bilder pro Post, Bildformat 4:5 bis 1,91:1,
  Google ohne Video und Telefonnummer. Was nicht passt, legt `faellig` nicht an.
- **KI-Kennzeichnung:** Instagram-Bild-Posts tragen das KI-Label (`ki_kennzeichnung`). Showcase-Videos sind echte
  Aufnahmen und tragen es nicht.
- **Freigaben:** Posts mit Faktencheck (⚠️ in `prompts.md`), mit einer offenen Frage in
  [offene-fragen.md](../offene-fragen.md) oder in `zurueckhalten` gehen erst raus, wenn ihre ID in `geprueft.txt` steht.
  Showcase-Posts gehen erst raus, wenn der Kunde zugestimmt hat und ihre ID dort steht.
- **Stories:** bei Coday aus.
- **Gesperrt:** CD-001 bis CD-016 und die Coday-Karussells K1 und K2, deren Cover aus Arena stammt. Arena erlaubt
  Werbung nur mit schriftlicher Zustimmung.
- **Medien:** Buffer lädt Bilder und Videos über öffentliche Links. Bilder kommen direkt aus diesem Repo, Branch `main`
  (`bild_url`); neue Bilder müssen deshalb auf `main`. Showcase-Videos liegen zurzeit im Arbeitsbranch unter
  `Coday/showcase/medien/` (`showcase_medien_url`; Buffer nimmt den GitHub-Link an, getestet am 30.11.). Gibt es später
  das öffentliche Repo Marketing-Bilder, dort ablegen und `showcase_medien_url` umstellen. `posting.py bilder` prüft
  vor dem Anlegen jeden Link.

## Website-Showcase

- **Quellen:** Alle Referenzen auf codayweb.de/de/work mit Fakten aus der Case Study, Live-URL, Unterseiten und
  Markenfarbe in [../Coday/showcase/quellen.json](../Coday/showcase/quellen.json).
- **Videos:** [../tools/showcase.py](../tools/showcase.py) nimmt jede Seite im Browserfenster auf: Kundenname,
  „Neue Website · domain.de“, die ganze Seite scrollt ruhig bis zum Footer, unten das Coday-Logo. Je Seite 9:16 (Reels),
  4:5 (Facebook, LinkedIn) und ein Standbild 4:5 (Google).
- **Posts:** [../Coday/showcase/posts.json](../Coday/showcase/posts.json), IDs CD-W001, CD-W002 …, je zwei
  Textvarianten.
- **Regeln:** dieselbe Website nie zweimal in 7 Tagen; derselbe Post frühestens nach 6 Wochen mit der anderen
  Textvariante; vor einer Wiederholung neu aufnehmen, wenn die Aufnahme älter als 60 Tage ist. Verschwindet eine
  Referenz von /de/work oder ist die Website nicht erreichbar, werden ihre Posts gesperrt.
- **Neue Referenzen:** Die Aufgabe „Social Media: Content aus Referenzen“ gleicht /de/work jeden Morgen ab, nimmt neue
  Referenzen auf, schreibt die Texte und legt neue IDs an ([Coday/showcase/ANLEITUNG.md](../Coday/showcase/ANLEITUNG.md)).
  Freigeben musst du sie selbst in `geprueft.txt`.

## Einstellungen

- `weg`: `buffer` (Coday) oder leer für Metricool.
- `buffer_organisation`, `buffer_kanaele`: Organisation und Kanal-IDs aus `get_account` und `list_channels`, nie raten.
  `buffer_ausgeschlossen`: Kanäle, die nicht übernommen werden, mit Grund.
- `feed_pro_tag`, `feed_zeiten`, `showcase_slot` (0 = erster Slot, 1 = Mittags-Slot): Slots pro Tag.
- `vorlauf_tage` pro Firma: Tage im Voraus (Coday 2), sonst gilt der globale Wert (7).
- `wiederholung_tage`, `nicht_wiederholen`: Wiederholung zeitloser Bild-Posts.
- `netzwerke`: wohin gepostet wird, sofern ein Buffer-Kanal eingetragen ist.
- `zurueckhalten`: weitere Posts, die erst nach einer Freigabe rausgehen, mit Grund.
- `caption_ersatz`: ersetzt die Caption einzelner Posts (nur mit Umuts OK), zum Beispiel wenn sie auf einen ersten
  Kommentar verweist, den Buffer gratis nicht plant.
- `frist` pro Firma (Buffer-Weg): bis dahin soll alles Freigegebene draußen sein; `vorrat` meldet, was erst danach käme.
- `modus`: über Buffer nur `direkt`.
- `showcase_medien_url`, `showcase_medien_ordner`: wo die Showcase-Medien liegen (Link und lokaler Ordner).
- Für den Metricool-Weg (Bad & Energie, Tezgel) gelten weiter `blogId`, `metricool_marke`, `max_pro_monat`, `bis`,
  `stories`, `feed_zeit_extra` wie bisher.
- Neue Posts im Repo nimmt die Aufgabe beim nächsten Lauf von selbst in den Plan auf.

## Einrichtung

Beide Aufgaben laufen als geplante Aufgaben in der Claude-Code-Sitzung, in der sie angelegt wurden (Cloud, Modus Auto).
Diese Sitzung nie archivieren. Prompts und Zeiten stehen in [UEBERGABE.md](UEBERGABE.md).
