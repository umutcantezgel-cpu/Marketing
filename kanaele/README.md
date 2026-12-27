# Coday auf X, LinkedIn-Unternehmensseite und TikTok

Alle freigegebenen Coday-Posts aus diesem Repo, eingeplant über Buffer (eigenes Konto, Organisation und Kanäle in
[einstellungen.json](einstellungen.json)). Instagram, Facebook und das LinkedIn-Profil plant weiter die Posting-Aufgabe
im Branch `claude/social-media-posting-setup-b4ochg`; dieses Werkzeug fasst nur diese drei Kanäle an.

- **Inhalt:** Bild-Posts und Karussells (ohne Arena-Bilder, ohne Posts, die auf eine Freigabe warten), die
  Website-Showcase-Videos und für TikTok die Story-Bilder. Texte pro Kanal: LinkedIn mit Link und 4 Hashtags,
  X kurz mit Link, TikTok mit „codayweb.de“ statt „Link in Bio“. TikTok bekommt nur Bilder, die nicht schon in den
  Karussells stecken; die 3:4-Bilder stehen dort mittig auf 9:16 (`kanaele/tiktok/`).
- **Takt:** LinkedIn werktags 5, am Wochenende und an Feiertagen 3; X täglich 6; TikTok täglich 4 zusätzlich zum
  Karussell. Saison-Posts nur in ihrem Zeitfenster.
- **Werkzeug:** [tools/kanaele.py](../tools/kanaele.py), Ablauf in [tiktok/ANLEITUNG.md](../tiktok/ANLEITUNG.md).
- **Dateien:** `posts.json` (Texte und Medien pro Kanal), `plan.json`, `log.csv`, `assets.json` (Buffer-Asset-IDs).

<!-- plan -->

| Kanal | Posts | erster Termin | letzter Termin | eingeplant oder veröffentlicht |
| --- | --- | --- | --- | --- |
| linkedin | 93 | 2026-12-15 18:00 | 2027-01-07 10:30 | 55 |
| twitter | 93 | 2026-12-15 17:45 | 2027-01-02 08:30 | 81 |
| tiktok | 77 | 2026-12-15 21:30 | 2027-01-07 08:15 | 41 |

| Termin | Kanal | Post | Titel | Status |
| --- | --- | --- | --- | --- |
| 2026-12-15 18:00 | linkedin | CD-K4 | Vor den Feiertagen | veroeffentlicht |
| 2026-12-16 08:00 | linkedin | CD-105 | Pension: direkt buchen | veroeffentlicht |
| 2026-12-16 10:30 | linkedin | CD-017 | Handwerk | veroeffentlicht |
| 2026-12-16 14:30 | linkedin | CD-W001 | Fliesenverlegung Tezgel: Startseite | veroeffentlicht |
| 2026-12-16 16:15 | linkedin | CD-044 | Server aktuell? | veroeffentlicht |
| 2026-12-16 18:00 | linkedin | CD-025 | 3D begehbar | veroeffentlicht |
| 2026-12-17 08:00 | linkedin | CD-067 | Core Web Vitals | veroeffentlicht |
| 2026-12-17 10:30 | linkedin | CD-W004 | Rêve Pur: Startseite | veroeffentlicht |
| 2026-12-17 14:30 | linkedin | CD-026 | Meme: Plugin-Update | veroeffentlicht |
| 2026-12-17 16:15 | linkedin | CD-027 | Behind the Scenes | veroeffentlicht |
| 2026-12-17 18:00 | linkedin | CD-W007 | Bad & Energie: Startseite | veroeffentlicht |
| 2026-12-18 08:00 | linkedin | CD-054 | Kontaktformular kaputt? | veroeffentlicht |
| 2026-12-18 10:30 | linkedin | CD-022 | Lokal | veroeffentlicht |
| 2026-12-18 14:30 | linkedin | CD-023 | Vorher/Nachher (Konzept) | veroeffentlicht |
| 2026-12-18 16:15 | linkedin | CD-W010 | AKAN Dienstleistung: Startseite | veroeffentlicht |
| 2026-12-18 18:00 | linkedin | CD-K3 | 5 Website-Mythen | veroeffentlicht |
| 2026-12-19 10:00 | linkedin | CD-070 | Zahlen: Mobile Performance | veroeffentlicht |
| 2026-12-19 15:00 | linkedin | CD-W013 | Batherm Haustechnik: Startseite | veroeffentlicht |
| 2026-12-19 17:30 | linkedin | CD-018 | Schlüsseldienst | veroeffentlicht |
| 2026-12-20 10:00 | linkedin | CD-045 | Updates aufschieben | veroeffentlicht |
| 2026-12-20 15:00 | linkedin | CD-W016 | Schlüssel Schmiede Wetzlar: Startseite | veroeffentlicht |
| 2026-12-20 17:30 | linkedin | CD-049 | Headless CMS | veroeffentlicht |
| 2026-12-21 08:00 | linkedin | CD-068 | PHP-Version ≠ WordPress-Version | veroeffentlicht |
| 2026-12-21 10:30 | linkedin | CD-074 | Humor: kein Menü | veroeffentlicht |
| 2026-12-21 14:30 | linkedin | CD-W019 | Lindener Ratsstuben: Startseite | veroeffentlicht |
| 2026-12-21 16:15 | linkedin | CD-072 | Erst Skizze, dann Code | veroeffentlicht |
| 2026-12-21 18:00 | linkedin | CD-055 | Auf dem Handy unlesbar? | veroeffentlicht |
| 2026-12-22 08:00 | linkedin | CD-W022 | Talia Boutique: Startseite | veroeffentlicht |
| 2026-12-22 10:30 | linkedin | CD-065 | Aus dem Lahntal | veroeffentlicht |
| 2026-12-22 14:30 | linkedin | CD-058 | Vorher warten, nachher da | veroeffentlicht |
| 2026-12-22 16:15 | linkedin | CD-W028 | Memo BauT: Startseite | veroeffentlicht |
| 2026-12-22 18:00 | linkedin | CD-071 | Zahlen: Accessibility und SEO | veroeffentlicht |
| 2026-12-23 08:00 | linkedin | CD-019 | Friseur | veroeffentlicht |
| 2026-12-23 10:30 | linkedin | CD-W002 | Fliesenverlegung Tezgel: Termin vereinbaren | veroeffentlicht |
| 2026-12-23 14:30 | linkedin | CD-046 | Backup vor jedem Update | veroeffentlicht |
| 2026-12-23 16:15 | linkedin | CD-050 | Schnelle Shops | veroeffentlicht |
| 2026-12-23 18:00 | linkedin | CD-069 | Was ist Next.js? | veroeffentlicht |
| 2026-12-24 10:00 | linkedin | CD-113 | Weihnachtsgruß aus Wetzlar | veroeffentlicht |
| 2026-12-24 15:00 | linkedin | CD-W005 | Rêve Pur: Terminanfrage | veroeffentlicht |
| 2026-12-24 17:30 | linkedin | CD-075 | Humor: statische Seiten | veroeffentlicht |
| 2026-12-25 10:00 | linkedin | CD-073 | Montag, 8 Uhr | veroeffentlicht |
| 2026-12-25 15:00 | linkedin | CD-056 | Website von 2015? | veroeffentlicht |
| 2026-12-25 17:30 | linkedin | CD-W008 | Bad & Energie: Wärmepumpen-Jobs | veroeffentlicht |
| 2026-12-26 10:00 | linkedin | CD-066 | Einzugsgebiet | veroeffentlicht |
| 2026-12-26 15:00 | linkedin | CD-059 | 30 Plugins zu 0 | veroeffentlicht |
| 2026-12-26 17:30 | linkedin | CD-W011 | AKAN Dienstleistung: Leistungen | veroeffentlicht |
| 2026-12-27 10:00 | linkedin | CD-K5 | Was der Website-Check prüft | veroeffentlicht |
| 2026-12-27 15:00 | linkedin | CD-020 | Boutique | veroeffentlicht |
| 2026-12-27 17:30 | linkedin | CD-047 | Notfall: Ruhe bewahren | veroeffentlicht |
| 2026-12-28 08:00 | linkedin | CD-076 | Humor: PHP 8.2 nach Silvester | geplant |
| 2026-12-28 10:30 | linkedin | CD-W014 | Batherm Haustechnik: Kostenlose Erstberatung | geplant |
| 2026-12-28 14:30 | linkedin | CD-051 | Lokal gefunden werden | geplant |
| 2026-12-28 16:15 | linkedin | CD-107 | Wem gehört deine Domain? | geplant |
| 2026-12-28 18:00 | linkedin | CD-W017 | Schlüssel Schmiede Wetzlar: Notdienst | geplant |
| 2026-12-29 08:00 | linkedin | CD-112 | Mobile first | geplant |
| 2026-12-29 10:30 | linkedin | CD-057 | Button nicht gefunden | offen |
| 2026-12-29 14:30 | linkedin | CD-W020 | Lindener Ratsstuben: Speisekarte | offen |
| 2026-12-29 16:15 | linkedin | CD-021 | Kanzlei/Praxis | offen |
| 2026-12-29 18:00 | linkedin | CD-048 | 3 Fragen an deinen Hoster | offen |
| 2026-12-30 08:00 | linkedin | CD-052 | Website und Profil im Einklang | offen |
| 2026-12-30 10:30 | linkedin | CD-W024 | Talia Boutique: Journal | offen |
| 2026-12-30 14:30 | linkedin | CD-108 | Strukturierte Daten | offen |
| 2026-12-30 16:15 | linkedin | CD-W029 | Memo BauT: Leistung Landschaftsbau | offen |
| 2026-12-30 18:00 | linkedin | CD-060 | Café: gut sichtbar auf der Karte | offen |
| 2026-12-31 10:00 | linkedin | CD-081 | Wer macht die Updates? | offen |
| 2026-12-31 15:00 | linkedin | CD-053 | Jede Seite führt zur Anfrage | offen |
| 2026-12-31 17:30 | linkedin | CD-W003 | Fliesenverlegung Tezgel: Fliesen-Konfigurator | offen |
| 2027-01-01 10:00 | linkedin | CD-109 | Zu große Fotos | offen |
| 2027-01-01 15:00 | linkedin | CD-061 | Branche Handwerk: Konfigurator | offen |
| 2027-01-01 17:30 | linkedin | CD-W006 | Rêve Pur: Preise und Zeiten | offen |
| 2027-01-02 10:00 | linkedin | CD-114 | Footer im neuen Jahr | offen |
| 2027-01-02 15:00 | linkedin | CD-082 | WordPress gepflegt weiterbetreiben | offen |
| 2027-01-02 17:30 | linkedin | CD-098 | FAQ für Kunden und KI | offen |
| 2027-01-03 10:00 | linkedin | CD-110 | Alt-Text erklärt | offen |
| 2027-01-03 15:00 | linkedin | CD-W009 | Bad & Energie: Bewerbung | offen |
| 2027-01-03 17:30 | linkedin | CD-062 | Branche Makler | offen |
| 2027-01-04 08:00 | linkedin | CD-083 | Backup zurückspielen | offen |
| 2027-01-04 10:30 | linkedin | CD-W012 | AKAN Dienstleistung: Referenzen (Vorher/Nachher) | offen |
| 2027-01-04 14:30 | linkedin | CD-099 | Anfahrt und Parken | offen |
| 2027-01-04 16:15 | linkedin | CD-111 | SEO und GEO | offen |
| 2027-01-04 18:00 | linkedin | CD-063 | Branche Reinigung | offen |
| 2027-01-05 08:00 | linkedin | CD-W015 | Batherm Haustechnik: Notdienst | offen |
| 2027-01-05 10:30 | linkedin | CD-084 | Erreichbarkeits-Monitoring | offen |
| 2027-01-05 14:30 | linkedin | CD-064 | Branche Kanzlei | offen |
| 2027-01-05 16:15 | linkedin | CD-085 | Spam übers Kontaktformular | offen |
| 2027-01-05 18:00 | linkedin | CD-W018 | Schlüssel Schmiede Wetzlar: Stadtteilseite Altstadt | offen |
| 2027-01-06 08:00 | linkedin | CD-103 | Dienstleister: Winterdienst | offen |
| 2027-01-06 10:30 | linkedin | CD-086 | Zwei-Faktor-Anmeldung | offen |
| 2027-01-06 14:30 | linkedin | CD-W021 | Lindener Ratsstuben: Tisch reservieren | offen |
| 2027-01-06 16:15 | linkedin | CD-104 | Praxis: gut lesbar für alle | offen |
| 2027-01-06 18:00 | linkedin | CD-087 | PHP 8.2 ausgelaufen | offen |
| 2027-01-07 08:00 | linkedin | CD-W030 | Memo BauT: Standort Aßlar-Werdorf | offen |
| 2027-01-07 10:30 | linkedin | CD-106 | Verein: neue Mitglieder im Januar | offen |
| 2026-12-15 17:45 | twitter | CD-K4 | Vor den Feiertagen | veroeffentlicht |
| 2026-12-15 20:15 | twitter | CD-105 | Pension: direkt buchen | veroeffentlicht |
| 2026-12-16 08:30 | twitter | CD-017 | Handwerk | veroeffentlicht |
| 2026-12-16 10:15 | twitter | CD-W001 | Fliesenverlegung Tezgel: Startseite | veroeffentlicht |
| 2026-12-16 13:30 | twitter | CD-044 | Server aktuell? | veroeffentlicht |
| 2026-12-16 15:15 | twitter | CD-025 | 3D begehbar | veroeffentlicht |
| 2026-12-16 17:45 | twitter | CD-067 | Core Web Vitals | veroeffentlicht |
| 2026-12-16 20:15 | twitter | CD-W004 | Rêve Pur: Startseite | veroeffentlicht |
| 2026-12-17 08:30 | twitter | CD-026 | Meme: Plugin-Update | veroeffentlicht |
| 2026-12-17 10:15 | twitter | CD-027 | Behind the Scenes | veroeffentlicht |
| 2026-12-17 13:30 | twitter | CD-W007 | Bad & Energie: Startseite | veroeffentlicht |
| 2026-12-17 15:15 | twitter | CD-054 | Kontaktformular kaputt? | veroeffentlicht |
| 2026-12-17 17:45 | twitter | CD-022 | Lokal | veroeffentlicht |
| 2026-12-17 20:15 | twitter | CD-023 | Vorher/Nachher (Konzept) | veroeffentlicht |
| 2026-12-18 08:30 | twitter | CD-W010 | AKAN Dienstleistung: Startseite | veroeffentlicht |
| 2026-12-18 10:15 | twitter | CD-K3 | 5 Website-Mythen | veroeffentlicht |
| 2026-12-18 13:30 | twitter | CD-070 | Zahlen: Mobile Performance | veroeffentlicht |
| 2026-12-18 15:15 | twitter | CD-W013 | Batherm Haustechnik: Startseite | veroeffentlicht |
| 2026-12-18 17:45 | twitter | CD-018 | Schlüsseldienst | veroeffentlicht |
| 2026-12-18 20:15 | twitter | CD-045 | Updates aufschieben | veroeffentlicht |
| 2026-12-19 08:30 | twitter | CD-W016 | Schlüssel Schmiede Wetzlar: Startseite | veroeffentlicht |
| 2026-12-19 10:15 | twitter | CD-049 | Headless CMS | veroeffentlicht |
| 2026-12-19 13:30 | twitter | CD-068 | PHP-Version ≠ WordPress-Version | veroeffentlicht |
| 2026-12-19 15:15 | twitter | CD-074 | Humor: kein Menü | veroeffentlicht |
| 2026-12-19 17:45 | twitter | CD-W019 | Lindener Ratsstuben: Startseite | veroeffentlicht |
| 2026-12-19 20:15 | twitter | CD-072 | Erst Skizze, dann Code | veroeffentlicht |
| 2026-12-20 08:30 | twitter | CD-055 | Auf dem Handy unlesbar? | veroeffentlicht |
| 2026-12-20 10:15 | twitter | CD-W022 | Talia Boutique: Startseite | veroeffentlicht |
| 2026-12-20 13:30 | twitter | CD-065 | Aus dem Lahntal | veroeffentlicht |
| 2026-12-20 15:15 | twitter | CD-058 | Vorher warten, nachher da | veroeffentlicht |
| 2026-12-20 17:45 | twitter | CD-W028 | Memo BauT: Startseite | veroeffentlicht |
| 2026-12-20 20:15 | twitter | CD-071 | Zahlen: Accessibility und SEO | veroeffentlicht |
| 2026-12-21 08:30 | twitter | CD-019 | Friseur | veroeffentlicht |
| 2026-12-21 10:15 | twitter | CD-W002 | Fliesenverlegung Tezgel: Termin vereinbaren | veroeffentlicht |
| 2026-12-21 13:30 | twitter | CD-046 | Backup vor jedem Update | veroeffentlicht |
| 2026-12-21 15:15 | twitter | CD-050 | Schnelle Shops | veroeffentlicht |
| 2026-12-21 17:45 | twitter | CD-069 | Was ist Next.js? | veroeffentlicht |
| 2026-12-21 20:15 | twitter | CD-W005 | Rêve Pur: Terminanfrage | veroeffentlicht |
| 2026-12-22 08:30 | twitter | CD-075 | Humor: statische Seiten | veroeffentlicht |
| 2026-12-22 10:15 | twitter | CD-073 | Montag, 8 Uhr | veroeffentlicht |
| 2026-12-22 13:30 | twitter | CD-056 | Website von 2015? | veroeffentlicht |
| 2026-12-22 15:15 | twitter | CD-W008 | Bad & Energie: Wärmepumpen-Jobs | veroeffentlicht |
| 2026-12-22 17:45 | twitter | CD-066 | Einzugsgebiet | veroeffentlicht |
| 2026-12-22 20:15 | twitter | CD-059 | 30 Plugins zu 0 | veroeffentlicht |
| 2026-12-23 08:30 | twitter | CD-W011 | AKAN Dienstleistung: Leistungen | veroeffentlicht |
| 2026-12-23 10:15 | twitter | CD-K5 | Was der Website-Check prüft | veroeffentlicht |
| 2026-12-23 13:30 | twitter | CD-020 | Boutique | veroeffentlicht |
| 2026-12-23 15:15 | twitter | CD-047 | Notfall: Ruhe bewahren | veroeffentlicht |
| 2026-12-23 17:45 | twitter | CD-W014 | Batherm Haustechnik: Kostenlose Erstberatung | veroeffentlicht |
| 2026-12-23 20:15 | twitter | CD-051 | Lokal gefunden werden | veroeffentlicht |
| 2026-12-24 08:30 | twitter | CD-113 | Weihnachtsgruß aus Wetzlar | veroeffentlicht |
| 2026-12-24 10:15 | twitter | CD-107 | Wem gehört deine Domain? | veroeffentlicht |
| 2026-12-24 13:30 | twitter | CD-W017 | Schlüssel Schmiede Wetzlar: Notdienst | veroeffentlicht |
| 2026-12-24 15:15 | twitter | CD-076 | Humor: PHP 8.2 nach Silvester | veroeffentlicht |
| 2026-12-24 17:45 | twitter | CD-112 | Mobile first | veroeffentlicht |
| 2026-12-24 20:15 | twitter | CD-057 | Button nicht gefunden | veroeffentlicht |
| 2026-12-25 08:30 | twitter | CD-W020 | Lindener Ratsstuben: Speisekarte | veroeffentlicht |
| 2026-12-25 10:15 | twitter | CD-021 | Kanzlei/Praxis | veroeffentlicht |
| 2026-12-25 13:30 | twitter | CD-048 | 3 Fragen an deinen Hoster | veroeffentlicht |
| 2026-12-25 15:15 | twitter | CD-052 | Website und Profil im Einklang | veroeffentlicht |
| 2026-12-25 17:45 | twitter | CD-W024 | Talia Boutique: Journal | veroeffentlicht |
| 2026-12-25 20:15 | twitter | CD-108 | Strukturierte Daten | veroeffentlicht |
| 2026-12-26 08:30 | twitter | CD-W029 | Memo BauT: Leistung Landschaftsbau | veroeffentlicht |
| 2026-12-26 10:15 | twitter | CD-060 | Café: gut sichtbar auf der Karte | veroeffentlicht |
| 2026-12-26 13:30 | twitter | CD-081 | Wer macht die Updates? | veroeffentlicht |
| 2026-12-26 15:15 | twitter | CD-053 | Jede Seite führt zur Anfrage | veroeffentlicht |
| 2026-12-26 17:45 | twitter | CD-W003 | Fliesenverlegung Tezgel: Fliesen-Konfigurator | veroeffentlicht |
| 2026-12-26 20:15 | twitter | CD-109 | Zu große Fotos | veroeffentlicht |
| 2026-12-27 08:30 | twitter | CD-061 | Branche Handwerk: Konfigurator | veroeffentlicht |
| 2026-12-27 10:15 | twitter | CD-W006 | Rêve Pur: Preise und Zeiten | veroeffentlicht |
| 2026-12-27 13:30 | twitter | CD-082 | WordPress gepflegt weiterbetreiben | veroeffentlicht |
| 2026-12-27 15:15 | twitter | CD-098 | FAQ für Kunden und KI | veroeffentlicht |
| 2026-12-27 17:45 | twitter | CD-110 | Alt-Text erklärt | veroeffentlicht |
| 2026-12-27 20:15 | twitter | CD-W009 | Bad & Energie: Bewerbung | veroeffentlicht |
| 2026-12-28 08:30 | twitter | CD-062 | Branche Makler | geplant |
| 2026-12-28 10:15 | twitter | CD-083 | Backup zurückspielen | geplant |
| 2026-12-28 13:30 | twitter | CD-W012 | AKAN Dienstleistung: Referenzen (Vorher/Nachher) | geplant |
| 2026-12-28 15:15 | twitter | CD-099 | Anfahrt und Parken | geplant |
| 2026-12-28 17:45 | twitter | CD-111 | SEO und GEO | geplant |
| 2026-12-28 20:15 | twitter | CD-063 | Branche Reinigung | geplant |
| 2026-12-29 08:30 | twitter | CD-W015 | Batherm Haustechnik: Notdienst | geplant |
| 2026-12-29 10:15 | twitter | CD-084 | Erreichbarkeits-Monitoring | offen |
| 2026-12-29 13:30 | twitter | CD-064 | Branche Kanzlei | offen |
| 2026-12-29 15:15 | twitter | CD-085 | Spam übers Kontaktformular | offen |
| 2026-12-29 17:45 | twitter | CD-W018 | Schlüssel Schmiede Wetzlar: Stadtteilseite Altstadt | offen |
| 2026-12-29 20:15 | twitter | CD-103 | Dienstleister: Winterdienst | offen |
| 2026-12-30 08:30 | twitter | CD-086 | Zwei-Faktor-Anmeldung | offen |
| 2026-12-30 10:15 | twitter | CD-W021 | Lindener Ratsstuben: Tisch reservieren | offen |
| 2026-12-30 13:30 | twitter | CD-104 | Praxis: gut lesbar für alle | offen |
| 2026-12-30 15:15 | twitter | CD-W030 | Memo BauT: Standort Aßlar-Werdorf | offen |
| 2026-12-30 17:45 | twitter | CD-106 | Verein: neue Mitglieder im Januar | offen |
| 2027-01-01 08:30 | twitter | CD-087 | PHP 8.2 ausgelaufen | offen |
| 2027-01-02 08:30 | twitter | CD-114 | Footer im neuen Jahr | offen |
| 2026-12-15 21:30 | tiktok | CD-K4 | Vor den Feiertagen | veroeffentlicht |
| 2026-12-16 08:15 | tiktok | CD-067 | Core Web Vitals | veroeffentlicht |
| 2026-12-16 12:30 | tiktok | CD-W001 | Fliesenverlegung Tezgel: Startseite | veroeffentlicht |
| 2026-12-16 16:30 | tiktok | CD-028 | Story: Website-Check | veroeffentlicht |
| 2026-12-16 21:30 | tiktok | CD-022 | Lokal | veroeffentlicht |
| 2026-12-17 08:15 | tiktok | CD-W004 | Rêve Pur: Startseite | veroeffentlicht |
| 2026-12-17 12:30 | tiktok | CD-K3 | 5 Website-Mythen | veroeffentlicht |
| 2026-12-17 16:30 | tiktok | CD-W007 | Bad & Energie: Startseite | veroeffentlicht |
| 2026-12-17 21:30 | tiktok | CD-070 | Zahlen: Mobile Performance | veroeffentlicht |
| 2026-12-18 08:15 | tiktok | CD-077 | Story: PHP-Update | veroeffentlicht |
| 2026-12-18 12:30 | tiktok | CD-W010 | AKAN Dienstleistung: Startseite | veroeffentlicht |
| 2026-12-18 16:30 | tiktok | CD-018 | Schlüsseldienst | veroeffentlicht |
| 2026-12-18 21:30 | tiktok | CD-078 | Story: PHP-Version (Umfrage) | veroeffentlicht |
| 2026-12-19 09:00 | tiktok | CD-W013 | Batherm Haustechnik: Startseite | veroeffentlicht |
| 2026-12-19 17:30 | tiktok | CD-W016 | Schlüssel Schmiede Wetzlar: Startseite | veroeffentlicht |
| 2026-12-20 20:30 | tiktok | CD-W019 | Lindener Ratsstuben: Startseite | veroeffentlicht |
| 2026-12-21 16:30 | tiktok | CD-W022 | Talia Boutique: Startseite | veroeffentlicht |
| 2026-12-23 08:15 | tiktok | CD-071 | Zahlen: Accessibility und SEO | veroeffentlicht |
| 2026-12-23 12:30 | tiktok | CD-079 | Story: Wie schnell? | veroeffentlicht |
| 2026-12-23 16:30 | tiktok | CD-019 | Friseur | veroeffentlicht |
| 2026-12-23 21:30 | tiktok | CD-K5 | Was der Website-Check prüft | veroeffentlicht |
| 2026-12-24 09:00 | tiktok | CD-113 | Weihnachtsgruß aus Wetzlar | veroeffentlicht |
| 2026-12-24 14:30 | tiktok | CD-020 | Boutique | veroeffentlicht |
| 2026-12-24 17:30 | tiktok | CD-080 | Story: ChatGPT-Frage (Umfrage) | veroeffentlicht |
| 2026-12-24 20:30 | tiktok | CD-107 | Wem gehört deine Domain? | veroeffentlicht |
| 2026-12-25 09:00 | tiktok | CD-W028 | Memo BauT: Startseite | veroeffentlicht |
| 2026-12-25 14:30 | tiktok | CD-076 | Humor: PHP 8.2 nach Silvester | veroeffentlicht |
| 2026-12-25 17:30 | tiktok | CD-W002 | Fliesenverlegung Tezgel: Termin vereinbaren | veroeffentlicht |
| 2026-12-25 20:30 | tiktok | CD-116 | Story: Umfrage Backup | veroeffentlicht |
| 2026-12-26 09:00 | tiktok | CD-021 | Kanzlei/Praxis | veroeffentlicht |
| 2026-12-26 14:30 | tiktok | CD-048 | 3 Fragen an deinen Hoster | veroeffentlicht |
| 2026-12-26 17:30 | tiktok | CD-W005 | Rêve Pur: Terminanfrage | veroeffentlicht |
| 2026-12-26 20:30 | tiktok | CD-108 | Strukturierte Daten | veroeffentlicht |
| 2026-12-27 14:30 | tiktok | CD-W008 | Bad & Energie: Wärmepumpen-Jobs | veroeffentlicht |
| 2026-12-27 17:30 | tiktok | CD-W011 | AKAN Dienstleistung: Leistungen | veroeffentlicht |
| 2026-12-27 20:30 | tiktok | CD-081 | Wer macht die Updates? | veroeffentlicht |
| 2026-12-28 08:15 | tiktok | CD-123 | Story: PHP 8.2 Support-Ende | geplant |
| 2026-12-28 12:30 | tiktok | CD-117 | Story: In KI-Antworten genannt? | geplant |
| 2026-12-28 16:30 | tiktok | CD-118 | Story: Umfrage Branche | geplant |
| 2026-12-28 21:30 | tiktok | CD-053 | Jede Seite führt zur Anfrage | geplant |
| 2026-12-29 08:15 | tiktok | CD-W014 | Batherm Haustechnik: Kostenlose Erstberatung | geplant |
| 2026-12-29 12:30 | tiktok | CD-109 | Zu große Fotos | offen |
| 2026-12-29 16:30 | tiktok | CD-W017 | Schlüssel Schmiede Wetzlar: Notdienst | offen |
| 2026-12-29 21:30 | tiktok | CD-120 | Story: Website-Vorsatz fürs neue Jahr | offen |
| 2026-12-30 08:15 | tiktok | CD-082 | WordPress gepflegt weiterbetreiben | offen |
| 2026-12-30 12:30 | tiktok | CD-W020 | Lindener Ratsstuben: Speisekarte | offen |
| 2026-12-30 16:30 | tiktok | CD-098 | FAQ für Kunden und KI | offen |
| 2026-12-30 21:30 | tiktok | CD-110 | Alt-Text erklärt | offen |
| 2026-12-31 09:00 | tiktok | CD-122 | Story: Kostenloser Website-Check (Haupt-CTA) | offen |
| 2026-12-31 14:30 | tiktok | CD-W024 | Talia Boutique: Journal | offen |
| 2026-12-31 17:30 | tiktok | CD-062 | Branche Makler | offen |
| 2026-12-31 20:30 | tiktok | CD-W029 | Memo BauT: Leistung Landschaftsbau | offen |
| 2027-01-01 09:00 | tiktok | CD-083 | Backup zurückspielen | offen |
| 2027-01-01 14:30 | tiktok | CD-099 | Anfahrt und Parken | offen |
| 2027-01-01 17:30 | tiktok | CD-W003 | Fliesenverlegung Tezgel: Fliesen-Konfigurator | offen |
| 2027-01-01 20:30 | tiktok | CD-111 | SEO und GEO | offen |
| 2027-01-02 09:00 | tiktok | CD-114 | Footer im neuen Jahr | offen |
| 2027-01-02 14:30 | tiktok | CD-W006 | Rêve Pur: Preise und Zeiten | offen |
| 2027-01-02 17:30 | tiktok | CD-063 | Branche Reinigung | offen |
| 2027-01-02 20:30 | tiktok | CD-124 | Story: Migration WordPress → Next.js | offen |
| 2027-01-03 09:00 | tiktok | CD-W009 | Bad & Energie: Bewerbung | offen |
| 2027-01-03 14:30 | tiktok | CD-084 | Erreichbarkeits-Monitoring | offen |
| 2027-01-03 17:30 | tiktok | CD-064 | Branche Kanzlei | offen |
| 2027-01-03 20:30 | tiktok | CD-W012 | AKAN Dienstleistung: Referenzen (Vorher/Nachher) | offen |
| 2027-01-04 08:15 | tiktok | CD-125 | Story: Festpreis | offen |
| 2027-01-04 12:30 | tiktok | CD-085 | Spam übers Kontaktformular | offen |
| 2027-01-04 16:30 | tiktok | CD-W015 | Batherm Haustechnik: Notdienst | offen |
| 2027-01-04 21:30 | tiktok | CD-103 | Dienstleister: Winterdienst | offen |
| 2027-01-05 08:15 | tiktok | CD-126 | Story: Ein Ansprechpartner | offen |
| 2027-01-05 12:30 | tiktok | CD-086 | Zwei-Faktor-Anmeldung | offen |
| 2027-01-05 16:30 | tiktok | CD-W018 | Schlüssel Schmiede Wetzlar: Stadtteilseite Altstadt | offen |
| 2027-01-05 21:30 | tiktok | CD-104 | Praxis: gut lesbar für alle | offen |
| 2027-01-06 08:15 | tiktok | CD-W021 | Lindener Ratsstuben: Tisch reservieren | offen |
| 2027-01-06 12:30 | tiktok | CD-087 | PHP 8.2 ausgelaufen | offen |
| 2027-01-06 16:30 | tiktok | CD-127 | Story: Gastro | offen |
| 2027-01-06 21:30 | tiktok | CD-W030 | Memo BauT: Standort Aßlar-Werdorf | offen |
| 2027-01-07 08:15 | tiktok | CD-106 | Verein: neue Mitglieder im Januar | offen |
