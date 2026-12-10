# Node.js service

This is a minimal Node.js service with a standalone reusable test workflow.
Copy this directory into a repository, then update the workflow triggers and
the `@v1` references when needed.

## Setup

1. Copy `.github/workflows/quality.yml` and the Node.js project files into
   your repository.
2. Push a commit or open a pull request. The workflow runs `npm ci` and
   `npm test` through the platform's `quality-test` workflow.
3. Keep `package-lock.json` committed so `npm ci` can install reproducibly.

The workflow uses one platform workflow directly. For a combined quality and
security setup composed from multiple calls, see
[`../monorepo`](../monorepo/README.md).

