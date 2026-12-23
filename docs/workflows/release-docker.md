# Docker Release

> Veröffentlichte Dokumentation: [GitHub Wiki](https://github.com/clavicarius/ci-platform/wiki/workflow-release-docker)

Datei: `.github/workflows/release-docker.yml`

Der wiederverwendbare Workflow baut ein Docker-Image aus einem vorhandenen
Git-Versionstag und veröffentlicht es unter demselben Tag in GitHub Container
Registry (GHCR). Die Composite Action `release-docker` kapselt Validierung,
Checkout, Build mit Docker Buildx und Veröffentlichung.

## Inputs und Outputs

| Input | Typ | Erforderlich | Standard | Beschreibung |
|---|---|---|---|---|
| `tag` | string | ja | — | Vorhandener Git-Tag, z. B. `v1.4.0` oder `v1.4.0-rc.1`. |
| `image` | string | nein | `ghcr.io/<owner>/<repository>` | Kleingeschriebener GHCR-Imagename ohne Tag. |
| `context` | string | nein | `.` | Build-Kontext im ausgecheckten Repository. |
| `dockerfile` | string | nein | `./Dockerfile` | Pfad zum Dockerfile. |
| `platforms` | string | nein | `linux/amd64` | Kommagetrennte Build-Plattformen. |

Die Outputs `image` und `digest` enthalten die vollständige Image-Referenz und
den Digest des veröffentlichten Images. Git-Tags mit Build-Metadaten (`+`) sind
keine gültigen Docker-Tags und werden abgelehnt. Es werden weder `latest` noch
Major-Aliase automatisch aktualisiert.

## Integration

Der aufrufende Workflow definiert den Trigger und übergibt den Git-Tag.
`release-github` ergänzt nach erfolgreichem Image-Push automatisch generierte
Release Notes um den vorhandenen Changelog-Eintrag. Der Tag und der nicht leere
Eintrag in `CHANGELOG.md` müssen vor dem Push existieren; dieser Workflow erzeugt
weder Git-Tags noch Changelog-Dateien.

```yaml
name: Release
on:
  push:
    tags:
      - 'v*.*.*'
permissions:
  contents: write
  packages: write
jobs:
  docker:
    permissions:
      contents: read
      packages: write
    uses: clavicarius/ci-platform/.github/workflows/release-docker.yml@v1
    with:
      tag: ${{ github.ref_name }}
  github:
    needs: docker
    permissions:
      contents: write
    uses: clavicarius/ci-platform/.github/workflows/release-github.yml@v1
    with:
      tag: ${{ github.ref_name }}
```

Ohne den GitHub-Release-Job genügt `contents: read`.
Der Token benötigt Schreibzugriff auf das GHCR-Paket; beim ersten Push kann eine
entsprechende Paketverknüpfung bzw. Berechtigung notwendig sein.

`git push origin v1.4.0` veröffentlicht beispielsweise
`ghcr.io/user/project:v1.4.0`. Ungültige Tags, nicht existierende Git-Tags,
fehlende Dockerfiles sowie Build-, Authentifizierungs- oder Push-Fehler lassen
den Job fehlschlagen. Bei mehreren Plattformen muss der Runner Builds für die
Zielarchitekturen unterstützen.
