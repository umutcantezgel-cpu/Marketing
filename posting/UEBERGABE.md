# Übergabe: Social-Media-Automation (Stand 30.11.2026, abends)

Für den nächsten Chat: Hier steht alles, was zum Weitermachen nötig ist. Ablauf und Regeln der täglichen Aufgabe
stehen in [ANLEITUNG.md](ANLEITUNG.md), Hintergrund und Einstellungen in [README.md](README.md). Das Repo ist
öffentlich, deshalb stehen hier keine E-Mail-Adressen oder Schlüssel.

## Kurzfassung

- **Läuft:** Jeden Morgen um 6:30 plant eine geplante Aufgabe die Coday-Posts über **Metricool** ein (kostenloser
  Plan). Der erlaubt 20 Veröffentlichungen pro Monat, und jedes Netzwerk zählt einzeln. Deshalb gehen 6 Posts im Monat
  auf Instagram, Facebook und Google raus, ohne Stories. Jeden Morgen prüft die Aufgabe außerdem, ob die Posts der
  Vortage wirklich veröffentlicht wurden.
- **Nächster Schritt:** Umstellung auf **Buffer**. Der Inhaber will kein Metricool-Abo bezahlen; Buffer ist gratis und
  hat kein Monatslimit, damit wäre wieder 1 Post pro Tag möglich.
  - Der Buffer-Konnektor ist in claude.ai verbunden.
  - Im Buffer-Konto sind aber **noch keine Kanäle verbunden** (Stand 30.11., 19:34). Das muss der Inhaber zuerst
    erledigen.

## Wo was liegt

- Repo `umutcantezgel-cpu/Marketing`, Arbeitsbranch **`claude/social-media-posting-setup-b4ochg`**.
  - Er ist nicht in `main` gemergt.
  - Die tägliche Aufgabe committet und pusht auf diesen Branch, also auch dort weiterarbeiten.
  - Im Cloud-Container liegt das Repo unter `/home/user/Marketing`. `~/Marketing` ist ein Symlink darauf; den legt der
    Prompt der Aufgabe bei Bedarf an.
- `posting/`:
  - `einstellungen.json`
  - `log.csv`: was in Metricool liegt bzw. veröffentlicht ist
  - `plan.json`
  - `geprueft.txt`: Freigaben
  - `ANLEITUNG.md`, `README.md` und diese Übergabe
- `tools/posting.py`: Plan, Aufträge, Kontrolle, Log.
- `tools/tests/`: Simulator und Vergleichstests, siehe [tools/tests/README.md](../tools/tests/README.md).
- Tagespläne: `Coday/tagesplan.md`, `Bad-und-Energie/tagesplan.md`, `Tezgel/tagesplan.md`.
- Bilder: Metricool lädt sie per Link direkt aus dem öffentlichen Repo, Branch `main` (`bild_url`). Neue Bilder müssen
  deshalb auf `main` liegen, per PR. Alternativ `bild_url` auf den Arbeitsbranch umstellen.

## Geplante Aufgabe

- Name „Social Media: Posts einplanen“, ID `trig_01NMQHfJkUHcaP2PSZrvo7bf`, Cron `CRON_TZ=Europe/Berlin 30 6 * * *`
  (ohne `CRON_TZ` gilt UTC).
- Sie feuert in die **alte Sitzung** (den bisherigen Chat) und läuft dort weiter, solange dieser Chat nicht archiviert
  wird.
- Die Aufgabe speichert **keine eigenen Konnektoren**. Sie läuft mit den Konnektoren und dem Berechtigungsmodus der
  Sitzung; die alte Sitzung läuft im Modus Auto.
- **Andere Aufgaben im Konto nicht anfassen:** Outreach Vormittag/Nachmittag, Postfach stündlich,
  Supabase-Wochenaufsicht.

### Vor dem Umzug (Inhaber)

- Neue Sitzung in Claude Code im Web mit dem Repo `umutcantezgel-cpu/Marketing` starten.
- Berechtigungsmodus **Auto**, sonst bleibt der 6:30-Lauf an Rückfragen hängen.
- Die Konnektoren **Metricool** und **Buffer** eingeschaltet lassen.
- Die neue Sitzung danach nie archivieren, denn die Aufgabe läuft in ihr.

### Umzug in die neue Sitzung, in dieser Reihenfolge

Nicht zwischen 6:30 und dem Commit „Posting: Stand <heute>“ umziehen. Läufe kommen teils Stunden zu spät an: Der Lauf
vom 27.11. landete erst am 28.11. um 15:02 UTC.

Werkzeuge: `mcp__claude-code-remote__get_trigger`, `…list_triggers`, `…create_trigger`, `…update_trigger`,
`…fire_trigger`, `…delete_trigger`.

1. **Neue Aufgabe anlegen** mit `create_trigger`:
   - `name`: „Social Media: Posts einplanen“
   - `cron_expression`: `CRON_TZ=Europe/Berlin 30 6 * * *`
   - `prompt`: wörtlich wie unten
   - `initiation`: `human_request`
   - ohne `persistent_session_id`, `create_new_session_on_fire` und `connectors`

   Damit ist sie an die neue Sitzung gebunden. Eine Warnung „keine Konnektoren gespeichert“ ist unkritisch, die alte
   Aufgabe läuft genauso.
2. **Alte Aufgabe pausieren:** `update_trigger` mit `enabled: false`. Nicht gleich löschen, das lässt sich nicht
   rückgängig machen.
3. **Prüfen:** `list_triggers` zeigt genau eine aktive „Social Media: Posts einplanen“, deren `persistent_session_id`
   die neue Sitzung ist.
4. **Testlauf:** `fire_trigger` auf die neue Aufgabe. Er muss durchlaufen und ohne Rückfrage einen Bericht schreiben.
5. **Aufräumen:** Erst danach die alte Aufgabe mit `delete_trigger` löschen und den alten Chat archivieren.

### Prompt der Aufgabe, wörtlich (Stand 30.11.)

Die Fassung in README › Einrichtung ist veraltet.

```text
Vorbereitung im Cloud-Container, nur falls nötig: Fehlt ~/Marketing, verlinken mit ln -s /home/user/Marketing ~/Marketing. Hat der Branch in ~/Marketing kein Upstream, setzen mit GIT_TERMINAL_PROMPT=0 git -C ~/Marketing fetch origin claude/social-media-posting-setup-b4ochg und git -C ~/Marketing branch --set-upstream-to=origin/claude/social-media-posting-setup-b4ochg. ~/Marketing-Bilder wird nur gebraucht, wenn in ~/Marketing/posting/einstellungen.json kein bild_url steht; fehlt es dann, klonen mit GIT_TERMINAL_PROMPT=0 git clone https://github.com/umutcantezgel-cpu/Marketing-Bilder ~/Marketing-Bilder (ohne Zugriff vorher add_repo für umutcantezgel-cpu/Marketing-Bilder mit push-Zugriff).

Tägliche Aufgabe für Coday, Bad & Energie und Tezgel: die Posts der nächsten 7 Tage in Metricool einplanen. Du darfst ohne Rückfrage die Befehle aus ~/Marketing/posting/ANLEITUNG.md ausführen, in ~/Marketing und ~/Marketing-Bilder committen und pushen und im Metricool-Connector getBrandSettings, getScheduledPosts, createScheduledPost und createScheduledPostForReview aufrufen. Verboten: Metricool-Posts ändern, löschen, zur Freigabe schicken oder bewerben; Texte oder Bilder ändern; git reset, checkout oder Force-Push. Frag nie nach: Fehlt etwas, lass den Teil aus und melde ihn. Führe GIT_TERMINAL_PROMPT=0 git -C ~/Marketing pull --rebase --autostash aus, arbeite dann ~/Marketing/posting/ANLEITUNG.md Schritt für Schritt ab und schreib am Ende den Bericht aus der Anleitung.
```

## Metricool (aktueller Weg)

- Marke `codayweb`, blogId `7535708`, Zeitzone Europe/Berlin. Verbunden sind Instagram, Facebook und das
  Google-Unternehmensprofil (`gmb`).
- Gratis-Plan:
  - höchstens 20 Veröffentlichungen pro Kalendermonat, jedes Netzwerk zählt einzeln
  - darüber hinaus scheitert jeder Post mit „You have reached your Metricool account limit.“
  - nur 1 Marke, kein LinkedIn, kein X
- `einstellungen.json`, Eintrag `coday`: `max_pro_monat` 20, `stories` aus, `netzwerke` [instagram, facebook, gmb].
- Liegt in Metricool:

  | Datum | Post | Metricool-IDs |
  | --- | --- | --- |
  | 3.12., 7:30 | CD-100 | Instagram 442676621, Facebook 442676694, Google 442676759 |

  CD-K4 für den 8.12. legt der Lauf am 1.12. an, nur für Instagram und Facebook. Google lässt das Skript aus, weil
  „DM“ im Text steht.
- Dezember-Plan: 3.12. CD-100, 8.12. CD-K4, 13.12. CD-105, 19.12. CD-076, 24.12. CD-113, 29.12. CD-106.
- November:
  - 20 Veröffentlichungen gingen vom 2. bis 7.11. raus.
  - Ab dem 8.11. scheiterte alles am Limit. Die gescheiterten Feed-Posts sind neu eingeplant (2027).
  - Gescheiterte Stories werden nicht nachgeholt, weil Stories aus sind.
- `getScheduledPosts` liefert trotz seiner Beschreibung auch veröffentlichte Posts (`providers[].status` PUBLISHED,
  geprüft am 30.11.).
- Die automatische Kontrolle hat bisher nur `gescheitert` eingetragen. Die 20 `veroeffentlicht`-Einträge vom 9.11.
  kamen per Hand. Erster echter Fall ist CD-100: Im Bericht vom 4.12. muss `veroeffentlicht` stehen, nicht `fehlt`.

## Buffer (geplanter Weg)

- Organisation „My organization“, ID `6b0dc0348f42c4e1f7a7164d`, Zeitzone Europe/Berlin. Konto und Kanäle liefern
  `get_account` und `list_channels`.
- Gratis-Plan:
  - 3 Kanäle
  - `get_account` meldet `limits.scheduledPosts: 10`, auf Ebene der Organisation (siehe Test unten)
  - unbegrenzt viele Entwürfe
  - kein geplanter erster Kommentar
- API-Kontingent: etwa 150 Anfragen pro 15 Minuten, 600 pro Tag und 1000 pro 30 Tage. Die Kontrolle deshalb gebündelt
  mit `list_posts` machen.
- Konnektor „Buffer“, Werkzeuge `mcp__Buffer__*`: `get_account`, `list_channels`, `get_channel`, `create_post`,
  `list_posts`, `get_post`, `edit_post`, `delete_post` und weitere.
- **Offen beim Inhaber:** In Buffer Instagram (codayweb), die Coday-Facebook-Seite und das Google-Unternehmensprofil
  verbinden. Prüfen mit `list_channels`:
  - Instagram muss vom Typ business sein und Facebook eine Seite, sonst verschickt Buffer nur Erinnerungen.
  - Stand 30.11. war die Liste leer.

### Umbauplan

1. **Umstellung in einem Zug.** Code, `einstellungen.json`, ANLEITUNG und README auf einem eigenen Branch oder
   Worktree vorbereiten. Dann alles zusammen mit `update_trigger` (neuer Prompt) auf den Arbeitsbranch bringen.
   - Nie `max_pro_monat` entfernen, solange die Aufgabe über Metricool plant. Ohne den Wert plant `due()` täglich, und
     das Dezember-Limit wäre Mitte Dezember weg.
   - Der 6:30-Lauf macht `git add posting` und würde halbfertige Änderungen in `posting/` mitcommitten.
2. **Einstellungen:**
   - global `"buffer_organisation": "6b0dc0348f42c4e1f7a7164d"`
   - bei `coday` `"buffer_kanaele": {"instagram": "…", "facebook": "…", "gmb": "…"}`, die IDs aus `list_channels`;
     der Buffer-Dienst `googlebusiness` entspricht `gmb`
   - Nur `max_pro_monat` löschen. `netzwerke` [instagram, facebook, gmb] und `stories: aus` bleiben. Der Hinweis in
     README › Monatslimit („netzwerke löschen, Stories an“) gilt für Buffer nicht, sonst entstünden Aufträge für 7
     Netzwerke und die Warteschlange liefe über.
3. **Auftrag für `create_post`.** Vorher das Schema per ToolSearch laden und lesen, Kanal-IDs nie raten.
   - `channelId`
   - `schedulingType: "automatic"` (Pflicht)
   - `mode: "customScheduled"` ausdrücklich, sonst nimmt der Server `addToQueue`
   - `dueAt` = Feld `date` des Auftrags, es hat schon den Offset
   - `text`: dieselben Texte pro Netzwerk wie bisher
   - `assets: [{image: {url, metadata: {altText}}}]`; Google nimmt nur 1 Bild
   - `metadata`:
     - Instagram `{type: "post", isAiGenerated: true, shouldShareToFeed: …}`; `shouldShareToFeed` ist Pflicht,
       aber nur für Reels gedacht, im Entwurfstest klären
     - Facebook `{type: "post"}`
     - Google `{type: "whats_new"}`
4. **Log:** Die `id` aus der Antwort von `create_post` kommt in die Spalte `metricool_id`, Status `geplant`.
   - Buffer-IDs haben 24 Hex-Zeichen, Metricool-IDs sind rein numerisch.
5. **Kontrolle, Duplikat-Prüfung (ANLEITUNG 7.2) und `verwaist` für Buffer** mit `list_posts`:
   - Parameter: `organizationId`, `channelIds`, `dueAt` {start, end} des Tages, `status` [scheduled, sending, sent,
     error]. Entwürfe ignorieren.
   - `sent` → `veroeffentlicht`
   - `error` → `gescheitert`, MELDUNG aus `error`
   - `scheduled` oder `sending` → nichts eintragen, melden
   - nicht mehr vorhanden → `fehlt`
   - Ohne ID-Treffer nach Kanal, Datum und Uhrzeit suchen; Buffer-Zeiten vorher nach Europe/Berlin umrechnen, sie
     können UTC sein.
   - `kontrolle` und `faellig --datum` geben dafür Buffer-Abfragen statt `marken_fuer_getScheduledPosts` aus.
6. **Übergangszeit:** Posts mit Metricool-ID (numerisch) werden weiter mit `getScheduledPosts` kontrolliert, sonst
   meldet die Buffer-Kontrolle „nicht gefunden“, trägt `fehlt` ein, und der Post kommt doppelt (CD-K4 hat ein
   Zeitfenster bis 18.12.).
   - `blogId` und `metricool_marke` bei Coday nicht löschen. `check_brands`, `faellig --datum` und `kontrolle` hängen
     daran.
   - `getScheduledPosts` bleibt im Prompt erlaubt, bis kein Post mit Metricool-ID mehr `geplant` ist.
7. **Prompt der Aufgabe:**
   - erlaubt: `get_account`, `list_channels`, `list_posts`, `get_post`, `create_post`
   - verboten: `edit_post`, `delete_post`, `shareNow`, `addToQueue`
   - Dazu ANLEITUNG und README auf Buffer umstellen.
8. **Tests:**
   - Entwürfe (`saveToDraft`) nie eintragen. Ein Entwurf als `entwurf` gilt als erledigt und ginge nie raus.
   - Echte Posts nur als regulären Auftrag aus `faellig --datum` zum geplanten Termin anlegen und sofort eintragen.
   - CD-K4 nicht über Buffer posten, es liegt ab 1.12. in Metricool. Den Karussell-Test mit CD-K3 oder CD-K5 machen.
9. **Warteschlange:** Nach dem ersten Buffer-Lauf zählen, ob die 10 pro Kanal oder für alle Kanäle zusammen gelten
   (`list_posts` mit Status scheduled).
   - Um 6:30 liegen je Kanal bis zu 8 Posts: der von heute plus 7 Tage Vorlauf.
   - Gilt die 10 insgesamt, `vorlauf_tage` auf 3 setzen. Das gilt dann für alle Firmen.
10. **Simulator:** `tools/tests/budget_sim.py` auf Buffer anpassen und durchlaufen lassen. Mit `tools/tests/regr.py`
    prüfen, dass sich bei Bad & Energie und Tezgel nichts ändert.
11. **Vorrat:** Mit 1 Post pro Tag reichen die Coday-Posts nur bis etwa 2.2.2027 statt 8.10.2027. Neue Posts werden bis
    Mitte Januar gebraucht, mit Bildern auf `main`.

## Weitere Konnektoren (Stand 30.11.)

- **Verbunden:**
  - Buffer, Metricool
  - **Windsor.ai for Social Media**: Testphase, nicht bezahlt, danach kostenpflichtig. Verbunden sind Instagram
    (codayweb) und die LinkedIn-Seite „Coday“. Es postet sofort, kann Bild, Karussell, Story und ersten Kommentar.
    Nur als Ausweichweg gedacht.
  - Gmail, Supabase, Vercel, Meetings
- **Verfügbar, nicht verbunden:** Canva, Google Drive/Docs/Sheets/Calendar, Notion, Slack, HubSpot und weitere.
- **GitHub:** Der eingebaute GitHub-MCP ist abgeschaltet. Für GitHub `gh api` (REST) nutzen.

## Log und Kontrolle (kurz)

- In `log.csv` zählt pro Schlüssel (`firma|art|post|nr|netzwerk`) der letzte Eintrag.
- Statuswerte:
  - `geplant`, `manuell`: liegt in Metricool
  - `entwurf`, `freigabe`: gelten als angelegt; `entwurf` wird nie kontrolliert und nie neu eingeplant
  - `veroeffentlicht`
  - `gescheitert`: Fehler bei der Veröffentlichung
  - `fehlt`: in Metricool nicht mehr da
  - `fehler`: Fehler beim Anlegen
- Was in Metricool liegt oder veröffentlicht ist, behält seinen Tag.
- Ganz gescheiterte oder fehlende Feed-Posts kommen wieder in den Plan. Nach einer Limit-Meldung geschieht das erst im
  nächsten Monat.
- Teilweise gescheiterte Posts und Stories nennt der Tagesplan unter „Nicht eingeplant“.
- `kontrolle` listet die Posts bis gestern und verwaiste Posts, also solche, die ein abgebrochener Lauf angelegt, aber
  nicht eingetragen hat.

## Offene Punkte

- **CD-067, CD-069, CD-082** stehen in `zurueckhalten`, sind aber seit 7.11. freigegeben („gib alle frei“) und gehen
  automatisch raus.
  - Termine mit Metricool: 29.1., 13.5. und 13.8.2027. Mit Buffer und 1 Post pro Tag schon etwa 7.12., 5.1. und 25.1.
  - Vor der Umstellung die Caption von CD-067 ergänzen (Erklärung im ersten Kommentar fehlt) und die von CD-069
    (Next.js-Erklärung fehlt), oder die IDs aus `geprueft.txt` streichen.
  - Bei CD-082 den Leistungsumfang mit dem Wartungsangebot abgleichen.
- **Bad & Energie, Tezgel:** Beide haben keine Metricool-Marke, der Gratis-Plan erlaubt nur 1 Marke. Die 3
  Buffer-Gratis-Kanäle braucht Coday. Es warten 30 bzw. 34 Posts auf eine Faktencheck-Freigabe (Plan-Zeilen inklusive
  Story-Versionen, Freigabe über `geprueft.txt`).
- **Verpasst:** CD-101 und CD-102, beide hatten nur ein November-Zeitfenster.
- **README › Einrichtung** beschreibt die alte Desktop-Einrichtung vom 1.11. Nicht danach eine zweite Aufgabe anlegen.
- **Öffentliches Repo:** Wegen der Bild-Links sind auch Prompts und Notizen öffentlich. Die Alternative: das
  öffentliche Repo `Marketing-Bilder` nutzen und `bild_url` löschen.
- **Facebook:** Die Seite hatte bisher kaum Reichweite.
- **main:** Der Arbeitsbranch ist nicht in `main` gemergt. Ein PR ist nur nötig, wenn der Inhaber das möchte.

## Start-Prompt für den neuen Chat

Den neuen Chat in Claude Code im Web mit dem Repo `umutcantezgel-cpu/Marketing` starten. Berechtigungsmodus Auto,
die Konnektoren Metricool und Buffer an.

```text
Wir machen mit der Social-Media-Automation für Coday weiter. Repo umutcantezgel-cpu/Marketing, arbeite auf dem Branch claude/social-media-posting-setup-b4ochg (git fetch, auschecken, pull). Lies zuerst posting/UEBERGABE.md, dann posting/ANLEITUNG.md und posting/README.md.
1. Zieh die geplante Aufgabe trig_01NMQHfJkUHcaP2PSZrvo7bf in diese Sitzung um, genau nach UEBERGABE.md › Geplante Aufgabe (neue anlegen, alte pausieren, prüfen, Testlauf, alte löschen), damit nie zwei Sitzungen posten.
2. Prüfe mit dem Buffer-Konnektor (get_account, list_channels), ob Instagram, Facebook und das Google-Profil in Buffer verbunden sind. Wenn nicht, sag mir genau, was ich in Buffer tun muss.
3. Sobald die Kanäle da sind: stell die tägliche Aufgabe nach dem Umbauplan in UEBERGABE.md in einem Zug von Metricool auf Buffer um (wieder 1 Post pro Tag, Posts mit Metricool-ID weiter über Metricool kontrollieren, erst mit Entwurf testen). Kläre vorher mit mir CD-067 und CD-069 (fehlende Erklärungen). Aktualisiere Anleitung, README und den Prompt der geplanten Aufgabe, committe und pushe.
Arbeite selbstständig und frag nur, wenn du ohne mich nicht weiterkommst.
```
