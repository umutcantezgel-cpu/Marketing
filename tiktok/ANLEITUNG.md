# Tageslauf: TikTok einplanen und Kommentare beantworten (Coday)

Die geplante Aufgabe „TikTok und Community: Coday“ arbeitet diese Anleitung zweimal am Tag ab (10:41 und 20:41 Uhr).
Ziel: TikTok hat jeden Tag bis 31.12.2026 ein Karussell eingeplant (`vorlauf_tage` im Voraus), und jeder echte
Kommentar auf TikTok und Instagram bekommt spätestens im nächsten Lauf eine Antwort.

Weg und Planungsart stehen in [einstellungen.json](einstellungen.json): Weg `buffer` oder `metricool`. Seit 15.12.2026
liegt TikTok in einem eigenen Buffer-Konto (Organisation `buffer_organisation` in `einstellungen.json`); dort sind auch
die LinkedIn-Unternehmensseite und X verbunden, die diese Aufgabe nicht anfasst. Die Feed-Posts auf Instagram, Facebook
und dem LinkedIn-Profil plant weiter die Aufgabe im Branch `claude/social-media-posting-setup-b4ochg` im alten
Buffer-Konto; diese Aufgabe legt in Buffer nur TikTok-Posts an.

## Regeln

- Ohne Rückfrage erlaubt:
  - `python3 /home/user/Marketing/tools/tiktok.py …`, `git pull`, `commit` und `push` in `/home/user/Marketing` auf dem
    Branch `claude/amazing-goldberg-pf9v11`
  - Buffer (Weg `buffer` in `tiktok/einstellungen.json`): `list_channels`, `list_posts`, `get_post`, `list_assets`,
    `upload_asset` (nur die Links aus `faellig`) und `create_post` (nur mit `create_post` aus `faellig`, unverändert,
    plus `assets`). Immer die Organisation `buffer_organisation` und nur der TikTok-Kanal `buffer_kanal` aus `einstellungen.json`.
  - Metricool (nur bei Weg `metricool`): `getBrandSettings`, `getScheduledPosts`, `createScheduledPost` (nur mit
    `blogId`, `date` und `info` aus `faellig`, unverändert)
  - Windsor: `get_connectors`, `get_fields`, `get_data` (instagram, tiktok_organic), `instagram_reply_to_comment`,
    `instagram_hide_comment`, `tiktok_organic_reply_to_comment`, `tiktok_organic_hide_comment`
- Verboten:
  - Likes, Folgen, Kommentare unter fremden Posts, Kommentare unter eigenen Posts ohne Anlass, mehrere Konten,
    gekaufte oder getauschte Interaktion. Das wertet TikTok und Instagram als unechte Interaktion.
  - Musik in Videos einbauen, die nicht lizenziert ist
  - Buffer: Posts auf anderen Kanälen als TikTok anlegen, `edit_post`, `delete_post`, `shareNow`, `shareNext`,
    `addToQueue`, Entwürfe, Ideen, Tags, Vorlagen. Die Instagram-, Facebook- und LinkedIn-Posts gehören der
    Buffer-Aufgabe im Posting-Branch; nie `posting/` anfassen.
  - Metricool-Posts ändern oder löschen, Windsor-Posts (`tiktok_organic_create_video_post` und andere
    create-Aktionen), `delete_comment`
  - Texte oder Slides ändern, `git reset`, `git checkout`, Force-Push
  - `planung` in `einstellungen.json` ändern: das entscheidet Umut
- **Buffer-Kontingent:** Das Kontingent teilen sich diese Aufgabe und die Buffer-Aufgabe für Instagram, Facebook und
  LinkedIn. Jede Buffer-Antwort endet mit `rateLimit`. Hat ein Fenster weniger als 40 Anfragen übrig (`remaining`),
  heute keine Buffer-Aufrufe mehr, speichern, melden.
- Nie nachfragen. Fehlt etwas oder schlägt etwas fehl: den Teil auslassen und im Bericht melden.
- Ab 01.01.2027: nichts mehr einplanen, Kommentare noch beantworten, dann die Aufgabe mit `update_trigger`
  (`enabled: false`) anhalten und Umut melden, dass sie bis zur Verlängerung ruht.

## Ablauf

1. **Aktualisieren:** `GIT_TERMINAL_PROMPT=0 git -C /home/user/Marketing pull --rebase --autostash origin
   claude/amazing-goldberg-pf9v11`.
2. **TikTok-Kanal** (Weg `buffer`): Buffer `list_channels` mit der Organisation, die Antwort wörtlich an
   `python3 /home/user/Marketing/tools/tiktok.py kanal -`. Meldet es keinen Kanal: Schritt 3 auslassen, im Bericht
   „TikTok in Buffer noch nicht verbunden“. (Weg `metricool`: `getBrandSettings`, TikTok unter `networksData` der
   Marke codayweb.)
3. **Einplanen** (nur im Lauf um 10:41, und nur bis einschließlich 31.12.2026):
   1. `python3 /home/user/Marketing/tools/tiktok.py faellig`. Aufträge mit `fehler` nur melden.
   2. **Buffer**, je Auftrag:
      1. Duplikat-Prüfung: `list_posts` mit `list_posts` aus dem Auftrag. Liegt dort ein Post mit `dueAt` gleich
         `zeit_utc`: nicht neu anlegen, `ID;geplant;BUFFER_ID;` eintragen (Schritt 3.4), weiter.
      2. Jede Slide mit `upload_asset` (Argumente aus `upload_asset`, Reihenfolge einhalten). Status `processing`:
         mit `list_assets` nachsehen, bis alle `ready` sind (höchstens 5 Versuche). `failed`: einmal neu hochladen,
         sonst den Auftrag heute auslassen und melden.
      3. `create_post` mit allen Feldern aus `create_post`, `assets` ersetzt durch die Liste
         `{"image": {"id": ASSET_ID, "metadata": {"altText": alt_texte[i]}}}` in der Reihenfolge der Uploads.
      4. Nur bei Status `scheduled` eintragen (bei `planung` `notification` auch, wenn Buffer die Erinnerung
         anlegt). `draft` ginge nie raus: nicht eintragen, melden. Beim ersten Post des Laufs `get_post` und prüfen,
         ob `dueAt` gleich `zeit_utc` ist; sonst aufhören und melden.
   3. **Metricool** (nur Weg `metricool`): `getScheduledPosts` für blogId 7535708 (heute bis heute + 4 Tage,
      Europe/Berlin); liegt dort schon ein TikTok-Post zur selben Uhrzeit: eintragen statt anlegen. Sonst
      `createScheduledPost` mit `blogId`, `date`, `info` genau aus dem Auftrag.
   4. Sofort eintragen: `python3 /home/user/Marketing/tools/tiktok.py eintragen 'ID;geplant;POST_ID;'`.
   5. Fehler: erst prüfen (Buffer `list_posts`, Metricool `getScheduledPosts`), ob der Post doch angelegt ist; sonst
      einmal wiederholen. Scheitert er wieder: `ID;fehler;;kurze Meldung` eintragen. Meldet Buffer ein Limit für
      geplante Posts, eine getrennte Verbindung oder lehnt TikTok Foto-Karussells ab: aufhören, Meldung wörtlich in
      den Bericht.
   6. Kontrolle: Posts aus `tiktok/log.csv` mit Status `geplant`, deren Termin vorbei ist: Buffer `list_posts` für den
      TikTok-Kanal und diese Tage (bzw. Metricool `getScheduledPosts`). `sent`/`PUBLISHED`:
      `ID;veroeffentlicht;POST_ID;`. `error`/`ERROR`: `ID;fehler;POST_ID;Meldung`; das Karussell rückt dann neu ein.
      Bei `planung` `notification` gilt ein Post als veröffentlicht, sobald Buffer ihn als `sent` führt; steht er
      einen Tag nach dem Termin noch als `scheduled` da, Umut im Bericht daran erinnern.
4. **Kommentare** (jeder Lauf):
   1. Instagram: `get_data` connector `instagram`, Felder `comment_id`, `comment_text`, `comment_timestamp`,
      `comment_username`, `comment_parent_id`, `media_id`, `media_permalink`, `date_preset` `last_7dT`.
   2. TikTok, nur wenn `get_connectors` bei `tiktok_organic` ein Konto zeigt: erst `get_fields` für `tiktok_organic`,
      dann `get_data` mit Kommentar-ID, Video-ID (`comment_video_id`), Text, Zeitpunkt und Sichtbarkeit, letzte 7 Tage.
   3. Auslassen: Kommentare, deren ID schon in `/home/user/Marketing/tiktok/antworten.csv` steht; eigene Kommentare
      (Konto codayweb bzw. das eigene TikTok-Konto); Antworten unter einer eigenen Antwort, wenn dort nichts Neues
      gefragt wird.
   4. Je Kommentar genau eine Antwort, im Ton der Captions:
      - per du, kurz (1 bis 2 Sätze), freundlich, konkret auf den Kommentar bezogen, höchstens ein Emoji
      - Fragen zu Leistungen nur mit dem, was auf codayweb.de steht. Keine Preise, keine Termine, keine Zusagen,
        keine erfundenen Zahlen oder Kunden. Wer mehr will: „Schreib mir gern eine DM“ oder „Der kostenlose
        Website-Check auf codayweb.de ist ein guter Start“.
      - Lob: kurz danken und eine passende Gegenfrage stellen (das hält die Unterhaltung am Laufen).
      - Kritik: sachlich danken, nicht streiten. Beschwerde, Rechtliches, Preisfrage, Angebot, Terminwunsch oder
        Unklares: nicht antworten, im Bericht für Umut mit Link zum Post.
      - Spam, Beleidigung, Fremdwerbung: ausblenden (`hide_comment`), nicht antworten.
   5. Nach jeder Aktion eine Zeile an `tiktok/antworten.csv` anhängen: `ZEIT;netzwerk;kommentar_id;antwort|ausgeblendet|fuer_umut;post_id`.
      Nur IDs, keine Namen und keine Kommentartexte: das Repo ist öffentlich.
5. **Speichern:** `git -C /home/user/Marketing add tiktok`, committen mit „TikTok: Stand JJJJ-MM-TT HH:MM“, falls sich
   etwas geändert hat, und pushen auf `claude/amazing-goldberg-pf9v11`. Abgelehnt: `pull --rebase --autostash`, erneut.
6. **Bericht** auf Deutsch, kurz:
   - neu eingeplant (Datum, Uhrzeit, ID, Thema), veröffentlicht, Fehler
   - Kommentare: beantwortet, ausgeblendet, „für Umut“ mit Link
   - Verbindungen: TikTok in Buffer (bzw. Metricool) und in Windsor ja oder nein
   - Buffer-Kontingent: `remaining` der drei Fenster aus der letzten Antwort
   - `python3 /home/user/Marketing/tools/tiktok.py status`, erste Zeile
