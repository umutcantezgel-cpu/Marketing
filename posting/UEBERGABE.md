# Übergabe: Social-Media-Automation (Stand 30.11.2026, nachts)

Für den nächsten Chat: Hier steht alles, was zum Weitermachen nötig ist. Ablauf und Regeln der täglichen Aufgabe stehen
in [ANLEITUNG.md](ANLEITUNG.md), Hintergrund und Einstellungen in [README.md](README.md). Das Repo ist öffentlich,
deshalb stehen hier keine E-Mail-Adressen oder Schlüssel.

## Kurzfassung

- **Umgestellt auf Buffer** (30.11.): Coday postet 3 Feed-Posts pro Tag über Buffer, mittags ein Website-Showcase,
  sobald Showcase-Posts freigegeben sind. Vorher lief eine Aufgabe in einem anderen Claude-Konto über Metricool
  (gratis nur 20 Veröffentlichungen im Monat). Diese alte Aufgabe soll gelöscht sein; die neue ANLEITUNG hält sie an,
  falls sie doch noch läuft (Kennwort „Buffer-Lauf“ im Prompt).
- **Kanäle in Buffer** (Stand 30.11.): Instagram `codayweb` (Business) und die Facebook-Seite Coday sind übernommen.
  Das LinkedIn-Profil „Umutcan Emre Tezgel“ ist verbunden, aber ausgeschlossen, bis Umut es freigibt (gewünscht war die
  Seite „Coday“). Das Google-Unternehmensprofil fehlt; gratis sind nur 3 Kanäle.
- **Vorrat:** Bei 3 Posts pro Tag reichen die Bild-Posts, die noch nie draußen waren, bis etwa 19.12.2026. Danach
  kommen nur Wiederholungen nach 90 Tagen und Showcase-Posts. Zahlen und Optionen siehe „Offene Punkte“.

## Wo was liegt

- Repo `umutcantezgel-cpu/Marketing`, Arbeitsbranch **`claude/social-media-posting-setup-b4ochg`** (nicht in `main`
  gemergt). Die Aufgaben committen und pushen auf diesen Branch. Im Cloud-Container liegt das Repo unter
  `/home/user/Marketing`, `~/Marketing` ist ein Symlink darauf.
- `posting/`: `einstellungen.json`, `log.csv`, `plan.json`, `geprueft.txt`, `ANLEITUNG.md`, `README.md`, diese Übergabe.
- `tools/posting.py`: Plan, Aufträge, Kontrolle, Abgleich, Log. `tools/tests/`: Simulator und Vergleichstest, siehe
  [tools/tests/README.md](../tools/tests/README.md).
- `Coday/showcase/`: Showcase-Quellen und -Posts; `tools/showcase.py` nimmt die Videos auf.
- Tagespläne: `Coday/tagesplan.md`, `Bad-und-Energie/tagesplan.md`, `Tezgel/tagesplan.md`.
- Bilder: Buffer lädt sie per Link aus diesem öffentlichen Repo, Branch `main` (`bild_url`). Neue Bilder müssen auf
  `main`, per PR.

## Buffer

- Organisation „My organization“, ID `6b0dc0348f42c4e1f7a7164d`, Zeitzone Europe/Berlin.
- Kanäle (aus `list_channels`, 30.11.): Instagram `6b0dc6638541f09ecbfaa84c`, Facebook-Seite `6b0dc7dd8541f09ecbfad28d`,
  LinkedIn-Profil `6b0dc8048541f09ecbfadc75` (ausgeschlossen, siehe `buffer_ausgeschlossen`).
- Gratis-Plan laut buffer.com/pricing (30.11.): 3 Kanäle, 10 geplante Posts **pro Kanal**, API 1000 Anfragen pro Kanal und
  Monat, höchstens 3000. `get_account` meldet `scheduledPosts: 10` auf Ebene der Organisation, gemeint ist pro Kanal.
  `rateLimit` in jeder Antwort: 150 pro 15 Minuten, 600 pro Tag, 3000 pro 30 Tage.
- Bedarf: etwa 10 Anfragen pro Tag bei 2 Kanälen, 16 bei 4 Kanälen (je Post und Kanal ein `create_post`, dazu
  `get_account`, `list_channels`, Kontrolle, Duplikat-Prüfung, ein `get_post`); höchstens 500 in 30 Tagen.
- Essentials: 6 $ pro Kanal und Monat (5 $ bei jährlicher Zahlung), unbegrenzt viele geplante Posts und Kanäle.
- `list_posts` liefert auch alte, über das Netzwerk importierte Posts (`via: network`); die Abfragen filtern deshalb
  immer nach Kanal und Tag. Zeiten kommen in UTC (`…Z`).
- Buffer gratis plant keinen ersten Kommentar.

## Metricool (Übergang)

- Marke `codayweb`, blogId `7535708`. Der Metricool-Konnektor in diesem Claude-Konto gehört zu einem anderen
  Metricool-Konto (Marke 7512139 ohne Netzwerke): `getScheduledPosts` für 7535708 antwortet „Access denied“.
- Liegt noch in Metricool: **CD-100 am 3.12., 7:30** (Instagram 442676621, Facebook 442676694, Google 442676759).
  Metricool veröffentlicht ihn selbst; er belegt am 3.12. den ersten Slot und wird nie über Buffer angelegt.
- Ohne Zugriff: Umut nach dem 3.12. fragen, ob CD-100 erschienen ist, und dann eintragen:
  `coday|feed|CD-100|1|instagram;veroeffentlicht;442676621;` (ebenso facebook und gmb).
- `blogId` und `metricool_marke` bei Coday bleiben, bis kein Post mit Metricool-ID mehr `geplant` ist.

## Geplante Aufgaben in dieser Sitzung

Angelegt am 30.11.2026 mit `create_trigger`, gebunden an die Cloud-Sitzung, in der sie entstanden sind (ohne eigene
Konnektoren; sie nutzen die der Sitzung). Diese Sitzung **nie archivieren**. Die alte Metricool-Aufgabe im anderen
Konto ist laut Umut gelöscht (30.11.).

| Aufgabe | ID | Zeit | Kennwort im Prompt | Anleitung |
| --- | --- | --- | --- | --- |
| Social Media: Posts einplanen | `trig_01S7jLAeE5ufdXCpzqdqNndy` | `CRON_TZ=Europe/Berlin 30 6 * * *` | Buffer-Lauf | [ANLEITUNG.md](ANLEITUNG.md) |
| Social Media: Content aus Referenzen | `trig_01MXpo6Wa1FJMPDAWxUf8cNB` | `CRON_TZ=Europe/Berlin 12 5 * * *` | Showcase-Lauf | [../Coday/showcase/ANLEITUNG.md](../Coday/showcase/ANLEITUNG.md) |

- A darf Buffer `get_account`, `list_channels`, `get_channel`, `list_posts`, `get_post`, `create_post` (nur Argumente
  aus `faellig --datum`) und Metricool `getBrandSettings`, `getScheduledPosts`; verboten sind `edit_post`,
  `delete_post`, `shareNow`, `shareNext`, `addToQueue`, Entwürfe, Ideen, Tags, Vorlagen.
- B darf keine Buffer- oder Metricool-Aufrufe, nie `git add posting`, nichts freigeben.
- Prompts wörtlich: `get_trigger` mit der ID. Ändern mit `update_trigger`, nie löschen und neu anlegen.

## Website-Showcase (Stand 30.11., abends)

- `Coday/showcase/quellen.json`: 12 Referenzen von /de/work (Abruf 30.11.); Starpi (eigene App) und Hey Fede (keine
  Live-Website, HTTP 503) ausgenommen. `posts.json`: CD-W001 bis CD-W030 (Startseite und 2 Unterseiten je Website),
  Tabelle in `Coday/showcase/README.md`.
- Beispiel CD-W019 (Lindener Ratsstuben, Startseite) aufgenommen und betextet; Probe-Medien in
  `Coday/showcase/probe/` auf dem Arbeitsbranch (nur für Test und Abnahme).
- Buffer-Entwurfstest 30.11. mit raw-Link von GitHub: angenommen (Instagram-Reel `6b0ddec745874ff0ee02c13f`, Facebook
  `6b0ddecd09dd927e08bac5a4`, beide Status draft, `video/mp4`, 18 s). Diese zwei Entwürfe nur mit Umuts OK löschen.
- 30.11. abends: Beispielvideo von Umut abgenommen, alle Seiten aufgenommen und betextet. Alle Kunden haben laut Umut
  zugestimmt: CD-W001 bis CD-W030 in `geprueft.txt` (ohne CD-W023, gesperrt). Mittags-Slot mit Showcase ab 3.12.;
  Vorrat dann bis 29.12., der erste leere Slot am 30.12.
- Medien vorerst im Arbeitsbranch unter `Coday/showcase/medien/`, weil das Repo Marketing-Bilder fehlt.
- Werkzeuge: `tools/showcase.py` (status, abgleich, aufnehmen, bilder, neuaufnahme, neu, texte),
  `tools/showcase_capture.js`, `tools/showcase_setup.sh`; Tests `python3 -m unittest tools/tests/test_showcase.py`.

## Log und Kontrolle (kurz)

- In `log.csv` zählt pro Schlüssel (`firma|art|post|nr|netzwerk`) der letzte Eintrag. `art` ist der Slot (`feed`,
  `feed2`, `feed3`), `nr` die Wiederholung. Die Spalte `metricool_id` hält die Post-ID: 24 Hex-Zeichen für Buffer,
  rein numerisch für Metricool.
- Statuswerte: `geplant`, `veroeffentlicht`, `gescheitert`, `fehlt`, `fehler` (beim Anlegen); `entwurf`, `manuell`,
  `freigabe` nur im Metricool-Weg.

## Ziel bis Jahresende

- Umut (30.11.): Alles, was es für Coday gibt, soll bis 1.1.2027 gepostet sein; ab Januar kommt ein neuer Vorrat für
  3 Monate. `frist: 2026-12-31` bei Coday: `vorrat` meldet jeden freigegebenen Post, der erst danach käme.
- Stand 30.11.: Alles Freigegebene ist bis 29.12. eingeplant (auch in der Simulation mit Absturz, zwei ausgefallenen
  Läufen und Facebook-Ausfall). Erst im Januar wegen ihres Zeitfensters: CD-087 (1.1.) und CD-114 (2.1.).
- Nicht dabei: CD-001 bis CD-016, K1, K2 (Arena-Lizenz), CD-101 und CD-102 (November verpasst), Stories (aus),
  CD-067 und CD-069 laufen seit 30.11. mit ergänzter Caption (`caption_ersatz`, von Umut freigegeben): 3.12. und 14.12.

## Offene Punkte

- **Vorrat** (Simulation 1.12.2026–30.6.2027, Instagram, Posts pro Tag im Monatsschnitt):
  - 90 Tage Abstand, ohne Showcase: Dez 1,9 · Jan 0,1 · Feb 0,2 · Mär 1,3 · Apr 0,0 · Mai 0,3 · Jun 1,3
  - 90 Tage, 11 Websites × 3 Showcase-Posts freigegeben: Dez 3,0 · Jan 0,7 · Feb 0,9 · Mär 2,2 · Apr 0,8 · Mai 0,9
  - 30 Tage Abstand mit Showcase: etwa 2,3; 21 Tage mit Showcase: etwa 2,9; 21 Tage ohne Showcase: etwa 2,2
  - 47 zeitlose Bild-Posts tragen bei 90 Tagen nur etwa 0,5 Posts pro Tag. Für dauerhaft 3 pro Tag mit 90 Tagen
    fehlen rund 150 zeitlose Posts, oder `wiederholung_tage` sinkt auf etwa 21.
- **CD-067, CD-069:** erledigt. Die Captions sind über `caption_ersatz` in `einstellungen.json` ergänzt (Umuts OK vom
  30.11.), beide wieder in `geprueft.txt`.
- **CD-082:** am 30.11. mit codayweb.de/de/wordpress-wartung (Stand 03.11.2026) abgeglichen: passt.
- **LinkedIn:** Profil freigeben (aus `buffer_ausgeschlossen` streichen) oder die Seite Coday verbinden.
- **Google-Unternehmensprofil:** braucht einen vierten Kanal (Essentials) oder den Tausch gegen einen anderen Kanal.
- **Showcase:** Ablage der Videos im Repo Marketing-Bilder (fehlt noch); bis dahin im Arbeitsbranch.
- **Bad & Energie, Tezgel:** keine Kanäle; 30 bzw. 34 Posts warten auf eine Faktencheck-Freigabe.
- **Verpasst:** CD-101 und CD-102 (nur November-Fenster).
