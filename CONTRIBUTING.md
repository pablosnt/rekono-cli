# Contributing to Rekono CLI

## Branches

- **Features and bug fixes** go to `develop`, from a `feature/...` or `bugfix/...` branch.
- **Hotfixes** for a released version go to `main`, from a `hotfix/...` branch, and are merged back into `develop`.

```mermaid
gitGraph
    commit
    commit tag: "2.0.0"
    branch develop
    checkout develop
    branch feature/new-contribution
    checkout feature/new-contribution
    commit
    checkout develop
    merge feature/new-contribution
    checkout main
    branch hotfix/urgent-fix
    checkout hotfix/urgent-fix
    commit
    checkout main
    merge hotfix/urgent-fix tag: "2.0.1"
    checkout develop
    merge main
    checkout main
    merge develop tag: "2.1.0"
```

## Development environment

### Requirements

- Python 3.11+ with [uv](https://docs.astral.sh/uv/)
- A [Rekono](https://github.com/pablosnt/rekono) instance, only to try your changes against a real API

### Configuration

Set the `REKONO_URL` and `REKONO_TOKEN` environment variables to avoid passing them in every command, and `REKONO_NO_VERIFY=true` if your Rekono instance uses the default self-signed certificate.

### CLI

```bash
# Install dependencies
uv sync --locked

# Run the CLI from source
uv run rekono-cli --help
```

## Agentic Development

The [pablosnt/skills](https://github.com/pablosnt/skills) repository has skills specialized in Rekono development that make coding with agents much more accurate. `skills-lock.json` pins every skill this project uses, and they are installed into your environment with:

```bash
npx skills@latest experimental_install
```

## Code style

Install the pre-commit hooks once, so the formatters and linters run before every commit:

```bash
python3 -m pip install pre-commit && pre-commit install
```

The formatters and linters can be executed manually with:

```bash
uvx ruff format
uvx ruff check --fix
uvx ruff check --select I --fix
uvx flake8 .
```

**All the code in `src/` needs docstrings following the [Google style guide](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings)**. You can use the [rekono-docstrings](#agentic-development) skill to generate them faster.

## Unit tests

```bash
uv run coverage run -m pytest
uv run coverage report -m --skip-covered
```

The tests mock the HTTP requests, so no Rekono instance is needed to run them. **New code needs unit tests, and the total coverage has to stay above 95%**, which is checked in CI.

## Way of code

- Keep the code style, and reuse what is already there instead of duplicating it
- Keep it simple. Don't overcomplicate the code
- Document the code in `src/`
- Add an entry to the [CHANGELOG](CHANGELOG.md) with your change
- Test your code, and keep the coverage above 95%
- Rekono is a cybersecurity project, don't introduce vulnerabilities or vulnerable dependencies
- Don't report a vulnerability in a public pull request or issue, follow the [security policy](SECURITY.md) instead
- All pull requests need to pass the CI checks and be approved before being merged


Thank you for making Rekono CLI better! :heart:
