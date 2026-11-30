# Tests für tools/posting.py

Die Skripte verändern nie das echte Repo. Sie arbeiten in einer schlanken Kopie (ohne `.git`, Bilder als Symlinks).

| Skript | Zweck |
| --- | --- |
| `lean_copy.py BASIS ZIEL` | schlanke Kopie des Repos anlegen (ZIEL darf noch nicht existieren) |
| `budget_sim.py KOPIE ERSTER_TAG LETZTER_TAG [Optionen]` | tägliche Läufe gegen ein nachgebautes Metricool mit 20 Veröffentlichungen pro Monat: Kontrolle, Plan, Duplikat-Prüfung, Anlegen, Eintragen. Optionen: `--aus TAG …` (Lauf fällt aus), `--nichts TAG …` (Lauf plant, legt aber nichts an), `--absturz TAG:N …` (Abbruch nach dem N-ten angelegten Post), `--limit N`, `--loeschen TAG`, `--eigene JJJJ-MM:N`, `--netzausfall NETZ:VON:BIS`. Ausgabe: JSON mit `probleme` (muss leer sein) |
| `regr.py KOPIE` | Plan und Aufträge von Bad & Energie und Tezgel an 7 Stichtagen als JSON; zwei Kopien (alter und neuer Code) vergleichen, um Nebenwirkungen auszuschließen |

Beispiel:

```bash
python3 tools/tests/lean_copy.py . /tmp/sim1
python3 tools/tests/budget_sim.py /tmp/sim1 2026-12-01 2027-03-31 --absturz 2026-12-05:1
```

`budget_sim.py` geht vom Stand November 2026 aus (bis 7.11. veröffentlicht, danach am Limit gescheitert) und
bildet Metricool nach. Für eine Umstellung auf Buffer muss der Simulator angepasst werden (Warteschlange von 10 Posts
pro Kanal statt Monatslimit).
