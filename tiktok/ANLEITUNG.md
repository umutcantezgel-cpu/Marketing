# Tageslauf: TikTok, X und LinkedIn-Unternehmensseite (Coday)

Die geplante Aufgabe „TikTok und Community: Coday“ arbeitet diese Anleitung zweimal am Tag ab (10:41 und 20:41 Uhr).
Ziel: Alle freigegebenen Coday-Posts aus dem Repo erscheinen bis Anfang Januar auf den drei Kanälen dieses
Buffer-Kontos, mit hohem Takt und ohne Lücke:

- **TikTok:** jeden Tag ein Foto-Karussell (`tools/tiktok.py`, bis 31.12.) und vier weitere Posts (`tools/kanaele.py`:
  Showcase-Videos, Bild-Posts im 9:16-Format, Story-Bilder)
- **X:** sechs Posts am Tag (`tools/kanaele.py`)
- **LinkedIn-Unternehmensseite Coday:** werktags fünf, am Wochenende und an Feiertagen drei (`tools/kanaele.py`)

Organisation und Kanäle stehen in [einstellungen.json](einstellungen.json) und
[../kanaele/einstellungen.json](../kanaele/einstellungen.json). Instagram, Facebook und das LinkedIn-Profil plant die
Aufgabe im Branch `claude/social-media-posting-setup-b4ochg` im alten Buffer-Konto: nicht anfassen, auch keine
Kommentare dort.

## Regeln

- Ohne Rückfrage erlaubt:
  - `python3 /home/user/Marketing/tools/tiktok.py …` und `python3 /home/user/Marketing/tools/kanaele.py …`,
    `git pull`, `commit` und `push` in `/home/user/Marketing` auf dem Branch `claude/amazing-goldberg-pf9v11`
  - Buffer, nur Organisation `buffer_organisation` aus den Einstellungen: `list_channels`, `list_posts`, `get_post`,
    `list_assets`, `upload_asset` (nur Links aus `faellig`) und `create_post` (nur mit den Argumenten aus `faellig`,
    unverändert; bei `tiktok.py` plus `assets`), nur auf den drei Kanälen aus `kanaele/einstellungen.json`
  - Windsor: `get_connectors`, `get_fields`, `get_data` (tiktok_organic, linkedin_organic),
    `tiktok_organic_reply_to_comment`, `tiktok_organic_hide_comment`
- Verboten:
  - Likes, Folgen, Kommentare unter fremden Posts, Kommentare unter eigenen Posts ohne Anlass, mehrere Konten,
    gekaufte oder getauschte Interaktion. Das werten die Netzwerke als unechte Interaktion.
  - Musik in Videos einbauen, die nicht lizenziert ist
  - Buffer: andere Kanäle, `edit_post`, `delete_post`, `shareNow`, `shareNext`, `addToQueue`, Entwürfe, Ideen, Tags,
    Vorlagen. Nie `posting/` anfassen, nie Instagram oder Facebook.
  - Metricool, Windsor-Posts (create-Aktionen), `delete_comment`
  - Texte, Slides oder `posts.json` ändern, `git reset`, `git checkout`, Force-Push
  - `planung` in `tiktok/einstellungen.json` ändern: das entscheidet Umut
- **Buffer nie parallel:** immer nur einen Buffer-Aufruf zur Zeit, sonst antwortet Buffer mit 502. Bei 502 oder 503:
  kurz anderes erledigen und denselben Aufruf noch zweimal versuchen. Bei `create_post` vorher mit `list_posts`
  prüfen, ob der Post doch angelegt ist (gleicher Kanal, `dueAt` gleich `zeit_utc`).
- **Buffer-Kontingent:** Jede Buffer-Antwort endet mit `rateLimit`. Hat ein Fenster weniger als 40 Anfragen übrig
  (`remaining`), heute keine Buffer-Aufrufe mehr, speichern, melden.
- Nie nachfragen. Fehlt etwas oder schlägt etwas fehl: den Teil auslassen und im Bericht melden.
- **Ende:** Melden `tiktok.py status` und `kanaele.py status` nichts Offenes mehr (spätestens am 16.01.2027):
  Kommentare noch beantworten, dann die Aufgabe mit `update_trigger` (`enabled: false`) anhalten und Umut melden,
  dass alles draußen ist.

## Ablauf

1. **Aktualisieren:** `GIT_TERMINAL_PROMPT=0 git -C /home/user/Marketing pull --rebase --autostash origin
   claude/amazing-goldberg-pf9v11`.
2. **Kanäle:** Buffer `list_channels` mit der Organisation. Fehlt einer der drei Kanäle aus
   `kanaele/einstellungen.json` oder ist er getrennt (`isDisconnected`): diesen Kanal heute auslassen, melden.
3. **Abgleich** (jeder Lauf): `list_posts` mit `channelIds` = die drei Kanäle, `dueAt` von vor 2 Tagen bis in
   2 Tagen, `first` 100. Daraus Zeilen `ID;CHANNEL_ID;DUEAT;STATUS;FEHLER` bilden und übergeben:
   `python3 /home/user/Marketing/tools/kanaele.py abgleich -` (trägt vorhandene, veröffentlichte und gescheiterte
   Posts ein; gescheiterte rücken neu in den Plan). Danach dasselbe für die Karussells: Posts aus `tiktok/log.csv`
   mit Status `geplant`, deren Termin vorbei ist: `sent` → `ID;veroeffentlicht;POST_ID;`, `error` →
   `ID;fehler;POST_ID;Meldung` mit `tools/tiktok.py eintragen`.
   **Buffer-Störung prüfen:** `curl -s https://status.buffer.com/api/v2/summary.json`. Steht unter `incidents` ein
   offener Vorfall zu TikTok-Fotoposts (z. B. „TikTok photo posts failing to publish“, Stand 19.12.2026), in diesem
   Lauf keine TikTok-Karussells (Schritt 4) und keine TikTok-Aufträge ohne Video (Schritt 5) anlegen, nur melden.
   TikTok-Videos, X und LinkedIn laufen normal weiter. Ist der Vorfall erledigt, gilt wieder alles.
4. **Karussells** (jeder Lauf, nur bis einschließlich 31.12.2026):
   1. `python3 /home/user/Marketing/tools/tiktok.py faellig`. Aufträge mit `fehler` nur melden.
   2. Je Auftrag: liegt laut Abgleich schon ein TikTok-Post mit `dueAt` gleich `zeit_utc` vor: nur eintragen. Sonst
      jede Slide mit `upload_asset` (Reihenfolge einhalten, einzeln). Status `processing`: `list_assets`, bis
      `ready` (höchstens 5 Versuche). Dann `create_post` mit allen Feldern aus `create_post`, `assets` ersetzt durch
      `{"image": {"id": ASSET_ID, "metadata": {"altText": alt_texte[i]}}}` in der Reihenfolge der Uploads.
   3. Nur bei Status `scheduled` sofort eintragen: `python3 /home/user/Marketing/tools/tiktok.py eintragen
      'ID;geplant;POST_ID;'`. `draft` ginge nie raus: nicht eintragen, melden.
5. **X, LinkedIn, weitere TikTok-Posts** (jeder Lauf), immer nach Schritt 4:
   1. `python3 /home/user/Marketing/tools/kanaele.py faellig`. Aufträge mit `upload_asset` brauchen erst Medien.
   2. Jeden Eintrag aus allen `upload_asset`-Listen einzeln hochladen (gleiche URL nur einmal). Nach jedem Upload
      mit Status `ready` sofort merken: `python3 /home/user/Marketing/tools/kanaele.py asset 'URL;ID'`. Videos mit
      `processing`: `list_assets`, bis `ready`, dann merken. `failed`: einmal neu, sonst melden.
   3. `kanaele.py faellig` erneut. Jetzt haben die Aufträge `create_post`: einzeln anlegen, Argumente unverändert.
   4. Nur bei Status `scheduled` sofort eintragen:
      `python3 /home/user/Marketing/tools/kanaele.py eintragen 'KANAL;POST;geplant;BUFFER_ID;'`.
      Lehnt Buffer ab: `KANAL;POST;fehler;;kurze Meldung`. Meldet Buffer das Limit für geplante Posts: diesen Kanal
      heute nicht weiter, melden. Getrennte Verbindung oder abgelehnte Medien: Meldung wörtlich in den Bericht.
6. **Kommentare** (jeder Lauf):
   1. TikTok, nur wenn `get_connectors` bei `tiktok_organic` ein Konto zeigt: erst `get_fields` für `tiktok_organic`,
      dann `get_data` mit Kommentar-ID, Video-ID (`comment_video_id`), Text, Zeitpunkt und Sichtbarkeit, letzte 7 Tage.
   2. LinkedIn-Seite (`linkedin_organic`, Konto Coday): nur lesen, falls `get_fields` Kommentarfelder hat. Antworten
      geht dort nicht: neue Kommentare im Bericht für Umut nennen (Link zum Post, ohne Namen).
   3. Auslassen: Kommentare, deren ID schon in `/home/user/Marketing/tiktok/antworten.csv` steht; eigene Kommentare;
      Antworten unter einer eigenen Antwort, wenn dort nichts Neues gefragt wird.
   4. Je TikTok-Kommentar genau eine Antwort, im Ton der Captions:
      - per du, kurz (1 bis 2 Sätze), freundlich, konkret auf den Kommentar bezogen, höchstens ein Emoji
      - Fragen zu Leistungen nur mit dem, was auf codayweb.de steht. Keine Preise, keine Termine, keine Zusagen,
        keine erfundenen Zahlen oder Kunden. Wer mehr will: „Der kostenlose Website-Check auf codayweb.de ist ein
        guter Start“.
      - Lob: kurz danken und eine passende Gegenfrage stellen.
      - Antworten auf eine Frage im Post (Branche, PHP-Version, Mythos): kurz darauf eingehen, einen passenden Tipp
        nennen, der in den Captions oder auf codayweb.de steht.
      - Kritik: sachlich danken, nicht streiten. Beschwerde, Rechtliches, Preisfrage, Angebot, Terminwunsch oder
        Unklares: nicht antworten, im Bericht für Umut mit Link zum Post.
      - Spam, Beleidigung, Fremdwerbung: ausblenden (`hide_comment`), nicht antworten.
   5. Nach jeder Aktion eine Zeile an `tiktok/antworten.csv` anhängen:
      `ZEIT;netzwerk;kommentar_id;antwort|ausgeblendet|fuer_umut;post_id`. Nur IDs, keine Namen und keine
      Kommentartexte: das Repo ist öffentlich.
7. **Speichern:** `git -C /home/user/Marketing add tiktok kanaele`, committen mit „Kanäle: Stand JJJJ-MM-TT HH:MM“,
   falls sich etwas geändert hat, und pushen auf `claude/amazing-goldberg-pf9v11`. Abgelehnt:
   `pull --rebase --autostash`, erneut.
8. **Bericht** auf Deutsch, kurz:
   - neu eingeplant pro Kanal (Anzahl, erster und letzter Termin), veröffentlicht, Fehler
   - Kommentare: beantwortet, ausgeblendet, „für Umut“ mit Link
   - Verbindungen: drei Kanäle in Buffer, TikTok in Windsor ja oder nein
   - Buffer-Kontingent: `remaining` der drei Fenster aus der letzten Antwort
   - `tiktok.py status` (erste Zeile) und `kanaele.py status`
