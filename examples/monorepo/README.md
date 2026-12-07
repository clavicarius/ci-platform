# Monorepo

This example composes multiple reusable quality and security workflows in one
caller workflow. It also runs tests for both workspaces from the repository root.

## Setup

1. Copy `.github/workflows/ci.yml`, `package.json`, `package-lock.json`, and
   `packages/` into your repository.
2. Ensure the default branch in `.github/workflows/ci.yml` matches your
   repository's default branch.
3. Push a commit or open a pull request. Quality, security, and workspace tests
   run as separate jobs.

The platform's `quality-base-set.yml` is repository-internal and cannot be
called by consumers. This file is the consumer-side bundle pattern: it
composes the individually published reusable workflows using `@v1`.

