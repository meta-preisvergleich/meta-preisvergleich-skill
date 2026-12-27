# Meta-Preisvergleich

Mit dem Skill `meta-preisvergleich` können KI-Assistenten Produkte auf dem deutschen Markt suchen und Angebote mehrerer Preisvergleichsportale und Marktplätze vergleichen. Die Daten stammen aus der API von [Meta-Preisvergleich](https://meta-preisvergleich.de/).

## Beispielanfragen

> Ich suche eine Eisbär-Mütze für höchstens 35 € inklusive Versand. Welche Modelle kommen infrage?

> Vergleiche die Preise für den Sony WH-1000XM5 in Schwarz. Wie viel spare ich, wenn ich ihn gebraucht kaufe?

> Ich brauche einen Drucker für gelegentliche Schwarz-Weiß-Ausdrucke. Welche Geräte eignen sich dafür und was kosten sie?

## So funktioniert der Vergleich

Bei einem offenen Kaufwunsch klärt der Assistent zunächst, welche Eigenschaften wichtig sind. Wer bereits eine Produktart oder ein Modell nennt, kann direkt mit der Suche beginnen.

Der Skill wertet das gesamte Suchergebnis aus und nutzt die Relevanzbewertung des KI-Modells Jev von Meta-Preisvergleich. Die Antwort nennt die Anzahl der Angebote, die Spanne der Artikelpreise und die Zahl der Quellen, die geantwortet haben. Bei unvollständigen Ergebnissen weist der Assistent darauf hin.

- **Neu und gebraucht** – Gibt es passende Gebrauchtangebote, zeigt der Assistent mindestens eines davon, sofern die Anfrage Gebrauchtware zulässt. Er kennzeichnet generalüberholte Artikel und unklare Zustandsangaben gesondert.
- **Gesamtpreis** – Innerhalb jeder Gruppe stehen die günstigsten Angebote inklusive Versand zuerst. Bei unbekannten Versandkosten bleibt der Gesamtpreis offen.
- **Angebotsdetails** – Für jedes ausgewählte Angebot zeigt der Assistent die verfügbaren Angaben zu Verkäufer, Lieferbarkeit und Produkt sowie Links zum Händler und zum vollständigen Suchergebnis.

## Technische Voraussetzungen

Der KI-Assistent benötigt HTTPS-Zugriff auf `meta-preisvergleich.de`. Das Suchskript im vollständigen Skill-Paket setzt Python 3 voraus. Alternativ kann der Assistent die API direkt per HTTPS oder über einen Browser abrufen.

Für einen Test im Verzeichnis des installierten Skills genügt dieser Aufruf mit einem freien Ausgabedateinamen.

```bash
python3 scripts/suche.py --query "Eisbär Mütze" --output treffer.json
```

Die JSON-Datei enthält die Angebote im Array `offers`. Eine [Beispielabfrage der API](https://meta-preisvergleich.de/api/search.cgi?q=eisb%C3%A4r+m%C3%BCtze&t=30) lässt sich auch direkt im Browser öffnen.

## Datenschutz und Finanzierung

Der Skill übermittelt für die Produktsuche nur die Suchbegriffe an Meta-Preisvergleich. Persönliche Angaben gehören nicht in die Suchanfrage.

Durch Käufe über Links zu Händlern kann der Meta-Preisvergleich eine Provision erhalten, u.a. durch das eBay Partner Network und das AmazonPartnerNet
