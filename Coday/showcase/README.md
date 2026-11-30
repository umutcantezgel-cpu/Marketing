# Website-Showcase

Aus jeder Referenz auf [codayweb.de/de/work](https://www.codayweb.de/de/work) entstehen kurze Scroll-Videos der
Kunden-Website: Startseite und 2 Unterseiten, je 9:16 (Instagram-Reels), 4:5 (Facebook, LinkedIn) und ein
Standbild 4:5 (Google). Die tägliche Aufgabe plant sie in den Mittags-Slot, sobald ihre ID in
[posting/geprueft.txt](../../posting/geprueft.txt) steht (erst nach Zustimmung des Kunden).

| Datei | Inhalt |
| --- | --- |
| [quellen.json](quellen.json) | eine Zeile pro Referenz: Fakten aus der Case Study (Kunde, Branche, Ort, Leistungen, Tech Stack, Ansichten, Ergebnisse), Live-URL, Unterseiten, Markenfarbe (`farbe`, mit `"fest": true` überschreibbar), Sperren, Abrufdatum |
| [posts.json](posts.json) | ein Eintrag pro Seite: ID (CD-W001 …), URL, zwei Textvarianten, Hashtags, Aufnahmedatum, Medien |
| [../../tools/showcase.py](../../tools/showcase.py) | Aufnahme, Videos, Abgleich mit /de/work, Texte; `tools/showcase_setup.sh` richtet den Container ein |

Medien liegen zurzeit hier unter [medien/](medien/) im Arbeitsbranch (`showcase_medien_url` in `posting/einstellungen.json`); gibt es später das öffentliche Repo Marketing-Bilder, ziehen sie dorthin um. Ablauf der täglichen Aufgabe: [ANLEITUNG.md](ANLEITUNG.md).

## Seiten (Stand 30.11.2026)

| ID | Website | Seite | URL | Warum |
| --- | --- | --- | --- | --- |
| CD-W001 | tezgel.de | Startseite | https://www.tezgel.de | Startseite |
| CD-W002 | tezgel.de | Termin vereinbaren | https://www.tezgel.de/termin | Ansicht 01.2 Terminwahl / Ansatz 03.3 |
| CD-W003 | tezgel.de | Fliesen-Konfigurator | https://www.tezgel.de/fliesen/konfigurator | Ansicht 01.3 Fliesen-Konfigurator / Ansatz 03.2 |
| CD-W004 | revepur.de | Startseite | https://www.revepur.de | Startseite |
| CD-W005 | revepur.de | Terminanfrage | https://www.revepur.de/booking | Ansicht 01.2 Anfrageseite / Ansatz 03.2 Terminanfrage in drei Schritten |
| CD-W006 | revepur.de | Preise und Zeiten | https://www.revepur.de/preise | Ansicht 01.4 Preise und Zeiten |
| CD-W007 | karriere.bad-energie.de | Startseite | https://karriere.bad-energie.de | Startseite |
| CD-W008 | karriere.bad-energie.de | Wärmepumpen-Jobs | https://karriere.bad-energie.de/arbeiten-bei-uns/waermepumpen | Ansicht 01.1 Schwerpunkt Wärmepumpen |
| CD-W009 | karriere.bad-energie.de | Bewerbung | https://karriere.bad-energie.de/bewerbung | Ansicht 01.2 Bewerbungsseite / Ansatz 03.1 Bewerbung in 60 Sekunden |
| CD-W010 | akan-dienstleistungen.de | Startseite | https://www.akan-dienstleistungen.de | Startseite |
| CD-W011 | akan-dienstleistungen.de | Leistungen | https://www.akan-dienstleistungen.de/leistungen | Ansicht 01.1 Sechs Leistungen / Ansatz 03.1 Eine Seite je Leistung |
| CD-W012 | akan-dienstleistungen.de | Referenzen (Vorher/Nachher) | https://www.akan-dienstleistungen.de/referenzen | Ansicht 01.2 Schieberegler auf der Referenzseite / Ansatz 03.2 |
| CD-W013 | batherm.de | Startseite | https://www.batherm.de | Startseite |
| CD-W014 | batherm.de | Kostenlose Erstberatung | https://www.batherm.de/beratung | Ansatz 03.2 Terminbuchung (Calendly) für die kostenlose Fachberatung |
| CD-W015 | batherm.de | Notdienst | https://www.batherm.de/notdienst | Ansatz 03.2: eigene Seite für Notfälle |
| CD-W016 | wetzlar-schlüsseldienst.de | Startseite | https://www.xn--wetzlar-schlsseldienst-3lc.de/ | Startseite |
| CD-W017 | wetzlar-schlüsseldienst.de | Notdienst | https://www.xn--wetzlar-schlsseldienst-3lc.de/leistungen/notdienst | Ergebnisse: Notdienst mobil; Fokus Notfallkunden (Seite aus Navigation/Sitemap) |
| CD-W018 | wetzlar-schlüsseldienst.de | Stadtteilseite Altstadt | https://www.xn--wetzlar-schlsseldienst-3lc.de/schluesseldienst-wetzlar-altstadt | Ansatz 03.2 Stadtteil-Landingpages für jeden Wetzlarer Bezirk |
| CD-W019 | lindener-ratsstuben.de | Startseite | https://www.lindener-ratsstuben.de/de | Startseite |
| CD-W020 | lindener-ratsstuben.de | Speisekarte | https://www.lindener-ratsstuben.de/de/menu | Ansatz 03.2 Digitale Speisekarte; Startseiten-Button Speisekarte entdecken |
| CD-W021 | lindener-ratsstuben.de | Tisch reservieren | https://www.lindener-ratsstuben.de/de/reservation | Ansicht 01.1: Button Tisch reservieren; Problem: Reservierung nur telefonisch |
| CD-W022 | talia-boutique.de | Startseite | https://talia-boutique.de/ | Startseite |
| CD-W023 | talia-boutique.de | Lookbook | https://talia-boutique.de/lookbook | Ansatz 03.2 Lookbook und Journal |
| CD-W024 | talia-boutique.de | Journal | https://talia-boutique.de/journal | Ansatz 03.2 Lookbook und Journal |
| CD-W025 | ay-nur.de | Startseite | https://ay-nur.de | Startseite |
| CD-W026 | ay-nur.de | Kollektionen | https://ay-nur.de/kollektionen | Ansatz 03.1: Kollektionen als Vorschau mit Launch-Zeitraum; Lösung nennt Kollektions-Vorschau |
| CD-W027 | ay-nur.de | Gemeinden (B2B) | https://ay-nur.de/gemeinden | Ansatz 03.2 Eigener B2B-Pfad für Gemeinden |
| CD-W028 | memobaut.de | Startseite | https://memobaut.de | Startseite |
| CD-W029 | memobaut.de | Leistung Landschaftsbau | https://memobaut.de/leistungen/landschaftsbau | Ansatz 03.1 große Bilder auf den Leistungsseiten (Plattform: Leistungsseiten) |
| CD-W030 | memobaut.de | Standort Aßlar-Werdorf | https://memobaut.de/standorte | Ansatz 03.3 Local SEO: Standortseite mit Einsatzgebiet |

Ohne Video (`ausgenommen` in quellen.json):

- **Hey Fede! Dessertbar & Café**: Case Study ohne Live-Website; hey-fede.de antwortete am 30.11.2026 mit HTTP 503
- **Starpi**: eigene Web-App von Coday, keine Kunden-Website: kein Showcase-Video, solange Umut es nicht will

Weitere Unterseiten-Vorschläge, die nicht gewählt sind, stehen in quellen.json unter `seiten` mit `"gewaehlt": false`.
