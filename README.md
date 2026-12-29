# <img src="assets/icon.png" width="80" height="80" align="middle" style="vertical-align: 5px;" alt=""> Meta-Preisvergleich

Mit dem Skill `meta-preisvergleich` können KI-Assistenten Produkte auf dem deutschen Markt suchen und Angebote mehrerer Preisvergleichsportale und Marktplätze vergleichen. Die Daten stammen aus der API von [Meta-Preisvergleich](https://meta-preisvergleich.de/).

**[Nutzungsbedingungen der API](API-TERMS.md)** – Die API darf ausschließlich zur Unterstützung individueller Kaufentscheidungen genutzt werden. Die Integration der Daten in andere Vergleichsdienste ist untersagt.

**[meta-preisvergleich.zip](https://github.com/meta-preisvergleich/meta-preisvergleich-skill/raw/refs/heads/main/meta-preisvergleich.zip) herunterladen** – Für Claude und ChatGPT kannst du die ZIP-Datei direkt hochladen. Lass sie dafür unverändert und gepackt.

[Zur Installation für dein KI-System](#installation-aus-github) · [Installation testen](#installation-testen)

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

## Installation aus GitHub

Wähle die Oberfläche, in der du den Skill verwenden möchtest. Für **aktuelle Preise** braucht der Assistent Zugriff auf `https://meta-preisvergleich.de/api/search.cgi`. Die Installation allein gewährt diesen Zugriff nicht.

| System | Installationsweg |
| --- | --- |
| [Claude](#claude) | Fertige ZIP-Datei hochladen |
| [ChatGPT](#chatgpt) | Fertige ZIP-Datei hochladen oder im Chat aus GitHub übernehmen |
| [Gemini](#gemini) | Ordner in Gemini-Apps importieren oder lokal mit Antigravity nutzen |
| [Grok](#grok) | Lokal in Grok Build installieren oder den Ablauf mit Grok Bot speichern |
| [Claude Code](#claude-code) | Repository in den persönlichen Skill-Ordner klonen |
| [Hermes Agent](#hermes-agent) | GitHub-Link zur `SKILL.md` direkt installieren |
| [Muse-Agent von Meta](#muse-agent-von-meta) | Anleitung im aktuellen Chat verwenden |

### Download für den manuellen Import

Lade [meta-preisvergleich.zip](https://github.com/meta-preisvergleich/meta-preisvergleich-skill/raw/refs/heads/main/meta-preisvergleich.zip) herunter. Das ZIP enthält im Ordner `meta-preisvergleich` die [Skill-Anleitung](SKILL.md), das [Suchskript](scripts/suche.py), das [Logo](assets/icon.png) und die [OpenAI-Konfiguration](agents/openai.yaml). Ob das Logo in der Skill-Auswahl erscheint, hängt von der jeweiligen Anwendung ab.

GitHubs **Code → Download ZIP** enthält das gesamte Repository und eignet sich nicht für den direkten Skill-Upload.

### Claude

1. Aktiviere in Claude die Codeausführung und Dateierstellung, sofern sie ausgeschaltet sind.
2. Lade [meta-preisvergleich.zip](https://github.com/meta-preisvergleich/meta-preisvergleich-skill/raw/refs/heads/main/meta-preisvergleich.zip) herunter, falls du die Datei noch nicht gespeichert hast.
3. Öffne [Plugins](https://claude.ai/plugins) → **Hinzufügen** → **Plugin hochladen** und wähle die ZIP-Datei direkt aus. In der älteren Oberfläche findest du den Upload unter **Anpassen → Skills → + → Skill erstellen → Skill hochladen**.
4. Prüfe, ob der Skill aktiviert ist. Wenn deine Organisation den Netzwerkzugriff einschränkt, muss sie die Domain für Live-Abfragen zulassen.

[Claude-Hilfe zum Upload](https://support.claude.com/de/articles/12512180-verwenden-sie-skills-in-claude) · [Aufbau des ZIP-Archivs](https://support.claude.com/de/articles/12512198-so-erstellen-sie-benutzerdefinierte-skills)

### ChatGPT

1. Lade [meta-preisvergleich.zip](https://github.com/meta-preisvergleich/meta-preisvergleich-skill/raw/refs/heads/main/meta-preisvergleich.zip) herunter.
2. Wenn dein Konto den Skill-Upload unterstützt, öffne **Plugins → Skills → Hinzufügen → Vom Computer hochladen** und wähle die ZIP-Datei direkt aus.
3. Sieh nach der Prüfung durch ChatGPT unter **Installiert** nach, ob `meta-preisvergleich` erscheint.

**Alternative mit GitHub-Zugriff** – Wähle **Hinzufügen → Im Chat erstellen** und sende diese Nachricht.

> Installiere den Skill `meta-preisvergleich` aus https://github.com/meta-preisvergleich/meta-preisvergleich-skill als persönlichen Skill. Übernimm vom Branch `main` die vier Dateien `SKILL.md`, `scripts/suche.py`, `assets/icon.png` und `agents/openai.yaml` unverändert mit ihrer Ordnerstruktur. Falls du eine Datei nicht lesen kannst, bitte mich um den Upload.

Prüfe den Vorschlag und bestätige die Installation.

Für **Codex auf deinem Rechner** gibt es auch die [Installation mit Git](#lokale-installation-mit-git). Sie gilt nur für lokale Sitzungen.

[OpenAI-Hilfe zu ChatGPT-Skills](https://help.openai.com/de-de/articles/20001066-skills-in-chatgpt) · [Lokale Skills in Codex](https://learn.chatgpt.com/docs/build-skills)

### Gemini

**Gemini-Apps** – Entpacke [meta-preisvergleich.zip](https://github.com/meta-preisvergleich/meta-preisvergleich-skill/raw/refs/heads/main/meta-preisvergleich.zip). Öffne **Skills → Erstellen → Hochladen** und wähle den Ordner `meta-preisvergleich`, in dem `SKILL.md` direkt liegt. Klicke auf **Öffnen → Hochladen**, prüfe die Vorschau und wähle **Erstellen**.

**Einschränkung bei Live-Preisen** – Gemini-Apps blockieren externe API-Aufrufe aus Skill-Skripten. Du kannst die [Beispielabfrage](https://meta-preisvergleich.de/api/search.cgi?q=eisb%C3%A4r+m%C3%BCtze&t=30) im Browser öffnen, die Antwort als Textdatei speichern und sie zur Auswertung anhängen. Für eigene Suchbegriffe ersetze den Wert von `q` in der URL.

**Lokal mit Gemini-Modellen** – Für Google Antigravity verwende die [Installation mit Git](#lokale-installation-mit-git). Wenn du noch die ältere Gemini CLI nutzt, kannst du dort direkt aus GitHub installieren.

```bash
gemini skills install https://github.com/meta-preisvergleich/meta-preisvergleich-skill
```

Bestätige die Quelle und prüfe in der Gemini CLI mit `/skills list`, ob der Skill erscheint.

[Google-Hilfe zum Import und zu Skriptlimits](https://support.google.com/gemini/answer/18977944?hl=de) · [Antigravity](https://antigravity.google/docs/skills/) · [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/)

### Grok

**Grok Build** – Verwende die [Installation mit Git](#lokale-installation-mit-git). Der dort angegebene Ordner gilt für das lokale Agents Window und die Terminaloberfläche. Prüfe im Terminal mit `/skills`, ob der Skill angezeigt wird.

**Grok Bot** – Führe zuerst die [Beispielanfrage mit der Skill-Anleitung](#vorlage-für-den-chat) aus. Wenn das Ergebnis stimmt, bitte den Bot anschließend, den Ablauf als privaten Skill namens `meta-preisvergleich` zu speichern. Damit speicherst du den erprobten Ablauf. Die Originaldateien werden dabei nicht automatisch übernommen. Im normalen Grok-Chat kannst du die Vorlage auch für eine einzelne Suche verwenden.

[Grok Build und Skill-Ordner](https://docs.grok.com/build/agents-window/skills) · [Skills in Grok Bot](https://docs.grok.com/grok-bot/skills-routines-and-automations)

### Claude Code

Führe diesen Befehl im Terminal des Rechners aus, auf dem Claude Code läuft. Dafür muss Git installiert sein.

```bash
git clone https://github.com/meta-preisvergleich/meta-preisvergleich-skill.git "$HOME/.claude/skills/meta-preisvergleich"
```

Öffne eine neue Claude-Code-Sitzung und gib `/meta-preisvergleich Eisbär Mütze` ein. Der Skill steht projektübergreifend zur Verfügung.

[Claude-Code-Dokumentation](https://code.claude.com/docs/en/skills)

### Hermes Agent

Führe im Terminal der Hermes-Installation die folgenden Befehle aus. Prüfe vor dem Bestätigen die Quelle und das Ergebnis der Sicherheitsprüfung.

```bash
hermes skills install https://raw.githubusercontent.com/meta-preisvergleich/meta-preisvergleich-skill/main/SKILL.md
hermes skills list
```

Aktuelle Hermes-Versionen laden auch das in `SKILL.md` verlinkte `scripts/suche.py`. In der Hermes-Chatoberfläche kannst du alternativ `/skills install https://raw.githubusercontent.com/meta-preisvergleich/meta-preisvergleich-skill/main/SKILL.md` senden. Starte danach eine neue Sitzung.

[Hermes-Anleitung zur Installation per URL](https://hermesagent.com/docs/guides/work-with-skills)

### Muse-Agent von Meta

Meta beschreibt für Muse eingebaute Skills. Ein dauerhafter Import eigener GitHub-Skills ist in der [Muse-Hilfe](https://www.meta.com/help/superintelligence/2797651547267109/) derzeit nicht dokumentiert. Nutze die folgende Vorlage für den aktuellen Chat. Falls Muse den Link nicht lesen kann, füge den Inhalt von [SKILL.md](SKILL.md) direkt in die Nachricht ein.

### Vorlage für den Chat

> Verwende für diese Unterhaltung die Anleitung unter https://raw.githubusercontent.com/meta-preisvergleich/meta-preisvergleich-skill/main/SKILL.md. Suche nach „Eisbär Mütze“ und vergleiche Neuware mit gebrauchten Angeboten inklusive Versand. Wenn du das Python-Skript nicht ausführen kannst, nutze den in der Anleitung beschriebenen HTTPS-Abruf. Falls du keine aktuellen API-Daten abrufen kannst, sage mir das und bitte mich um die gespeicherte API-Antwort.

### Lokale Installation mit Git

Für **Codex, Google Antigravity und Grok Build** genügt auf demselben Rechner ein gemeinsamer Klon. Führe den Befehl mit installiertem Git in Bash oder PowerShell aus. Alle lokalen Programme, die diesen persönlichen Skill-Ordner auslesen, können den Skill anschließend verwenden.

```bash
git clone https://github.com/meta-preisvergleich/meta-preisvergleich-skill.git "$HOME/.agents/skills/meta-preisvergleich"
```

Starte eine neue Sitzung. Für Aktualisierungen öffne den jeweiligen geklonten Ordner im Terminal und führe `git pull --ff-only` aus. Bei einem manuellen Upload lade die neue Version erneut herunter und aktualisiere den Skill in der jeweiligen App.

### Installation testen

> Nutze Meta-Preisvergleich für „Eisbär Mütze“. Wie viele Quellen haben geantwortet? Zeige mir das günstigste neue und, falls vorhanden, ein gebrauchtes Angebot mit Versandkosten und Händlerlink.

Prüfe, ob die Antwort die Zahl der Quellen und einen Link zum vollständigen Suchergebnis enthält. Bei unbekannten Versandkosten muss der Gesamtpreis offenbleiben. Wenn keine Verbindung zur API möglich ist, kannst du den [Skripttest](#technische-voraussetzungen) auf einem Rechner mit Internetzugriff ausführen.

## Technische Voraussetzungen

Der KI-Assistent benötigt HTTPS-Zugriff auf `meta-preisvergleich.de`. Das Suchskript im vollständigen Skill-Paket setzt Python 3 voraus. Alternativ kann der Assistent die API direkt per HTTPS oder über einen Browser abrufen.

Für einen Test im Verzeichnis des installierten Skills genügt dieser Aufruf mit einem freien Ausgabedateinamen.

```bash
python3 scripts/suche.py --query "Eisbär Mütze" --output treffer.json
```

Die JSON-Datei enthält die Angebote im Array `offers`. Eine [Beispielabfrage der API](https://meta-preisvergleich.de/api/search.cgi?q=eisb%C3%A4r+m%C3%BCtze&t=30) lässt sich auch direkt im Browser öffnen.

## Nutzungsbedingungen der Meta-Preisvergleich-API

Die Nutzung der Meta-Preisvergleich-API ist ausschließlich zur Unterstützung individueller Kaufentscheidungen und zur Vorbereitung des Kaufs von Produkten gestattet. Dies umfasst insbesondere die Produktsuche, Kaufberatung und den Vergleich von Angeboten durch Nutzer oder durch KI-Assistenten und KI-Agenten in deren Auftrag.

Die Nutzung der API oder der darüber bezogenen Daten zum Aufbau, Betrieb oder zur Erweiterung anderer Preisvergleichsdienste, Produktsuchmaschinen, Angebotsaggregatoren oder vergleichbarer Dienste ist untersagt.

Dies gilt auch für die mittelbare Nutzung der Daten sowie für deren automatisierte Erfassung, Speicherung, Aufbereitung oder Weitergabe zu diesen Zwecken.

Eine darüber hinausgehende Nutzung bedarf der vorherigen ausdrücklichen Zustimmung der MetaMind GmbH.

[Die Nutzungsbedingungen als eigenes Dokument lesen](API-TERMS.md)

## Datenschutz und Finanzierung

Der Skill übermittelt für die Produktsuche nur die Suchbegriffe an Meta-Preisvergleich. Persönliche Angaben gehören nicht in die Suchanfrage.

Durch Käufe über Links zu Händlern kann der Meta-Preisvergleich eine Provision erhalten, u.a. durch das eBay Partner Network und das AmazonPartnerNet

[Impressum](https://meta-preisvergleich.de/impressum.cgi)
