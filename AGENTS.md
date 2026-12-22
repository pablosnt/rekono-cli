# Project: Rekono CLI

## Overview

Command line interface and Python client for the [Rekono](https://github.com/pablosnt/rekono) API

## Tech Stack

- Python
- Docker

## Architecture

- `/src/rekono/client/`: Python client for the Rekono API, used by the CLI and also available as a library
- `/src/rekono/framework/`: Base commands, arguments and options shared by all the CLI commands
- `/src/rekono/commands/`: CLI commands, one per Rekono entity
- `/tests/`: Unit tests, one per CLI command
- `Dockerfile`: Rekono CLI Docker image

## Code Style

These commands are executed from the root directory of the repository:

- `uvx ruff format`: Format the code with the `ruff` formatter
- `uvx ruff check --fix`: Fix `ruff` style issues
- `uvx ruff check --select I --fix`: Fix `ruff` style issues on imports. Requires to be executed independently of the previous one
- `uvx flake8 .`: Runs Flake8 linter to detect code style issues
- `uvx pytype --disable "import-error,pyi-error,invalid-annotation" --keep-going --jobs 100 src tests`: Runs PyType to identify Python typing issues. Don't execute this on local as its execution takes long time, and we run it on CI/CD too

## Commands

These commands are executed from the root directory of the repository:

- `uv sync --locked`: Installs the dependencies
- `uv run rekono-cli --help`: Runs the CLI from source
- `uv run coverage run -m pytest`: Runs the unit tests. They mock the HTTP requests, so no Rekono instance is required to run them
- `uv run coverage report -m --skip-covered`: Shows the coverage of the last unit tests execution

## Debug

- `uv run rekono-cli <command> --help`: Shows the arguments and options of any command
- `uv run rekono-cli api get <endpoint>`: Makes a request to any API endpoint, to compare the raw API response with what a specific command does
- `/api/schema/swagger-ui.html` and `/api/schema/redoc/`: API documentation of any Rekono instance, which is the reference for endpoints, filters and body fields

## Important Notes

- Don't run `git add`, `git commit` or `git push`, only work in the local git repository and I will review and test any change manually before contributing it to the repository
- Don't duplicate code, always reuse existing code if possible
- Don't create overcomplicated code, keep it simple and scalable
- Keep the unit tests simple and declarative
- Don't run linters, formatters or type checks if the user didn't request it explicitly. They take valued time, and are usually useless if changes are not definitive
- Rekono CLI is a cybersecurity project, don't introduce vulnerabilities in the code
