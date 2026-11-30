# Tägliche Aufgabe: Content aus Referenzen

Die geplante Aufgabe „Social Media: Content aus Referenzen“ arbeitet diese Anleitung jeden Morgen in Claude Code ab.

Ziel: Jede Referenz auf codayweb.de/de/work hat Showcase-Posts mit Videos (Startseite und 2 bis 3 Unterseiten).
Wiederholungen der nächsten 14 Tage haben eine frische Aufnahme. Entfernte oder nicht erreichbare Websites sind
gesperrt. Eingeplant wird hier nichts; das macht die Aufgabe „Social Media: Posts einplanen“, sobald Umut eine ID in
`posting/geprueft.txt` einträgt.

## Nur für die Showcase-Aufgabe

Diese Anleitung gilt nur für einen Lauf, dessen Auftrag (Prompt) das Wort **Showcase-Lauf** enthält.

## Regeln

- Ohne Rückfrage erlaubt: die Befehle dieser Anleitung, Lesen von codayweb.de und den Kunden-Websites,
  `tools/showcase.py`, `git pull`, `commit` und `push` in `~/Marketing` (und `~/Marketing-Bilder`, falls vorhanden).
- Verboten:
  - alle Buffer- und Metricool-Aufrufe
  - `posting/geprueft.txt` ändern, überhaupt nie `git add posting`
  - bestehende Texte, Fakten oder freigegebene Videos ändern; `showcase.py texte --ersetzen`
  - Cookies oder Tracking zustimmen, Formulare absenden, Knöpfe mit Wirkung drücken
  - `git reset`, `git checkout`, Force-Push
- Nie nachfragen. Fehlt etwas oder schlägt etwas fehl: den Teil auslassen und im Bericht melden.
- Höchstens **8 Videos pro Lauf** (ein Post = 2 Videos, also höchstens 4 Posts); der Rest folgt morgen.
- Pfade absolut, vor git-Befehlen `GIT_TERMINAL_PROMPT=0`.

## Ablauf

1. **Einrichten:** `bash ~/Marketing/tools/showcase_setup.sh` (darf mehrfach laufen). Meldet es „unvollständig“: nur
   Schritt 2 und 6 machen, Bericht. Dann `GIT_TERMINAL_PROMPT=0 git -C ~/Marketing pull --rebase --autostash`.
2. **Abgleich:** `python3 ~/Marketing/tools/showcase.py abgleich --schreiben`. Es meldet neue Referenzen (`neu`),
   entfernte (`entfernt`) und nicht erreichbare Websites; die beiden letzten sperrt es selbst.
3. **Neue Referenz** (je Lauf höchstens so viele, wie ins Video-Budget passen), für jeden `slug` aus `neu`:
   1. `python3 ~/Marketing/tools/showcase.py lesen SLUG` zeigt den Text der Case Study, den Live-Link und
      Unterseiten-Kandidaten.
   2. Einen Eintrag für `quellen.json` schreiben, **nur mit Fakten von der Case-Study-Seite**, nichts dazuerfinden:
      `slug`, `case_study`, `kunde` (wie auf der Seite), `titel`, `unterzeile`, `branche`, `ort` (fehlt er: null),
      `leistung`, `tech_stack` (Liste), `live_url` (Link „Live-Website ansehen“), `ansichten` (Liste aus nr, titel,
      text), `herausforderung`, `ansatz` (Liste aus titel, text), `plattform`, `ergebnisse` (Liste aus wert, label),
      `seiten`, `hinweise`.
      - `seiten`: zuerst `{"name": "Startseite", "url": live_url, "warum": "Startseite"}`, dann 2 bis 3
        Unterseiten mit `name`, `url` und `warum`.
      - Bevorzugt die Seiten, die die Case Study unter „Ansichten der Website“ oder „Unser Ansatz“ beschreibt
        (Konfigurator, Terminwahl, Leistungen, Speisekarte, Shop …).
      - Nie Impressum, Datenschutz, AGB, Login, Warenkorb, Danke- oder Fehlerseiten oder einzelne Blogartikel.
      - Ohne Live-Website oder bei einer eigenen App von Coday: `"ausgenommen": "Grund"` und keine Posts.
      - Eintragen: `python3 ~/Marketing/tools/showcase.py quelle - <<'EOF'` … `EOF`. Das Skript prüft Pflichtfelder,
        verbotene Seiten und ob jede URL erreichbar ist.
   3. IDs anlegen: `python3 ~/Marketing/tools/showcase.py neu SLUG "Seitenname=URL" "Seitenname=URL"`
      (die Startseite kommt von selbst dazu).
   4. Aufnehmen: `python3 ~/Marketing/tools/showcase.py aufnehmen ID …`.
   5. **Sichtprüfung:** `python3 ~/Marketing/tools/showcase.py bilder ID …` und jedes Einzelbild ansehen (Anfang,
      Mitte, Ende je Format). Cookie-Banner, leere Flächen, Ladekreise, kaputtes Layout, fremde Bewertungen mit Namen
      oder Fotos? Dann einmal neu aufnehmen; ist es danach nicht besser:
      `python3 ~/Marketing/tools/showcase.py sperren ID "Grund"` und melden.
   6. **Texte** je Post: `python3 ~/Marketing/tools/showcase.py texte ID - <<'EOF'` mit
      `{"texte": [{"zeile1": …, "text": …}, {"zeile1": …, "text": …}], "hashtags": "…", "alt": "…"}`.
      - Stimme: Du-Form, aus Umuts Sicht als Ein-Personen-Agentur („ich“), sachlich, ohne Werbefloskeln.
      - `zeile1`: Startseite „Neue Website für {Kunde} aus {Ort}“ (ohne Ort nur „Neue Website für {Kunde}“);
        Unterseite „{Seitenname} für {Kunde}: {was die Seite leistet}“.
      - `text`: ein bis zwei Sätze aus der Case Study: was gebaut wurde und was daran besonders ist. Zwei
        verschiedene Varianten (die zweite für die Wiederholung). Keine Zahlen, Kunden, Zitate oder Telefonnummern,
        die nicht auf der Case-Study-Seite stehen; keine Telefonnummern überhaupt.
      - CTA und Link setzt das Skript selbst dazu.
      - `hashtags`: Branche, Ort, `#webdesign #websiteerstellen`, dazu Set L
        `#wetzlar #mittelhessen #lahndill #giessen #webdesignwetzlar`.
      - Vorbild: die Texte in `posts.json` (zum Beispiel CD-W019).
   7. Nicht in `posting/geprueft.txt` eintragen; im Bericht als „wartet auf Freigabe“ melden.
4. **Neuaufnahmen:** `python3 ~/Marketing/tools/showcase.py neuaufnahme` nennt Posts, deren Wiederholung in den
   nächsten 14 Tagen ansteht und deren Aufnahme bis dahin älter als 60 Tage ist. Sie aufnehmen (zählt zum
   Video-Budget), Sichtprüfung wie in 3.5. Texte bleiben.
5. **Ist nichts neu und nichts fällig:** kurzer Bericht, fertig.
6. **Speichern:** `git -C ~/Marketing add Coday/showcase`, committen mit „Showcase: Stand JJJJ-MM-TT“, dann
   `GIT_TERMINAL_PROMPT=0 git -C ~/Marketing pull --rebase --autostash` und pushen. Die Videos liegen zurzeit im
   Arbeitsbranch unter `Coday/showcase/medien/`; gibt es `~/Marketing-Bilder` und zeigt `showcase_medien_url` in
   `posting/einstellungen.json` dorthin, die Medien dort zuerst committen und pushen.
7. **Bericht** auf Deutsch, kurz:
   - neue Referenzen mit IDs und Links zu den Videos
     (`https://github.com/umutcantezgel-cpu/Marketing/blob/claude/social-media-posting-setup-b4ochg/Coday/showcase/medien/ID-9x16.mp4`)
   - was auf Freigabe wartet: Die ID gehört in `posting/geprueft.txt`, sobald der Kunde zugestimmt hat
   - was neu aufgenommen oder gesperrt wurde, mit Grund
   - Fehler und was morgen noch folgt
