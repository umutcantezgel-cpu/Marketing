# Tageslauf: TikTok einplanen und Kommentare beantworten (Coday)

Die geplante Aufgabe „TikTok und Community: Coday“ arbeitet diese Anleitung zweimal am Tag ab (10:41 und 20:41 Uhr).
Ziel: TikTok hat jeden Tag bis 31.12.2026 ein Karussell eingeplant (3 Tage Vorlauf), und jeder echte Kommentar auf
TikTok und Instagram bekommt spätestens im nächsten Lauf eine Antwort.

Getrennt von der Buffer-Aufgabe: Feed-Posts auf Instagram, Facebook und LinkedIn plant weiter die Aufgabe im
Branch `claude/social-media-posting-setup-b4ochg` über Buffer. Hier nie Buffer aufrufen, nie `posting/` anfassen.

## Regeln

- Ohne Rückfrage erlaubt:
  - `python3 /home/user/Marketing/tools/tiktok.py …`, `git pull`, `commit` und `push` in `/home/user/Marketing` auf dem
    Branch `claude/amazing-goldberg-pf9v11`
  - Metricool: `getBrandSettings`, `getScheduledPosts`, `createScheduledPost` (nur mit `blogId`, `date` und `info` aus
    `tiktok.py faellig`, unverändert)
  - Windsor: `get_connectors`, `get_fields`, `get_data` (instagram, tiktok_organic), `instagram_reply_to_comment`,
    `instagram_hide_comment`, `tiktok_organic_reply_to_comment`, `tiktok_organic_hide_comment`
- Verboten:
  - Likes, Folgen, Kommentare unter fremden Posts, Kommentare unter eigenen Posts ohne Anlass, mehrere Konten,
    gekaufte oder getauschte Interaktion. Das wertet TikTok und Instagram als unechte Interaktion.
  - Musik in Videos einbauen, die nicht lizenziert ist
  - Metricool-Posts ändern oder löschen, Buffer, Windsor-Posts (`tiktok_organic_create_video_post` und andere
    create-Aktionen), `delete_comment`
  - Texte oder Slides ändern, `git reset`, `git checkout`, Force-Push
- Nie nachfragen. Fehlt etwas oder schlägt etwas fehl: den Teil auslassen und im Bericht melden.
- Ab 01.01.2027: nichts mehr einplanen, Kommentare noch beantworten, dann die Aufgabe mit `update_trigger`
  (`enabled: false`) anhalten und Umut melden, dass sie bis zur Verlängerung ruht.

## Ablauf

1. **Aktualisieren:** `GIT_TERMINAL_PROMPT=0 git -C /home/user/Marketing pull --rebase --autostash origin
   claude/amazing-goldberg-pf9v11`.
2. **TikTok in Metricool?** `getBrandSettings`. Hat die Marke `codayweb` (blogId 7535708) unter `networksData` keinen
   TikTok-Eintrag (`tiktokData` o. ä.): Schritt 3 auslassen, im Bericht eine Zeile „TikTok in Metricool noch nicht
   verbunden“.
3. **Einplanen** (nur im Lauf um 10:41, und nur bis einschließlich 31.12.2026):
   1. `python3 /home/user/Marketing/tools/tiktok.py faellig --tage 3`
   2. `getScheduledPosts` für blogId 7535708, von heute bis heute + 4 Tage, timezone Europe/Berlin. Liegt dort schon ein
      TikTok-Post mit derselben Uhrzeit wie ein Auftrag: nicht neu anlegen, sondern `ID;geplant;METRICOOL_ID;` eintragen.
   3. Für jeden übrigen Auftrag `createScheduledPost` mit `blogId`, `date`, `info` genau aus dem Auftrag.
   4. Sofort eintragen: `python3 /home/user/Marketing/tools/tiktok.py eintragen 'ID;geplant;METRICOOL_ID;'`.
   5. Fehler: erst mit `getScheduledPosts` prüfen, ob der Post doch angelegt ist; sonst einmal wiederholen. Scheitert er
      wieder: `ID;fehler;;kurze Meldung` eintragen. Meldet Metricool ein Monatslimit oder ein Problem mit
      `autoAddMusic`: aufhören, Meldung wörtlich in den Bericht. Bei `autoAddMusic` einmal ohne dieses Feld
      wiederholen ist nicht erlaubt, das entscheidet Umut.
   6. Kontrolle veröffentlichter Posts: Ein Post aus `log.csv` mit Status `geplant`, dessen Termin vorbei ist und den
      `getScheduledPosts` als `PUBLISHED` zeigt: `ID;veroeffentlicht;METRICOOL_ID;`. Bei `ERROR`:
      `ID;fehler;METRICOOL_ID;Meldung`; das Karussell rückt dann neu ein.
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
   - Verbindungen: TikTok in Metricool und in Windsor ja oder nein
   - `python3 /home/user/Marketing/tools/tiktok.py status`, erste Zeile
