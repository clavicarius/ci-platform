# Actions

Composite Actions der CI-Plattform. Die versionierten Seiten in diesem Wiki sind die
maßgebliche Dokumentation der Action-API. Alle aufgeführten Actions sind consumer-tauglich
und können in eigenen Workflows verwendet werden.

## Maintenance

| Action | Consumer-tauglich | Beschreibung |
|---|---|---|
| [maintenance-label-management](action-maintenance-label-management) | Ja | Synchronizes labels with a CSV configuration |

## Quality

| Action | Consumer-tauglich | Beschreibung |
|---|---|---|
| [quality-link-check](action-quality-link-check) | Ja | Checks links and manages a GitHub issue report |
| [quality-lint](action-quality-lint) | Ja | Runs PHP, JS, Python, YAML and Markdown linters |
| [quality-markdown](action-quality-markdown) | Ja | Checks Markdown with markdownlint and Lychee |
| [quality-yaml](action-quality-yaml) | Ja | Validates YAML with yamllint |

## Security

| Action | Consumer-tauglich | Beschreibung |
|---|---|---|
| [security-dependency-review](action-security-dependency-review) | Ja | Reviews pull request dependencies for known vulnerabilities |
| [security-secret-scan](action-security-secret-scan) | Ja | Scans for secrets with Gitleaks and GitHub Secret Scanning |

## Release

| Action | Consumer-tauglich | Beschreibung |
|---|---|---|
| [release-docker](#release-docker) | Ja | Builds and publishes a version-tagged image to GHCR |
| [release-semver-versioning](action-release-semver-versioning) | Ja | Computes the next v<major>.<minor>.<patch> tag. |
| [release-simple-versioning](action-release-simple-versioning) | Ja | Computes the next immutable v<major> tag. |
| [release-validate-branch](action-release-validate-branch) | Ja | Checks a release tag's branch |
| [release-validate-tag-immutable](action-release-validate-tag-immutable) | Ja | Rejects tag updates on push events |
| [release-validate-tags](action-release-validate-tags) | Ja | Validates tag format and monotonicity |

## Validate

| Action | Consumer-tauglich | Beschreibung |
|---|---|---|
| [validate-branch-name](action-validate-branch-name) | Ja | Validates branch names against a regex policy |

## Release Docker

**Pfad:** `actions/release-docker/action.yml`

Die Action validiert den Tag und den Imagenamen, checkt den Tag im aufrufenden
Repository aus und baut und veröffentlicht das Image in GHCR.

| Input | Erforderlich | Standard | Beschreibung |
|---|---|---|---|
| `tag` | ja | — | Vorhandener Git-Versionstag, z. B. `v1.4.0`. |
| `image` | nein | `ghcr.io/<owner>/<repository>` | Kleingeschriebener GHCR-Imagename ohne Tag. |
| `context` | nein | `.` | Docker-Build-Kontext. |
| `dockerfile` | nein | `./Dockerfile` | Pfad zum Dockerfile. |
| `platforms` | nein | `linux/amd64` | Kommagetrennte Build-Plattformen. |

Die Outputs `image` und `digest` enthalten die Image-Referenz und den Digest.
Die Action benötigt `contents: read` und `packages: write` für das GHCR-Paket;
sie nutzt den GitHub-Token des aufrufenden Jobs. Der Checkout ersetzt den Inhalt
des Arbeitsverzeichnisses. Einschränkungen und Beispiele stehen unter
[Docker Release](workflow-release-docker).

```yaml
steps:
  - uses: clavicarius/ci-platform/actions/release-docker@v1
    with:
      tag: ${{ github.ref_name }}
```

---

Siehe auch [Wiki Home](Home)
