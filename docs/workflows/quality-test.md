# Quality Test

Der wiederverwendbare Workflow `.github/workflows/quality-test.yml` führt Tests
mit PHPUnit, pytest, npm test oder dotnet test aus und lädt Testreports und
Coverage als Workflow-Artefakt hoch.

Die vollständige Consumer-API, Voraussetzungen und Beispiele stehen im
[GitHub Wiki — Quality Test](https://github.com/clavicarius/ci-platform/wiki/workflow-quality-test).

```yaml
permissions:
  contents: read

jobs:
  tests:
    uses: clavicarius/ci-platform/.github/workflows/quality-test.yml@v1
    with:
      framework: python
```

Das Python-Projekt benötigt eine `requirements.txt` mit pytest, pytest-cov und
den Projektabhängigkeiten. Der Workflow benötigt keine Secrets.
