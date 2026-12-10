# Fresh install test

Install it from GitHub into a clean environment and run the README examples.

## Hints

- Use a brand-new environment that has never seen your source folder, and run the commands from a different directory.
- pip can install straight from a Git URL: pip install git+https://github.com/USER/REPO.git, optionally pinned with @v0.1.0.
- Paste each README command exactly as written. If one fails, fix the README or the package, push, and try again.

## Explanation

Installing from the Git tag into an empty folder catches what works only on your machine: files that were never committed, a missing dependency, or a README step you skip out of habit. Pinning @v0.1.0 tests the release, not whatever is on main today. Replace YOUR-USER with your GitHub username.

## Checklist

- Install it from GitHub into a clean environment and run the README examples
