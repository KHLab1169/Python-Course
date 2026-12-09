# Release

Tag, deploy or publish, and write a changelog.

## Hints

- Releases follow a fixed order: make sure main is green, bump the version, update the changelog, commit, tag, push, then publish and deploy.
- Use semantic versioning: 1.0.0 for the first version you stand behind, minor for new features, patch for fixes. Annotated tags (git tag -a) carry a message.
- The gh CLI can create a GitHub release from the changelog section. After deploying, check the live /health and one real request.

## Explanation

set -euo pipefail stops the script at the first failure, so you never tag a release whose checks failed. Refusing to run on a dirty working tree guarantees the tag matches what was tested. The smoke test at the end is part of the release, not an afterthought: a release is done when the live service answers, not when the tag is pushed.

## Checklist

- Tag, deploy or publish, and write a changelog
