# Dockerized service

This example builds a small static service image and uses reusable YAML and
secret-scanning workflows.

## Setup

1. Copy this directory into your repository.
2. Ensure the default branch in `.github/workflows/ci.yml` matches your
   repository's default branch.
3. Push a commit or open a pull request. The workflow validates the repository
   YAML, scans for secrets, and builds the image without publishing it.

To publish an image, add a registry login and push step with the minimum
permissions required by your chosen registry.

