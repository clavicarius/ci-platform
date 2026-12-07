# Java service

This example combines a small Maven service with the platform's standalone
YAML-quality workflow and CodeQL analysis.

## Setup

1. Copy this directory into your repository.
2. Ensure the default branch in `.github/workflows/ci.yml` matches your
   repository's default branch.
3. Push a commit or open a pull request. Maven builds the service, while the
   reusable workflows validate YAML and run CodeQL.

CodeQL requires GitHub Advanced Security to be enabled for private repositories.
The caller grants only read access to contents and write access to
`security-events` for the CodeQL job.

