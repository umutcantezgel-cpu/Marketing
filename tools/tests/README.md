# Tests für tools/posting.py

Die Skripte verändern nie das echte Repo. Sie arbeiten in einer schlanken Kopie (ohne `.git`, Bilder als Symlinks).

| Skript | Zweck |
| --- | --- |
| `lean_copy.py BASIS ZIEL` | schlanke Kopie des Repos anlegen (ZIEL darf noch nicht existieren) |
| `budget_sim.py KOPIE ERSTER_TAG LETZTER_TAG [Optionen]` | tägliche Läufe gegen ein nachgebautes Buffer (Standard) oder mit `--weg metricool` gegen das alte Metricool mit Monatslimit. Ausgabe: JSON mit `probleme` (muss leer sein) und Kennzahlen, zum Beispiel Posts pro Tag im Monatsschnitt |
| `regr.py KOPIE` | Plan und Aufträge von Bad & Energie und Tezgel an 7 Stichtagen als JSON; zwei Kopien (alter und neuer Code) vergleichen, um Nebenwirkungen auszuschließen |

Buffer-Optionen von `budget_sim.py`: `--aus TAG …` (Lauf fällt aus), `--absturz TAG:N …` (Abbruch nach dem N-ten
angelegten Post, bevor er eingetragen ist), `--spaet TAG:HH:MM …` (Lauf kommt spät), `--kanal-limit N`,
`--org-limit N` (Warteschlange für die ganze Organisation), `--api-limit N`, `--netzausfall NETZ:VON:BIS`,
`--kanaele NETZ …`, `--showcase N:M` (N Websites mit je M Showcase-Posts), `--sperre SLUG:TAG`,
`--ohne-metricool`.

Geprüft wird: nie doppelt angelegt; derselbe Post auf einem Netzwerk nur als Wiederholung (Bild-Posts frühestens nach
90 Tagen und nur zeitlose, Showcase nach 42 Tagen mit wechselnder Textvariante); Posts aus Metricool nie über Buffer;
nie mehr als 3 Posts pro Tag und Kanal; Warnung im Vorrat vor dem ersten leeren Slot; Saison-Fenster; Showcase im
Mittags-Slot, dieselbe Website nie zweimal in 7 Tagen, gesperrte Website danach nicht mehr; Warteschlange höchstens 10
pro Kanal; kein `fehler` im Log bei Limit-Meldungen; API höchstens 600 pro Tag und 3000 in 30 Tagen; Kontrolle ohne
hängende Einträge.

Beispiele:

```bash
python3 tools/tests/lean_copy.py . /tmp/sim1
python3 tools/tests/budget_sim.py /tmp/sim1 2026-12-01 2027-04-30 --showcase 11:3 --absturz 2026-12-05:2 \
  --aus 2026-12-10 2026-12-11 --spaet 2026-12-15:16:40 --sperre site03:2027-01-10 --ohne-metricool
python3 tools/tests/lean_copy.py . /tmp/alt   # vorher vom alten Stand
python3 tools/tests/regr.py /tmp/alt > alt.json && python3 tools/tests/regr.py /tmp/sim2 > neu.json && cmp alt.json neu.json
```

Stand 30.11.2026: alle Szenarien ohne Probleme; `regr.py` für Bad & Energie und Tezgel identisch mit dem Stand vor dem
Buffer-Umbau.
