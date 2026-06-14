# Contributing to SkyRoster

Thank you for your interest in contributing! This guide explains how to set up your environment, what kinds of contributions are welcome, and how the review process works.

---

## Code of Conduct

Be respectful. Be constructive. We review contributions on their technical merit and we expect the same in discussions.

---

## What can I contribute?

- Bug fixes (always welcome — open an issue first for anything non-trivial)
- Items on the [Roadmap](README.md#roadmap) — comment on the relevant issue to claim it
- Documentation improvements
- Test coverage improvements
- Performance improvements with benchmarks

Please **do not** open a pull request that:
- Introduces a new external dependency without prior discussion
- Changes the inter-service API contract without updating all affected services
- Breaks existing tests

---

## Development Setup

Follow the [Getting Started](README.md#getting-started) section in the README first.

### Backend coding standards

- Python 3.11+, formatted with **Black** (`black .`)
- Linted with **flake8** (`flake8 --max-line-length=100`)
- Type hints encouraged for new service-layer functions
- All new API endpoints must have at least one DRF test in the relevant `tests.py`

```bash
pip install black flake8
black .
flake8 --max-line-length=100
```

### Frontend coding standards

- ESLint config is already in `eslint.config.js` — run `npm run lint`
- Components use functional React with hooks (no class components)
- New pages must have a corresponding `__tests__/` file using React Testing Library
- CSS lives next to the component it styles (no global stylesheet additions)

```bash
npm run lint
npm test
```

---

## Commit Message Convention

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <short description>

[optional body]

[optional footer]
```

**Types:** `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`

**Scopes:** `auth`, `roster`, `flight-api`, `crew-api`, `frontend`, `ci`, `docker`

**Examples:**

```
feat(roster): add manual attendant override to create endpoint
fix(frontend): correct seat number display for Boeing 777 rows
docs: add API reference for available-crew endpoint
test(auth): add token refresh expiry edge case
chore(docker): add docker-compose for local dev startup
```

---

## Pull Request Process

1. **Fork** the repository and create a branch from `main`.
2. **Write tests** for your change. PRs that reduce test coverage will not be merged.
3. **Run the full test suite** (`python manage.py test` + `npm test`) and confirm it passes.
4. **Update documentation** — if your change affects API contracts, update the API Reference in README.md.
5. Open the PR with a clear description: what changed, why, and how to test it.
6. A maintainer will review within 5 business days.

### PR title format

Follow the same Conventional Commits format as commit messages. The PR title becomes the squash-merge commit.

---

## Inter-Service Changes

The four services communicate via HTTP. If you change an API contract in one service (e.g., rename a field in the Flight API response), you **must** update the consuming service (Main System `services.py`) and the frontend in the same PR. Partial cross-service changes will not be merged.

---

## Reporting Bugs

Open a GitHub Issue with:

- **Environment**: OS, Python version, Node version
- **Which service** is affected (Flight API / Main System / Crew API / Frontend)
- **Steps to reproduce**
- **Expected vs actual behaviour**
- Any relevant logs or network responses

---

## Suggesting Features

Open a GitHub Discussion (not an Issue) for feature ideas. If there's consensus, a maintainer will convert it to a tracked Issue and add it to the roadmap.

