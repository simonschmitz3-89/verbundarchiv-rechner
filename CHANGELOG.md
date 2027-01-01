# Änderungsprotokoll

## 1.0.3 – 1. Januar 2027

- Sicherheit: Formeln (eingebaute und selbst eingegebene) wertet jetzt ein eigener Formelrechner aus, der nur Zahlen, Rechenzeichen, Vergleiche, „wenn … dann … sonst“ (`? :`) und die Funktionen min, max, ceil, floor, round, abs, sqrt, fest kennt. Bisher wurden Formeln als Programmcode ausgeführt; eine präparierte Formel in einem importierten Stand hätte so beliebigen Code im Browser ausführen können. Ergebnisse unverändert (alle 41 Formeln mit 2.050 Zufallswerten gegen die alte Auswertung geprüft).
- Sicherheit: Sicherheitsrichtlinie (Content Security Policy) für alle Seiten; erlaubt nur die eingebetteten Skripte, eingebettete Stile und Schriften und die Versionsabfrage. Neu berechnen nach Skriptänderungen mit `python3 csp_einsetzen.py`.

## Website – 30. Dezember 2026

- Impressum und Datenschutzerklärung ergänzt, verlinkt von der Startseite und aus dem Rechner; Kontakt-E-Mail auf die private Adresse des Verfassers umgestellt (Rechenwerk unverändert, Version bleibt 1.0.2)

## 1.0.2 – 9. November 2026

- Versionsnummer und Stand oben unter dem Titel; Knopf „auf neue Version prüfen“ (fragt nur auf Klick `version.json` auf der Projektseite ab)

## 1.0.1 – 9. November 2026

- Diagramm „Kosten je Einwohner nach Verbundgröße“: der gerade eingestellte Verbund („dein Verbund“) ist deutlicher hervorgehoben (kräftige Linie, Raute, Legendeneintrag mit Einwohnerzahl)

## 1.0.0 – November 2026 (Tag der Archivberatung, 10.11.2026)

Erste öffentliche Fassung. Ersetzt den Excel-Rechner der Transferarbeit.

Korrekturen gegenüber der veröffentlichten Arbeit:
- Garderobenfläche im Foyer nicht mehr doppelt gezählt
- Aufschläge KG 200/500/600/700 auf den indexierten Wert der Bruttogebäudekosten
- Überformate nur einmal (im Planschrank)
- Bibliotheksfläche nach der Gleichung der E DIN 67700
- Personal-WCs 12,05 m²

Neu:
- Raumbuch mit Quellen zu jedem Flächenwert, 3D-Modell
- Rechenwerk: alle Kennwerte und Formeln einsehbar und änderbar, Export/Import
- Vergleich mit dem Verwahrungs- und Verwaltungsvertrag über 30 Jahre (Personalkostensätze LFF RLP 2026, Gemeinkostenzuschlag 20 %, Vertrag pauschal ca. 0,50 € je Einwohner, 2,5 % Steigerung p. a.)
