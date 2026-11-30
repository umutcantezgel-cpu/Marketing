# Tägliche Aufgabe: Posts über Buffer einplanen

Die geplante Aufgabe „Social Media: Posts einplanen“ arbeitet diese Anleitung jeden Morgen in Claude Code ab.

Ziel: Buffer hat für Coday heute und die nächsten 2 Tage (`vorlauf_tage`) jeden Slot belegt, auf allen verbundenen
Kanälen: 3 Feed-Posts pro Tag, mittags ein Website-Showcase, solange freigegebene Showcase-Posts passen. Was laut Log
draußen sein müsste, ist wirklich veröffentlicht. Das Skript liefert jeden Auftrag fertig; du rufst Buffer auf und trägst
sofort ins Log ein. Bad & Energie und Tezgel haben noch keinen Kanal, für sie wird nichts angelegt.

## Nur für die Buffer-Aufgabe

Diese Anleitung gilt nur für einen Lauf, dessen Auftrag (Prompt) das Wort **Buffer-Lauf** enthält. Fehlt es (zum Beispiel
die alte Metricool-Aufgabe aus dem früheren Konto): nichts in Buffer oder Metricool anlegen, nichts eintragen, nichts
committen, nur melden: „Die alte Metricool-Aufgabe läuft noch. Bitte im alten Claude-Konto löschen.“

## Regeln

- Ohne Rückfrage erlaubt: die Befehle dieser Anleitung, `git pull`, `commit` und `push` in `~/Marketing`.
  - Buffer: `get_account`, `list_channels`, `get_channel`, `list_posts`, `get_post` und `create_post`.
  - `create_post` nur mit den `argumente` eines Auftrags aus `faellig --datum`, unverändert. Bilder und Videos stecken
    darin schon als `assets`.
  - Metricool, nur für Posts, die dort noch liegen: `getBrandSettings`, `getScheduledPosts`.
- Verboten:
  - `edit_post` und `delete_post`
  - `create_post` mit `shareNow`, `shareNext`, `addToQueue`, `saveToDraft`, `draftId` oder `ideaId`
  - Ideen, Tags und Vorlagen in Buffer
  - Metricool-Posts anlegen, ändern oder löschen
  - Texte, Bilder oder Videos ändern
  - `git reset`, `git checkout` oder `git restore` auf `posting/`, `git stash drop`, Force-Push
- Nie nachfragen. Fehlt etwas oder schlägt etwas fehl: den betroffenen Teil auslassen und im Bericht melden.
- Pfade immer absolut (`git -C ~/Marketing …`, `python3 ~/Marketing/tools/posting.py …`), vor git-Befehlen
  `GIT_TERMINAL_PROMPT=0`.
- **Kontingent:** Jede Buffer-Antwort endet mit `rateLimit` (drei Fenster: 15 Minuten, Tag, 30 Tage). Hat ein Fenster
  weniger als 10 Anfragen übrig (`remaining`), heute keine Buffer-Aufrufe mehr: speichern (Schritt 8) und melden.
- **Sparsam:** `get_account` und `list_channels` je einmal, je Abfrage aus `kontrolle` ein `list_posts`, je Datum ein
  `list_posts`, je Auftrag ein `create_post`. `get_post` nur in Schritt 7.4 und bei Fehlern.
- **Eintragen** immer über stdin, eine Zeile pro Post (Meldungen enthalten oft Apostrophe):

  ```bash
  python3 ~/Marketing/tools/posting.py eintragen - <<'EOF'
  SCHLUESSEL;STATUS;POST-ID;MELDUNG
  EOF
  ```

- **Antworten von `list_posts` auswerten:** pro Post eine Zeile `ID;KANAL;DUEAT;STATUS;FEHLER;TEXTANFANG` an
  `posting.py auswerten` geben. Dabei ist `KANAL` das Feld `channelId`, `DUEAT` das Feld `dueAt` wie geliefert und
  `FEHLER` die Fehlermeldung oder leer. `TEXTANFANG` sind die ersten 40 Zeichen von `text`, ohne Zeilenumbrüche.
  Alternativ die Antwort wörtlich als JSON. Meldet `pageInfo.hasNextPage` true, erst die nächste Seite laden
  (`after` = `pageInfo.endCursor`, sonst dieselben Argumente) und alle Seiten zusammen auswerten.

  ```bash
  python3 ~/Marketing/tools/posting.py auswerten - <<'EOF'
  6b0d…;6b0d…;2026-12-01T06:30:00.000Z;sent;;Die PHP-Version zählt mehr als das Them
  EOF
  ```

## Ablauf

1. **Aktualisieren:** `GIT_TERMINAL_PROMPT=0 git -C ~/Marketing pull --rebase --autostash`. Schlägt das fehl:
   aufhören, Bericht.
2. **Kanäle:** Buffer `get_account` (Organisation: `buffer_organisation` in `~/Marketing/posting/einstellungen.json`),
   dann `list_channels` mit dieser `organizationId`.
   - Die Antwort von `list_channels` wörtlich an `python3 ~/Marketing/tools/posting.py kanaele -` geben.
   - Das Skript übernimmt neue Coday-Kanäle selbst in `buffer_kanaele`, außer denen unter `buffer_ausgeschlossen`.
   - Getrennte oder gesperrte Kanäle stehen unter `heute_auslassen`: Aufträge für sie heute nicht anlegen.
   - Alles unter `melden` kommt in den Bericht.
   - Schlägt `get_account` oder `list_channels` fehl: keine Buffer-Aufrufe mehr, weiter mit Schritt 8, Bericht.
3. **Kontrolle:** `python3 ~/Marketing/tools/posting.py kontrolle`.
   1. Buffer: Für jeden Eintrag unter `buffer_list_posts` einmal `list_posts` mit dessen `argumente` aufrufen. Alle
      Antworten zusammen an `posting.py auswerten -` geben (ohne `--datum`). Die Zeilen unter `eintragen` in einem
      Aufruf eintragen, `melden` in den Bericht. Schlägt eine Abfrage fehl: `auswerten` auslassen und melden.
   2. Metricool, solange unter `marken_fuer_getScheduledPosts` etwas steht: je Eintrag einmal `getScheduledPosts` mit
      brandId (= blogId), fromDate, toDate und timezone von dort. Jeden Post aus `posts` mit `weg` metricool über
      seine `metricool_id` suchen (bei Metricool `id`). Je nach `providers[].status`:
      - `PUBLISHED`: `SCHLUESSEL;veroeffentlicht;POST-ID;`
      - `ERROR`: `SCHLUESSEL;gescheitert;POST-ID;MELDUNG`, die MELDUNG wörtlich aus `detailedStatus`
      - ein anderer Status: nichts eintragen, melden
      - Ein Fehler von Metricool (zum Beispiel „Access denied“) stoppt nichts: diesen Teil auslassen und melden,
        welche Posts noch zu prüfen sind (Datum, Post-ID). Der Buffer-Weg läuft weiter.
   3. Gescheiterte oder fehlende Feed-Posts plant Schritt 4 neu ein.
4. **Plan auffrischen:** `python3 ~/Marketing/tools/posting.py plan`. Was im Log steht, behält Tag und Slot.
5. **Überblick:** `python3 ~/Marketing/tools/posting.py vorrat` (für den Bericht) und
   `python3 ~/Marketing/tools/posting.py faellig --kurz`. Sind keine Coday-Aufträge offen: weiter mit Schritt 8.
6. **Medien:** `python3 ~/Marketing/tools/posting.py bilder` prüft jeden Bild- und Video-Link (erreichbar, Typ, Größe).
   Aufträge mit Medien unter „Nicht brauchbar“ heute auslassen.
7. **Einplanen**, ein Datum nach dem anderen, höchstens die ersten drei Daten aus `faellig --kurz`:
   1. `python3 ~/Marketing/tools/posting.py faellig --datum JJJJ-MM-TT` liefert `buffer_list_posts` und `auftraege`.
      Aufträge unter `nicht_anlegbar` (zum Beispiel Text zu lang) und `liegt_in_metricool` nie anlegen, nur melden.
   2. **Duplikat-Prüfung:** `list_posts` mit den `argumente` aus `buffer_list_posts`, die Antwort an
      `posting.py auswerten --datum JJJJ-MM-TT -` geben. Die Zeilen unter `eintragen` sofort eintragen, `melden` in den
      Bericht. Angelegt werden nur die Schlüssel unter `anlegen`.
   3. Für jeden Schlüssel unter `anlegen` (Kanäle aus `heute_auslassen` überspringen) den Auftrag mit diesem
      `schluessel` nehmen und `create_post` mit genau dessen `argumente` aufrufen.
   4. Gleich danach eintragen, einzeln: `SCHLUESSEL;geplant;ID;` mit der `id` aus der Antwort.
      - Nur eintragen, wenn die Antwort den Status `scheduled` (oder `sending`, `sent`) zeigt.
      - Ein Entwurf (`draft`) ginge nie raus: nicht eintragen, melden.
      - Beim ersten Post eines Laufs zusätzlich `get_post` mit dieser ID und prüfen, ob `dueAt` (UTC) gleich `zeit_utc`
        im Auftrag ist; sonst aufhören und melden.
   5. Bei einem Fehler von `create_post`:
      - Erst `list_posts` für dieses Datum wie in 7.2 und auswerten: Liegt der Post doch in Buffer, die Zeile unter
        `eintragen` eintragen.
      - Sonst einmal wiederholen.
      - Scheitert der Post selbst (zum Beispiel Text zu lang, Medium abgelehnt): `SCHLUESSEL;fehler;;kurze Meldung`
        über stdin eintragen.
      - Systematischer Fehler (derselbe Fehler mehrmals, Kanal getrennt, Anmeldung abgelaufen, Störung): für diesen
        Kanal heute aufhören, nichts als `fehler` eintragen, einmal melden.
      - Meldet Buffer ein Limit für geplante Posts: für diesen Kanal heute aufhören, nichts als `fehler` eintragen,
        `python3 ~/Marketing/tools/posting.py vorlauf coday N` mit N = aktueller `vorlauf_tage` minus 1 (mindestens 1)
        ausführen und melden.
   6. Nach jedem Datum speichern (Schritt 8).
8. **Speichern:** `git -C ~/Marketing add posting Coday/tagesplan.md Bad-und-Energie/tagesplan.md Tezgel/tagesplan.md`,
   committen mit „Posting: Stand JJJJ-MM-TT“, falls sich etwas geändert hat, und pushen. Wird der Push abgelehnt:
   `pull --rebase --autostash`, dann erneut pushen.
9. **Bericht** auf Deutsch, kurz:
   - veröffentlicht laut Kontrolle: Datum, Post-ID, Kanäle
   - nicht veröffentlicht: die Zeilen „gescheitert“ und „fehlt“ aus `vorrat` (mit neuem Termin oder Grund), dazu die
     Meldung von Buffer und Posts mit anderem Status
   - neu eingeplant: Datum, Uhrzeit, Post-ID, Kanäle; Showcase-Posts mit 🎬
   - Metricool: was dort noch liegt und ob es veröffentlicht ist; war Metricool nicht erreichbar, die Bitte an Umut,
     selbst nachzusehen (Datum, Post-ID)
   - Kanäle: neu übernommen, getrennt, ausgeschlossen
   - wartet auf Freigabe: die Zeilen „wartet“ aus `vorrat` und die Showcase-Posts, die auf Kundenzustimmung warten
     (ID gehört zum Freigeben in `posting/geprueft.txt`)
   - Vorrat: die Zeile mit den leeren Slots; steht dort „Achtung“, deutlich melden, wie viele Posts fehlen
   - Frist: die Zeile „Frist“ aus `vorrat` (bis 31.12. soll alles Freigegebene draußen sein); steht dort „Achtung“,
     deutlich melden
   - Buffer-Kontingent: `remaining` der drei Fenster aus der letzten Antwort
   - übersprungene Kanäle, aufgegebene Aufträge und alle Fehler
