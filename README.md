# CI Platform

Dieses Repository enthält zentral verwaltete
**wiederverwendbare GitHub Actions Workflows** und **Composite Actions** für mehrere Projekte.

Die zentralen Dateitypen sind YAML für Workflows und Composite Actions sowie Markdown für Dokumentation;
Shell kommt nur in unterstützenden Skripten zum Einsatz.

![logo](./assets/logo-claim.png)


Ziel ist es, wiederkehrende CI/CD-Aufgaben nicht in jedem einzelnen Repository doppelt zu pflegen,
sondern sie zentral bereitzustellen und über `workflow_call` einzubinden.

Die Workflows in diesem Repository stellen eine gemeinsame CI/CD-Basis für mehrere Projekte bereit
und werden versioniert veröffentlicht.

Die verbindliche Soll-Spezifikation für Architektur, Naming und Verbrauch liegt in
[docs/ci-platform.md](docs/ci-platform.md).

---

# Architektur-Schichten

```text
Basis-Set (quality + security)
    ↓ optional
Pipeline-Bausteine (build, test, release, docker)
    ↓
Consumer-Repositories
```

## Basis-Set

Das Basis-Set bildet den Standard-Startpunkt für Consumer-Repositories und enthält die
gemeinsamen Quality- und Security-Checks:

- Link- und Markdown-Prüfungen
- YAML- und Lint-Validierung
- Secret Scanning
- Dependency Review
- CodeQL

## Pipeline-Bausteine

Optionale Erweiterungen für projektspezifische Anforderungen:

- Build und Test
- Release-Prozesse
- Docker Build & Publish
- Weitere projektbezogene Pipelines

---

# Vorteile

- ✅ Zentrale Pflege von CI/CD-Standards
- ✅ Einheitliche Workflows über mehrere Repositories hinweg
- ✅ Weniger Duplikation
- ✅ Einfachere Updates und Fehlerbehebungen
- ✅ Wiederverwendbar für private und öffentliche Projekte
- ✅ Klare Trennung zwischen Workflow-Definition und Implementierung
- ✅ Versionierbare CI/CD-Komponenten

---

# Architektur und Wiki

[Soll-Zielbild](docs/ci-platform.md) | [Ist-Architektur und Release-Wissen](https://github.com/clavicarius/ci-platform/wiki/Home)

---

# Workflow Layer

Der Ordner:

```bash
.github/workflows/
```

enthält ausschließlich vollständige GitHub Actions Workflows.

Diese Dateien sind die öffentlichen Einstiegspunkte für andere Repositorys.

Beispiele:

```bash
.github/workflows/

quality-link-check.yml
security-codeql.yml
release-validate-tags.yml
release-validate-branch.yml
release-github.yml
```

Ein Workflow kann von anderen Repositorys eingebunden werden:

```yaml
jobs:
  link-check:
    uses: clavicarius/ci-platform/.github/workflows/quality-link-check.yml@v1
```

[Details](docs/workflows/README.md)

---

# Composite Actions

Wiederverwendbare Einzelschritte werden als Composite Actions gekapselt.

Ablage:

```bash
actions/<action-name>/action.yml
```

Beispiele:

```bash
actions/

quality-link-check/
quality-markdown/
release-validate-tags/
```

Composite Actions enthalten wiederverwendbare Implementierungsdetails, während Workflows die Orchestrierung übernehmen.

Beispiel:

```yaml
- name: Check links
  uses: clavicarius/ci-platform/actions/quality-link-check@v1
```

---

# Consumer-Integration

Consumer-Repositories binden die Plattform über einzelne `workflow_call`-Workflows ein.
Ein veröffentlichter, aufrufbarer Basis-Set-Bundle-Workflow ist derzeit nicht verfügbar;
Consumer können mehrere Einzelworkflows in einem eigenen Workflow kombinieren. Die Reusable
Workflows laufen dabei im Kontext des aufrufenden Repositorys.

```yaml
jobs:
  link-check:
    uses: clavicarius/ci-platform/.github/workflows/quality-link-check.yml@v1
```

Kopierbare Integrationen für Node.js, Java, Docker und Monorepos finden sich in
[`examples/`](examples/). Das Monorepo-Beispiel zeigt die Kombination mehrerer Quality-
und Security-Workflows als Consumer-eigenes Bundle.

Wichtige Regeln:

- Das Consumer-Repository wird geprüft, nicht `ci-platform`
- Permissions und Secrets werden im Consumer-Repository konfiguriert
- Secrets werden nicht aus dem Plattform-Repository übernommen
- Workflows müssen als `workflow_call` publizierte API definiert sein

---

# Verwendung

Workflows aus diesem Repository können als **Reusable Workflows** eingebunden werden.

Beispiel:

```yaml
name: Link Check

on:
  workflow_dispatch:
  schedule:
    - cron: "11 11 * * 0"

jobs:
  link-check:
    uses: clavicarius/ci-platform/.github/workflows/quality-link-check.yml@v1
```

Der Workflow wird dabei im Kontext des aufrufenden Repositorys ausgeführt.

Das bedeutet:

- Das Repository mit dem Aufruf wird geprüft.
- Issues werden im aufrufenden Repository erstellt.
- Berechtigungen stammen vom aufrufenden Repository.
- Secrets müssen im aufrufenden Repository konfiguriert werden.

---

# Verfügbare Workflows

[Details](docs/workflows/README.md)

## GitHub Release

Datei:

```bash
.github/workflows/release-github.yml
```

Erzeugt ein GitHub Release für einen bestehenden Tag, generiert automatisch Release Notes
und kann Artefakte aus dem aufrufenden Workflow an das Release anhängen.

Weitere Details: `docs/workflows/release-github.md`

# Namenskonventionen

## Workflows (Naming conventions)

Workflow-Dateien verwenden folgende Struktur:

```bash
<bereich>-<funktion>.yml
```

Beispiele:

```bash
quality-link-check.yml
security-codeql.yml
release-validate-tags.yml
release-github.yml
```

Verfügbare Bereiche:

| Bereich | Beschreibung |
|---|---|
| quality | Qualitätssicherung, Tests, Linting |
| security | Sicherheitsprüfungen |
| build | Build-Prozesse |
| release | Veröffentlichungen |
| maintenance | Wartungsaufgaben |

---

## Composite Actions (Naming conventions)

Composite Actions verwenden:

```bash
<category>-<purpose>
```

Beispiele:

```bash
quality-link-check
quality-markdown
release-validate-tags
release-validate-branch
```

---

# Versionierung

Für produktive Projekte sollte nicht direkt ein Branch verwendet werden.

Nicht empfohlen:

```yaml
uses: clavicarius/ci-platform/.github/workflows/quality-link-check.yml@main
```

Empfohlen:

```yaml
uses: clavicarius/ci-platform/.github/workflows/quality-link-check.yml@v1
```

`@v1` ist ein **Floating Major Alias**: er zeigt stets auf das neueste kompatible
Release innerhalb der Major-Linie `v1.x.x`. Consumer erhalten Bugfixes und neue
Features (Minor/Patch) automatisch — ohne die Referenz im Workflow ändern zu müssen.

Versionen folgen [Semantic Versioning](https://semver.org/):

```
vMAJOR.MINOR.PATCH  →  z. B. v1.2.3
```

Das gleiche Prinzip gilt für Composite Actions:

```yaml
- uses: clavicarius/ci-platform/actions/quality-link-check@v1
```

Releases werden mit [Changesets](https://github.com/changesets/changesets) gesteuert:

1. Änderungen an Workflows, Actions oder von Actions verwendeten Skripten enthalten einen Changeset mit
   `patch`, `minor` oder `major`. Docs-/Wiki-Änderungen benötigen keinen Changeset.
2. Ein Merge nach `main` ohne Changeset erzeugt weder einen neuen Release-Tag noch
   verschiebt er `@v1`.
3. Changesets öffnet bzw. aktualisiert `chore: version packages`. Dieser PR aktualisiert
   `package.json` und `CHANGELOG.md`.
4. Nach dem Merge des Version-PRs veröffentlicht CI `vX.Y.Z`, bewegt den passenden
   Major-Alias `vN` und erstellt das GitHub Release aus demselben Changelog-Eintrag.

Das private Root-Package ist nur Versionsanker; es wird nicht zu npm oder GitHub Packages
veröffentlicht. Tags haben ausschließlich die Form `vX.Y.Z` und `vN`; Tags wie
`ci-platform@1.2.3` werden nicht erzeugt.

## Verbindliche SemVer-Policy

- **patch:** Bugfix ohne Änderung des Consumer-Vertrags (Inputs, Outputs, Defaults,
  Permissions oder Workflow-Pfade).
- **minor:** neuer optionaler Input, Workflow/Action oder optionales Output bei
  unverändert kompatiblem Vertrag und Default-Verhalten.
- **major:** Breaking Change am Workflow-/Action-Vertrag; Veröffentlichung auf einer
  neuen Major-Linie (`v2`), ohne den bisherigen Alias (`v1`) zu verschieben.

Breaking Changes werden ausschließlich in neuen Major-Versionen eingeführt.
Consumer mit `@v1` sind von Breaking Changes in `v2` oder später nicht betroffen.

Vorteile:

- Reproduzierbare Builds
- Kompatible Updates automatisch erhalten
- Breaking Changes nur durch bewussten Wechsel auf `@v2`

---

# Berechtigungen

Reusable Workflows benötigen explizite Berechtigungen.

Beispiel:

```yaml
permissions:
  contents: read
  issues: write
```

Die Berechtigungen werden im aufrufenden Repository vergeben.

Beispiel:

```yaml
name: Link Check

on:
  workflow_dispatch:

permissions:
  contents: read
  issues: write

jobs:
  check:
    uses: clavicarius/ci-platform/.github/workflows/quality-link-check.yml@v1
```

---

# Secrets

Falls ein Workflow Secrets benötigt, müssen diese im jeweiligen Ziel-Repository hinterlegt werden:

```bash
Repository
└── Settings
    └── Secrets and variables
        └── Actions
```

Secrets werden nicht automatisch aus dem Workflow-Repository übernommen.

---

# Entwicklung neuer Workflows

Neue Workflows müssen:

1. Eine klar definierte Aufgabe erfüllen
2. Über `workflow_call` aufrufbar sein
3. Keine projektspezifischen Annahmen enthalten
4. Dokumentiert werden
5. Versioniert veröffentlicht werden

Vor Erstellung eines neuen Workflows prüfen:

- Gibt es bereits einen passenden Workflow?
- Kann die Funktion als Composite Action umgesetzt werden?
- Ist die Lösung für mehrere Projekte nutzbar?

---

# Entwicklungsprozess

Änderungen erfolgen grundsätzlich über Pull Requests.

Für repository-interne Pull Requests auf `main` und `develop` gilt für den
Quell-Branch die Konvention `<prefix>/<name>` mit den Präfixen
`feature`, `enhancement`, `bugfix`, `hotfix`, `release`, `chore` und
`copilot`.

Der Branch-Typ `copilot` ist für von Agenten erzeugte Pull Requests vorgesehen.

Ablauf:

```bash
Feature Branch
      |
      v
Pull Request
      |
      v
Review
      |
      v
Merge
      |
      v
Release Tag
```

## Lokale Qualitätsprüfungen (Git Hooks)

Vor `commit` und `push` können dieselben Prüfungen wie im PR-Gate lokal laufen
(markdownlint für `docs/**/*.md`, yamllint für `.github/workflows`).

Einmalig installieren:

```bash
./scripts/install-git-hooks.sh
```

Manuell ausführen:

```bash
./scripts/run-local-quality-checks.sh --staged
./scripts/run-local-quality-checks.sh origin/main..HEAD
```

Einmal überspringen: `SKIP_QUALITY_HOOKS=1 git commit` bzw. `git push`

---

# Aktualisierung bestehender Workflows

Änderungen werden zentral entwickelt:

```bash
Workflow Repository
        |
        v
Neue Version erstellen
        |
        v
Tag veröffentlichen
        |
        v
Projekte aktualisieren
```

Beispiel:

Alt:

```yaml
uses: clavicarius/ci-platform/.github/workflows/quality-link-check.yml@v1
```

Neu:

```yaml
uses: clavicarius/ci-platform/.github/workflows/quality-link-check.yml@v2
```

---

# Sicherheitsrichtlinien

Alle Workflows sollen:

- minimale Berechtigungen verwenden
- Secrets niemals im Repository speichern
- Drittanbieter-Actions möglichst versioniert einbinden
- unnötige Schreibrechte vermeiden

Beispiel:

Gut:

```yaml
uses: actions/checkout@v4
```

Noch sicherer:

```yaml
uses: actions/checkout@<commit-sha>
```

---

# AI-Agenten und Automatisierung

Dieses Repository enthält zusätzlich eine Datei:

```bash
AGENTS.md
```

Diese beschreibt verbindliche Regeln für AI-Agenten und Coding-Assistenten.

AI-Tools müssen insbesondere beachten:

- Workflow-Dateien niemals in Unterordner von `.github/workflows` verschieben
- bestehende Architektur einhalten
- Composite Actions bevorzugen
- keine projektspezifische Logik hinzufügen
- Dokumentation aktualisieren

---

# Lizenz

Dieses Repository enthält wiederverwendbare Automatisierungen für GitHub Actions.

Die Nutzung und Weitergabe erfolgt gemäß der im Repository hinterlegten Lizenz.

---

# Wartung

Verantwortlich für dieses Repository:

**clavicarius** (https://github.com/clavicarius/ci-platform/)

Bei Fehlern oder Verbesserungsvorschlägen bitte ein Issue erstellen.
