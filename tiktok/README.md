# TikTok: Coday

Foto-Karussells für TikTok, eingeplant über Buffer (TikTok-Kanal in der Organisation von Instagram, Facebook und
LinkedIn). Mit `planung` `automatic` veröffentlicht Buffer selbst, ohne Musik; mit `notification` erinnert Buffer zur
Sendezeit, und der Sound kommt in der TikTok-App dazu ([einstellungen.json](einstellungen.json)). Die tägliche Aufgabe
plant 3 Tage im Voraus und beantwortet Kommentare auf TikTok und Instagram. Ablauf und Regeln: [ANLEITUNG.md](ANLEITUNG.md).

| Datei | Inhalt |
| --- | --- |
| [einstellungen.json](einstellungen.json) | Weg (Buffer oder Metricool), TikTok-Kanal, Planungsart, Vorlauf |
| [karussells.json](karussells.json) | Inhalte: Hook, Slides, Fakten, Caption, Hashtags, KI-Kennzeichnung |
| [slides/](slides/) | fertige Slides, 1080 × 1920, je Karussell ein Ordner |
| [plan.json](plan.json) | Termine (verteilt von `tools/tiktok.py plan`) |
| [log.csv](log.csv) | was in Metricool liegt oder veröffentlicht ist (schreibt die Aufgabe) |
| [antworten.csv](antworten.csv) | beantwortete oder ausgeblendete Kommentare, nur IDs (schreibt die Aufgabe) |

Quellen: nur Motive, die schon freigegeben sind und über Buffer laufen, und freigegebene Showcase-Seiten
(ohne CD-W023, CD-W025 bis CD-W027). Fakten der Showcase-Karussells stammen aus `Coday/showcase/posts.json`
im Posting-Branch.

## Plan

<!-- plan -->

| Datum | Zeit | ID | Thema | Slides | Status |
| --- | --- | --- | --- | --- | --- |
| Di 15.12. | 19:15 | [TT-T01](slides/TT-T01/) | 4 Website-Fehler, die Kunden kosten | 6 | veroeffentlicht |
| Mi 16.12. | 19:15 | [TT-S01](slides/TT-S01/) | Gasthaus: vorher nur Telefon | 7 | veroeffentlicht |
| Do 17.12. | 19:15 | [TT-T03](slides/TT-T03/) | Website-Alltag 😅 | 5 | veroeffentlicht |
| Fr 18.12. | 19:15 | [TT-S02](slides/TT-S02/) | Fliesenleger-Website mit 163 Seiten | 7 | veroeffentlicht |
| Mi 23.12. | 19:15 | [TT-T04](slides/TT-T04/) | Vorher / Nachher | 5 | veroeffentlicht |
| Do 24.12. | 11:45 | [TT-S04](slides/TT-S04/) | Bewerben in 60 Sekunden | 7 | veroeffentlicht |
| Fr 25.12. | 11:45 | [TT-T07](slides/TT-T07/) | Welche Website braucht dein Betrieb? | 6 | veroeffentlicht |
| Sa 26.12. | 11:45 | [TT-S03](slides/TT-S03/) | Von der Visitenkarte zur Terminbuchung | 7 | veroeffentlicht |
| So 27.12. | 11:45 | [TT-T05](slides/TT-T05/) | Lokal gefunden werden | 6 | veroeffentlicht |
| Mo 28.12. | 19:15 | [TT-S09](slides/TT-S09/) | Boutique-Website | 6 | geplant |
| Di 29.12. | 19:15 | [TT-T06](slides/TT-T06/) | So entsteht eine Website | 6 | geplant |
| Mi 30.12. | 19:15 | [TT-S06](slides/TT-S06/) | Zwei Fragen bis zur passenden Massage | 7 | geplant |
| Do 31.12. | 11:45 | [TT-T08](slides/TT-T08/) | Was moderne Websites können | 6 | offen |
| Fr 01.01. | 11:45 | [TT-S05](slides/TT-S05/) | Sauberkeit zeigen statt beschreiben | 7 | offen |
| Sa 02.01. | 11:45 | [TT-T02](slides/TT-T02/) | PHP 8.2: Ab 1. Januar ohne Sicherheitsupdates | 7 | offen |
| So 03.01. | 11:45 | [TT-S07](slides/TT-S07/) | Eine Seite pro Stadtteil | 7 | offen |
| Mo 04.01. | 19:15 | [TT-S08](slides/TT-S08/) | Gehobener Gartenbau braucht große Bilder | 7 | offen |
