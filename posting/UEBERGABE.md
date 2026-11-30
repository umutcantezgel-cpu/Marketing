# Übergabe: Social-Media-Automation (Stand 30.11.2026, abends)

Für den nächsten Chat: Hier steht alles, was zum Weitermachen nötig ist. Ablauf und Regeln der täglichen Aufgabe
stehen in [ANLEITUNG.md](ANLEITUNG.md), Hintergrund und Einstellungen in [README.md](README.md).

## Kurzfassung

- **Läuft:** Jeden Morgen um 6:30 plant eine geplante Aufgabe die Coday-Posts über **Metricool** ein (kostenloser
  Plan). Der erlaubt 20 Veröffentlichungen pro Monat, wobei jedes Netzwerk einzeln zählt. Deshalb gibt es 6 Posts pro
  Monat auf Instagram, Facebook und Google, ohne Stories. Jeden Morgen prüft die Aufgabe außerdem, ob die Posts der
  Vortage wirklich veröffentlicht wurden.
- **Nächster Schritt:** Umstellung auf **Buffer**. Der Inhaber will kein Metricool-Abo bezahlen. Buffer ist kostenlos
  und hat kein Monatslimit, damit geht wieder 1 Post pro Tag. Der Buffer-Konnektor ist in claude.ai verbunden. Im
  Buffer-Konto sind aber **noch keine Kanäle verbunden** (Stand 30.11., 19:34), das muss der Inhaber zuerst erledigen.

## Wo was liegt

- Repo `umutcantezgel-cpu/Marketing`, Arbeitsbranch **`claude/social-media-posting-setup-b4ochg`**. Er ist nicht in
  `main` gemergt. Die tägliche Aufgabe committet und pusht auf diesen Branch, also dort weiterarbeiten.
- `posting/`: `einstellungen.json`, `log.csv` (was in Metricool liegt bzw. veröffentlicht ist), `plan.json`,
  `geprueft.txt` (Freigaben), `ANLEITUNG.md`, `README.md` und diese Übergabe.
- `tools/posting.py` (Plan, Aufträge, Kontrolle, Log) und `tools/tests/` (Simulator und Vergleichstests, siehe
  [tools/tests/README.md](../tools/tests/README.md)).
- Tagespläne: `Coday/tagesplan.md`, `Bad-und-Energie/tagesplan.md`, `Tezgel/tagesplan.md`.
- Bilder: Metricool lädt sie per Link direkt aus dem öffentlichen Repo, Branch `main` (`bild_url` in
  `einstellungen.json`).

## Geplante Aufgabe

- Name „Social Media: Posts einplanen“, ID `trig_01NMQHfJkUHcaP2PSZrvo7bf`, täglich 6:30 Europe/Berlin
  (`CRON_TZ=Europe/Berlin 30 6 * * *`).
- Sie feuert in die **alte Sitzung** `session_019irWjuMVEXqgivQDqVC7gw` (den bisherigen Chat). Dort läuft sie weiter,
  solange der alte Chat nicht archiviert wird.
- **Übernahme in den neuen Chat:**
  1. Mit `get_trigger` den Prompt lesen.
  2. Mit `create_trigger` eine neue Aufgabe anlegen: gleicher Name, gleicher Cron, gleicher Prompt. Im Standardmodus ist
     sie an die neue Sitzung gebunden. Bei der Buffer-Umstellung den Prompt anpassen, siehe unten.
  3. Die alte Aufgabe mit `delete_trigger` löschen, damit nicht zwei Sitzungen posten.
  4. Erst danach den alten Chat archivieren.
- Manche Läufe kamen verspätet in der Sitzung an, der vom 27.11. zum Beispiel erst am 28.11. nachmittags. Weil immer
  7 Tage im Voraus geplant wird, schadet das nicht. Die Aufgabe holt alles nach.

## Metricool (aktueller Weg)

- Marke `codayweb`, blogId `7535708`. Verbunden sind Instagram, Facebook und das Google-Unternehmensprofil (`gmb`),
  Zeitzone Europe/Berlin.
- Gratis-Plan:
  - höchstens 20 Veröffentlichungen pro Kalendermonat, jedes Netzwerk zählt
  - darüber hinaus scheitert jeder Post mit „You have reached your Metricool account limit.“
  - nur 1 Marke, kein LinkedIn und kein X
- `einstellungen.json`, Eintrag `coday`: `max_pro_monat` 20, `stories` aus, `netzwerke` instagram, facebook, gmb.
- Liegt in Metricool:

  | Datum | Post | Metricool-IDs |
  | --- | --- | --- |
  | 3.12., 7:30 | CD-100 | Instagram 442676621, Facebook 442676694, Google 442676759 |

  CD-K4 für den 8.12. legt der Lauf am 1.12. an.
- Dezember-Plan: 3.12. CD-100, 8.12. CD-K4, 13.12. CD-105, 19.12. CD-076, 24.12. CD-113, 29.12. CD-106.
- November:
  - 20 Veröffentlichungen gingen vom 2. bis 7.11. raus.
  - Ab dem 8.11. scheiterte alles am Limit. Die gescheiterten Feed-Posts sind neu eingeplant (2027).
  - Gescheiterte Stories werden nicht nachgeholt, weil Stories aus sind.

## Buffer (geplanter Weg)

- Konto `umut@codayweb.de`, Organisation „My organization“, ID `6b0dc0348f42c4e1f7a7164d`, Zeitzone Europe/Berlin.
- Gratis-Plan:
  - 3 Kanäle
  - je Kanal höchstens 10 geplante Posts gleichzeitig; der Platz wird nach dem Veröffentlichen wieder frei, ein
    Monatslimit gibt es nicht
  - unbegrenzt viele Entwürfe
  - kein geplanter erster Kommentar
- Claude-Konnektor „Buffer“ ist verbunden. Die Werkzeuge heißen `mcp__Buffer__*`: `get_account`, `list_channels`,
  `get_channel`, `create_post`, `list_posts`, `get_post`, `edit_post`, `delete_post` und weitere.
- **Offen beim Inhaber:** In Buffer Instagram (codayweb), die Coday-Facebook-Seite und das Google-Unternehmensprofil
  verbinden. Prüfen mit `list_channels` für die Organisation oben; Stand 30.11. war die Liste leer.
- **Umbauplan:**
  1. Mit `list_channels` die Kanal-IDs holen und in `einstellungen.json` bei `coday` eintragen, zum Beispiel
     `buffer_kanaele: {instagram, facebook, gmb}`.
  2. Vor dem Umbau das Schema von `create_post` per ToolSearch laden und genau lesen. Kanal-IDs nie raten.
  3. `tools/posting.py` erzeugt dann Buffer-Aufträge:
     - `channelId`
     - Text: dieselben Texte pro Netzwerk wie bisher
     - Bilder als öffentliche Links
     - Modus mit festem Termin (`customScheduled`), `dueAt` mit Zeitzonen-Offset
     - Netzwerk-Angaben: Instagram Post, Facebook Post, Google „What's new“
     - KI-Kennzeichnung, falls Buffer sie anbietet
  4. Die Kontrolle läuft über `list_posts` bzw. `get_post` (Status `sent` oder `error`) statt über Metricool
     `getScheduledPosts`. Das Log bleibt gleich (siehe unten).
  5. Für Coday `max_pro_monat` entfernen, dann geht wieder jeden Tag ein Post raus. Höchstens 7 Tage Vorlauf, damit die
     Warteschlange von 10 Posts pro Kanal reicht.
  6. Testen in dieser Reihenfolge: erst ein Entwurf (`saveToDraft`), dann ein echter Post, dann ein Karussell, zum
     Beispiel CD-K4 oder CD-K3.
  7. `ANLEITUNG.md`, `README.md` und den Prompt der geplanten Aufgabe auf Buffer umstellen (erlaubte Werkzeuge).
  8. Was schon in Metricool liegt, bleibt dort, damit nichts doppelt rausgeht. Ab dem Umstelltag plant die Aufgabe nur
     noch über Buffer. Metricool kann als kostenloses Konto bleiben.
  9. Den Simulator `tools/tests/budget_sim.py` auf Buffer anpassen und durchlaufen lassen. Mit `tools/tests/regr.py`
     prüfen, dass sich bei Bad & Energie und Tezgel nichts ändert.

## Weitere Konnektoren (Stand 30.11.)

- **Verbunden:**
  - Buffer
  - Metricool
  - **Windsor.ai for Social Media**: Testphase, nicht bezahlt; nach der Testphase kostenpflichtig, daher nur als
    Ausweichweg gedacht.
    - Verbunden sind Instagram (codayweb) und die LinkedIn-Seite „Coday“.
    - Es postet sofort und kann Bild, Karussell, Story und ersten Kommentar.
  - Gmail, Supabase, Vercel, Meetings
- **Verfügbar, aber nicht verbunden:** Canva, Google Drive/Docs/Sheets/Calendar, Notion, Slack, HubSpot und weitere.
- GitHub: Der eingebaute GitHub-MCP ist abgeschaltet; für GitHub `gh api` (REST) nutzen.

## Log und Kontrolle (kurz)

- In `log.csv` zählt pro Schlüssel (`firma|art|post|nr|netzwerk`) der letzte Eintrag.
- Statuswerte:
  - `geplant`, `manuell`: liegt in Metricool
  - `veroeffentlicht`
  - `gescheitert`: Fehler bei der Veröffentlichung
  - `fehlt`: in Metricool nicht mehr da
  - `fehler`: Fehler beim Anlegen
- Was in Metricool liegt oder veröffentlicht ist, behält seinen Tag. Ganz gescheiterte oder fehlende Feed-Posts kommen
  wieder in den Plan. Teilweise gescheiterte Posts und Stories nennt der Tagesplan unter „Nicht eingeplant“.
- `kontrolle` listet die Posts bis gestern und verwaiste Posts, also solche, die ein abgebrochener Lauf angelegt, aber
  nicht eingetragen hat.

## Offene Punkte

- **Bad & Energie, Tezgel:** Beide haben keine Metricool-Marke, der Gratis-Plan erlaubt nur 1 Marke. Die 3
  Buffer-Gratis-Kanäle braucht Coday. Es warten 30 (B&E) bzw. 34 (Tezgel) Posts auf eine Freigabe nach Faktencheck;
  die Freigabe erfolgt über `geprueft.txt`.
- **CD-067** (geplant am 29.1.2027): Der Text verweist auf eine Erklärung im ersten Kommentar, die es noch nicht gibt.
  Buffer Free plant keinen ersten Kommentar.
- **Verpasst:** CD-101 und CD-102, beide hatten nur ein November-Zeitfenster.
- **Öffentliches Repo:** Es ist wegen der Bild-Links öffentlich, damit sind auch Prompts und Notizen öffentlich. Die
  Alternative: das öffentliche Repo `Marketing-Bilder` nutzen und `bild_url` löschen.
- **Facebook:** Die Seite hatte bisher kaum Reichweite.
- **main:** Der Arbeitsbranch ist nicht in `main` gemergt. Ein PR ist nur nötig, wenn der Inhaber das möchte.

## Start-Prompt für den neuen Chat

```text
Wir machen mit der Social-Media-Automation für Coday weiter. Repo umutcantezgel-cpu/Marketing, arbeite auf dem Branch claude/social-media-posting-setup-b4ochg (git fetch, auschecken, pull). Lies zuerst posting/UEBERGABE.md, dann posting/ANLEITUNG.md und posting/README.md.
1. Übernimm die geplante Aufgabe trig_01NMQHfJkUHcaP2PSZrvo7bf in diese Sitzung (neue Aufgabe mit gleichem Prompt und Zeitplan anlegen, alte löschen), damit nicht zwei Sitzungen posten.
2. Prüfe mit dem Buffer-Konnektor (get_account, list_channels), ob Instagram, Facebook und das Google-Profil in Buffer verbunden sind. Wenn nicht, sag mir genau, was ich in Buffer tun muss.
3. Sobald die Kanäle da sind: stell die tägliche Aufgabe nach dem Umbauplan in UEBERGABE.md von Metricool auf Buffer um (wieder 1 Post pro Tag, erst mit Entwurf testen), aktualisiere Anleitung, README und den Prompt der geplanten Aufgabe, committe und pushe.
Arbeite selbstständig und frag nur, wenn du ohne mich nicht weiterkommst.
```
