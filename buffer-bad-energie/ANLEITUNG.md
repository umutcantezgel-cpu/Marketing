# Lauf: Bad-&-Energie-Posts in Buffer einplanen

Ziel: Buffer hat für Instagram `bad_u._energie_gmbh` immer so viele kommende Posts wie möglich eingeplant (gratis
höchstens 10), bis alle freigegebenen Posts bis zur Frist draußen sind. Das Skript liefert jeden Auftrag fertig; du lädst
die Bilder hoch, legst den Post an und trägst ihn sofort ins Log ein.

## Regeln

- Nur dieses Buffer-Konto: Organisation und Kanal aus `buffer-bad-energie/einstellungen.json`. Liefert `get_account`
  eine andere Organisation oder fehlt der Kanal in `list_channels`: nichts anlegen, melden.
- Erlaubt in Buffer: `get_account`, `list_channels`, `list_posts`, `get_post`, `upload_asset`, `list_assets`,
  `create_post`. Nie Posts ändern oder löschen, nie `shareNow`, keine Texte oder Bilder ändern.
- Posts, die auf eine Freigabe warten, legt das Skript nicht an. Freigeben heißt: ID in `posting/geprueft.txt` eintragen.
- Kontingent: Jede Buffer-Antwort endet mit `rateLimit`. Hat ein Fenster weniger als 10 Anfragen übrig: aufhören,
  speichern, melden.

## Ablauf

1. Aktualisieren: `git pull --rebase --autostash` im Repo.
2. Buffer `get_account` und `list_channels` (Organisation aus den Einstellungen). Kanal verbunden und nicht gesperrt?
3. Abgleich: `list_posts` mit `organizationId`, `channelIds` = [Kanal], `status` = ["scheduled", "sending", "sent",
   "error"], `dueAt.start` = heute 00:00. Für jeden Post im Log mit Status `geplant`:
   - in Buffer `sent`: `python3 tools/buffer_be.py eintragen 'POST;veroeffentlicht;BUFFER_ID;'`
   - in Buffer `error`: `eintragen 'POST;fehler;;Meldung von Buffer'` (der nächste Lauf plant ihn neu ein)
   Zähle die Posts mit Status `scheduled`: frei = 10 minus diese Zahl.
4. Aufträge: `python3 tools/buffer_be.py faellig --frei FREI`. Aufträge mit `probleme` auslassen und melden.
5. Für jeden Auftrag, der Reihe nach:
   1. Jedes Bild aus `uploads` mit `upload_asset` (`organizationId`, `url`, `name`) hochladen. Steht der Status auf
      `processing`, mit `list_assets` prüfen, bis er `ready` ist.
   2. `create_post` mit den Argumenten aus `create_post` unverändert, dazu
      `assets` = [{"image": {"id": ASSET_ID, "metadata": {"altText": ALT}}}, …] in der Reihenfolge von `uploads`.
   3. Sofort eintragen: `python3 tools/buffer_be.py eintragen 'POST;geplant;BUFFER_POST_ID;'`.
   4. Bei einem Fehler: erst mit `list_posts` prüfen, ob der Post doch angelegt wurde (dann wie 3.), sonst einmal
      wiederholen. Scheitert er wieder: `eintragen 'POST;fehler;;kurze Meldung'`. Meldet Buffer das Limit für
      geplante Posts: aufhören, nichts als Fehler eintragen.
6. Speichern: `python3 tools/buffer_be.py status`, dann `buffer-bad-energie/` committen („Buffer Bad & Energie: Stand
   JJJJ-MM-TT“) und pushen.
7. Bericht, kurz: neu eingeplant (Termin, Post), veröffentlicht seit dem letzten Lauf, Fehler, wie viele noch offen sind,
   welche Posts auf Freigabe warten.

Ein Lauf pro Tag reicht bei bis zu 5 Posts pro Tag: Morgens liegen noch die Posts des Tages in Buffer, der Lauf füllt den
nächsten Tag auf. Fällt ein Lauf aus, verteilt das Skript die übrigen Posts beim nächsten Lauf neu bis zur Frist.
