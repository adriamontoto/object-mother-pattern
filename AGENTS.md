# AGENTS.md

## Project Overview

Object Mother Pattern is a typed Python package for generating test data through reusable object mother classes. It provides primitive, date, identifier, internet, money, people, and extra text mothers for tests and fixtures.

Key paths:

- `object_mother_pattern/models/base_mother.py`: abstract `BaseMother[T]` contract and shared invalid-type helper.
- `object_mother_pattern/models/`: generic collection and enum mothers such as `ListMother`, `DictMother`, and `EnumerationMother`.
- `object_mother_pattern/mothers/`: domain-specific object mothers grouped by category.
- `object_mother_pattern/__init__.py` and package `__init__.py` files: public exports.
- `object_mother_pattern/py.typed`: marker that advertises package typing.
- `tests/`: pytest suite organized to mirror `object_mother_pattern/`.
- `skills/object-mother-pattern/`: installable agent skill that teaches AI/LLM agents how to use this package.
- `update_lists.py`: utility used by the scheduled content-list workflow.
- `pyproject.toml`: package metadata and tool configuration.
- `Makefile`: canonical local workflow.

This is a single-package Python project, not a monorepo. It supports Python `>=3.11` and CI tests Python `3.11`, `3.12`, `3.13`, `3.14`, and `3.15`.

## Setup Commands

Run commands from the repository root.

- Show available project commands: `make help`
- Create the default virtual environment, install all dependency groups, and install hooks: `make setup`
- Create all configured virtual environments: `make setup-all`
- Install all dependency groups into an existing environment: `make install`
- Install one dependency group: `make install GROUP=test`, `make install GROUP=lint`, `make install GROUP=format`, `make install GROUP=coverage`, `make install GROUP=release`, or `make install GROUP=types`

The Makefile defaults to:

- `UV_BIN=uv`
- `PYTHON_VERSION=3.15`
- `PYTHON_VERSIONS=3.11,3.12,3.13,3.14,3.15`
- `PYTHON_VIRTUAL_ENVIRONMENT=.venv$(PYTHON_VERSION)`, so the default environment is `.venv3.15`

If Python 3.15 is unavailable locally, pass a supported version explicitly, for example:

```bash
make setup PYTHON_VERSION=3.13 PYTHON_VIRTUAL_ENVIRONMENT=.venv3.13
```

After setup, activate the environment when useful:

```bash
source .venv3.15/bin/activate
```

There is no database or application server to start.

## Development Workflow

- Prefer the Make targets over ad hoc tool invocations.
- Keep changes scoped to the requested behavior; avoid unrelated cleanup.
- Add or update tests for behavior changes.
- For public API changes, update exports in `object_mother_pattern/__init__.py` or package `__init__.py` files as needed.
- For public mother/API changes, update `skills/object-mother-pattern/` so downstream agents can install current package
  guidance.
- Keep `object_mother_pattern/py.typed` present so package typing remains advertised.
- This repository includes `uv.lock`; keep it aligned with `pyproject.toml` and avoid unrelated lockfile churn.

Use this local verification loop for code changes:

```bash
make format
make lint
make test
make coverage
```

For multi-version checks when the interpreters are available:

```bash
make test-all
make coverage-all
```

For documentation-only changes, run the smallest relevant check and state what was skipped if full verification is not needed.

`make clean` removes configured virtual environments and generated files. Treat it as destructive and do not run it unless the task calls for cleanup.

## Testing Instructions

- Run all tests: `make test`
- Run all configured Python versions: `make test-all`
- Run coverage: `make coverage`
- Run all-version coverage: `make coverage-all`
- Run tests directly after setup: `.venv3.15/bin/python3.15 -m pytest --config-file pyproject.toml`
- Run a specific file: `.venv3.15/bin/python3.15 -m pytest tests/mothers/primitives/test_string_mother.py --config-file pyproject.toml`
- Run a focused test expression: `.venv3.15/bin/python3.15 -m pytest -k "StringMother" --config-file pyproject.toml`

If setup used a different `PYTHON_VERSION`, adjust the `.venv3.15/bin/python3.15` path or activate the environment and use `python -m pytest ...`.

Test conventions:

- Tests live under `tests/` and mirror package structure.
- Test files use `test_*.py` naming.
- Do not add parametrized tests; use separate test functions for distinct cases.
- Existing tests use `pytest.mark.unit_testing`.
- Assertions are plain `assert`; Ruff permits `assert` in test files.
- Prefer focused tests near the mother being changed.
- Keep generated-data tests robust. Where randomness is involved, assert invariants and validation behavior rather than exact values unless the implementation is intentionally deterministic.

Coverage is configured in `pyproject.toml` with branch coverage enabled for `object_mother_pattern`. CI coverage reporting uses a 100% threshold, so consider uncovered branches and failure paths when changing behavior.

## Code Style

The canonical style is defined in `pyproject.toml`.

- Format with Ruff: `make format`
- Lint and type-check with Ruff and ty: `make lint`
- Ruff line length is `120`.
- Ruff format uses single quotes and spaces for indentation.
- Ty runs with the project rules configured in `pyproject.toml`.
- Imports are sorted by Ruff/isort with `object_mother_pattern` as first-party.
- Public modules and classes use docstrings following the existing PEP 257 style.
- Always use multiline docstrings with the opening and closing triple quotes on separate lines; do not use one-line docstrings.
- Test modules, test functions, and test helpers carry no docstrings; name each test after the behavior it checks.
- Keep each error message as one string on one line, in `raise` statements and in `match=`. Do not split it to fit the line length; add `# noqa: E501`, and `# fmt: skip` where Ruff would wrap it.
- In Markdown files, keep each paragraph and list item on one line in new or changed text; do not hard-wrap prose.
- Keep runtime code compatible with Python `>=3.11`.
- When using `typing.override`, preserve the existing compatibility pattern that imports `version_info` first, then imports `override` from `typing` on Python 3.12+ and `typing_extensions` otherwise.
- Validate arguments with `value_object_pattern` value objects, passing `title=cls.__name__` and `parameter`. Raise manually only when no value object fits, with the same message format: `Title parameter <<<value>>> must be ...`.

Architecture conventions:

- New mothers should subclass `object_mother_pattern.models.BaseMother[T]`.
- `create()` should accept an optional explicit `value` when consistent with nearby mothers, validate it, and return it unchanged when valid.
- Random generation uses the shared generator in `object_mother_pattern/models/_random.py`, so `BaseMother.seed()` makes every mother reproducible. Import `choice`, `randint` and the other functions from it, not from the standard-library `random` module. Use its `now()` instead of `datetime.now()`, and its `random_uuid()` or `time_uuid()` instead of the `uuid` functions. Do not add a new randomness dependency without a clear need.
- Keep domain mothers in the closest existing category under `object_mother_pattern/mothers/`.
- Add public exports only when the mother is intended for package users.
- Keep static data files, such as word or region lists, under the relevant `utils/` package.
- Document every public mother by name in both `docs/catalog/` and `skills/object-mother-pattern/`.

## Content Lists

- Update generated content lists: `make update-lists`
- The scheduled `Update Content Lists` GitHub workflow runs `make update-lists CI=true VERBOSE=true` and opens an automated pull request when files change.
- Do not run or modify remote workflow behavior unless the task explicitly involves content-list automation.

## Build And Release

- Build distributions locally: `make build-code`
- Build output is written to `dist/`.
- Do not publish packages manually from an agent session.
- Releases are managed in CI on pushes to `master` using `python-semantic-release`.
- Version is read from `object_mother_pattern/__init__.py`.
- Changelog generation uses templates in `docs/changelog_template/`.

Semantic-release is configured for Conventional Commits:

- Minor release tags: `feat`
- Patch release tags: `fix`, `perf`
- Allowed conventional tags are `feat`, `fix`, `perf`, `build`, `refactor`, `test`, `docs`, `ci`, and `chore`.
- Other conventional types may be useful for commit hygiene, but they do not bump by default according to the local semantic-release config.

## Security

- Run dependency audit when security or dependency changes are involved: `make audit`
- Run secret scanning when touching configuration, CI, release, or credential-adjacent files: `make secrets`
- Never read or print secrets. Do not inspect `.env` files; use examples or placeholders instead.
- Security vulnerabilities should be handled through GitHub Security Advisories, not public issues.

## CI And Pull Requests

CI runs on pushes and pull requests targeting `master`, plus a scheduled daily run. The main checks are:

- Tests and coverage on Ubuntu and Windows across Python `3.11` through `3.15`
- Format check with `make format` followed by a clean working tree assertion
- Lint and type check with `make lint`
- CodeQL analysis
- Secret scanning
- Dependency audit
- Release and PyPI publish jobs on successful pushes to `master`

Before opening or updating a PR, run:

```bash
make format
make lint
make test
make coverage
```

PRs should use `.github/pull_request_template.md`. Commits are expected to follow Conventional Commits and the repository accepts signed and signed-off commits.

## Agent Notes

- Inspect the relevant files before editing.
- Preserve existing project structure and naming.
- Prefer small, reviewable diffs.
- Do not create, switch, delete, or rewrite Git branches unless explicitly asked.
- Do not commit unless explicitly asked.
- Do not run externally visible release, publish, or pull-request automation from a local agent session.
