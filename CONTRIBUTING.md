# Contributing

This repository is maintained by [John Anthony](https://github.com/anthonyjohn17) as part of a public portfolio. It is not a large open-source product with a separate governance team—you are collaborating directly with that maintainer.

## What fits here

Changes that tend to merge cleanly:

- Bug fixes and small reliability improvements (paths, typos, idempotent installs).
- Documentation that makes setup safer or clearer—especially secrets handling and macOS quirks.
- Optional portability improvements (e.g. Linux guardrails or documented forks) **without** breaking macOS flows by default.

Please avoid unsolicited large refactors or unrelated features.

## How to contribute

1. **Open an issue** for non-trivial work so direction is agreed early, or attach context to a PR if the fix is obvious.
2. **Fork** the repository and create a branch from default.
3. **Keep PRs focused**—one logical change per pull request where possible.
4. **Describe the change** in the PR body: motivation, behavior before/after, and any manual testing you ran.

## Coding notes

- **Shell**: Prefer POSIX-friendly patterns when reasonable; document macOS-specific assumptions in comments only when non-obvious.
- **Python**: Match existing style—type hints where already used, minimal new dependencies unless discussed.
- **Secrets**: Never add real API keys or tokens to the repo or to examples committed as files.

## Conduct

Professional, concise communication by default. Harassment and low-effort spam will be ignored or closed.

## Questions

Prefer GitHub Issues for project-related questions tied to code or docs. No guarantee of SLA—this remains a portfolio-side project.

Thank you for reading before opening a PR.
