# Quality Test

Der wiederverwendbare Workflow `.github/workflows/quality-test.yml` führt Tests
eines Projekts mit PHPUnit, pytest, npm test oder dotnet test auf Ubuntu aus.
Er installiert die Abhängigkeiten und lädt Testergebnisse und Coverage als
Workflow-Artefakt hoch.

## Inputs

| Name | Typ | Erforderlich | Standard | Beschreibung |
|---|---|---|---|---|
| `framework` | string | ja | — | `php`, `python`, `javascript` (auch TypeScript) oder `dotnet`. |
| `runtime-version` | string | nein | siehe unten | Version der jeweiligen Laufzeit. |
| `working-directory` | string | nein | `.` | Projektverzeichnis relativ zum Repository-Root. |
| `artifact-name` | string | nein | `test-results` | Name des Artefakts; bei mehreren Aufrufen eindeutig wählen. |

Der Workflow benötigt `contents: read`, keine Secrets und definiert keine Outputs.
Die Testergebnisse stehen im GitHub Actions-Run als Artefakt zur Verfügung.

## Voraussetzungen und Verhalten

Alle Befehle laufen im `working-directory`. Das Projekt muss die jeweilige
Testkonfiguration und alle benötigten Abhängigkeiten bereitstellen:

| Framework | Standardversion | Installation | Tests und Reports |
|---|---|---|---|
| `php` | 8.3 | `composer install` | `vendor/bin/phpunit`, JUnit und Clover; PHPUnit und Coverage-Konfiguration im Projekt erforderlich. Xdebug wird aktiviert. |
| `python` | 3.12 | `pip install -r requirements.txt` | pytest mit JUnit und pytest-cov mit XML-Coverage; `requirements.txt` muss pytest, pytest-cov und Projektabhängigkeiten enthalten. |
| `javascript` | 24 | `npm ci` | `npm test`; `package-lock.json` oder `npm-shrinkwrap.json` erforderlich. Der Test-Script muss Reporter und Coverage selbst konfigurieren und beide unter `test-results/` schreiben. |
| `dotnet` | 8.0.x | `dotnet restore` | `dotnet test` mit TRX und XPlat Code Coverage; Testprojekte benötigen `coverlet.collector`. Das Arbeitsverzeichnis muss eine geeignete Solution oder ein Projekt enthalten. |

JUnit- und Coverage-XML liegen bei PHP und Python direkt unter `test-results/`.
Bei .NET liegen TRX und Cobertura-Coverage im Ergebnisverzeichnis bzw. dessen
Unterverzeichnissen. Das Projekt muss Coverage-Quellen passend konfigurieren,
damit aussagekräftige Coverage entsteht.

Nicht unterstützte Framework-Werte, Installations- oder Testfehler lassen den
Job fehlschlagen. Auch bei Fehlern wird versucht, vorhandene Dateien aus
`test-results/` hochzuladen; fehlen sie, erscheint eine Warnung. Abgebrochene
Runs laden keine Artefakte hoch. Testreports können sensible Daten enthalten
und sollten entsprechend konfiguriert werden.

## Integration

```yaml
name: Tests
on: [push, pull_request]

permissions:
  contents: read

jobs:
  python-tests:
    uses: clavicarius/ci-platform/.github/workflows/quality-test.yml@v1
    with:
      framework: python
      runtime-version: '3.12'
      working-directory: backend
      artifact-name: python-test-results
```

Für weitere Frameworks denselben Workflow mit dem jeweiligen `framework`-Wert
und einem eigenen `artifact-name` als separaten Job aufrufen.
