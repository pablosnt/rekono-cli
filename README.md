<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pablosnt/rekono/main/frontend/public/logo-dark.png">
    <img src="https://raw.githubusercontent.com/pablosnt/rekono/main/frontend/public/logo-light.png" width="450" alt="Rekono">
  </picture>
</p>

Command Line Interface to make requests to the [Rekono](https://github.com/pablosnt/rekono) API REST.


## Usage

```
Usage: rekono-cli [OPTIONS] COMMAND [ARGS]...

  Rekono CLI.

Options:
  --version  Show the version and exit.
  --help     Show this message and exit.

Commands:
  alerts                 Manage alerts.
  api                    Make custom Rekono API requests.
  authentications        Manage target authentications.
  configurations         Get configurations.
  credentials            Manage credentials.
  executions             Get executions.
  exploits               Manage exploits.
  hosts                  Manage hosts.
  http-headers           Manage HTTP headers sent by the tools.
  input-technologies     Manage technologies used as task inputs.
  input-vulnerabilities  Manage vulnerabilities used as task inputs.
  integrations           Manage integrations.
  monitor                Manage monitor settings.
  notes                  Manage notes.
  osint                  Manage OSINT findings.
  paths                  Manage paths.
  ports                  Manage ports.
  processes              Manage processes.
  profile                Manage user profile.
  projects               Manage projects.
  reports                Manage reports.
  settings               Manage system settings.
  steps                  Manage steps.
  target-denylist        Manage targets that can't be scanned.
  target-ports           Manage target ports.
  targets                Manage targets.
  tasks                  Manage tasks.
  technologies           Manage technologies.
  tools                  Get tools.
  users                  Manage users.
  version                Get CLI and Rekono versions.
  vulnerabilities        Manage vulnerabilities.
  wordlists              Manage wordlists.
```

> Rekono API documentation is available in `/api/schema/swagger-ui.html` and `/api/schema/redoc/` of Rekono instances

## Installation

### PyPI

```bash
pip3 install rekono-cli
```

Or run it with [uv](https://docs.astral.sh/uv/) without installing it:

```bash
uvx rekono-cli --help
```

### Docker

```bash
docker run --rm --user "$(id -u):$(id -g)" -e REKONO_URL=https://rekono.example -e REKONO_TOKEN=<token>  -v "$PWD:/data" pablosnt/rekono-cli tools get --json tools.json
```


## Configuration

You can use these environment variables to avoid providing the same options in every command:

| Variable | Description |
| --- | --- |
| `REKONO_URL` | Base URL of the Rekono instance, equivalent to `--url`. By default, `https://localhost` |
| `REKONO_TOKEN` | API token for Rekono authentication. If it isn't set, the CLI asks for it |
| `REKONO_NO_VERIFY` | Set it to `true` to disable the TLS verification, equivalent to `--no-verify`. Useful for self-signed certificates |


## Python Client

The `rekono-cli` package includes a Python client that can be used to create your custom Rekono scripts. For example:

```python
from rekono.client.api import Rekono

client = Rekono(url="https://127.0.0.1", token="my secret api token")
response = client.get("/api/tools/1/")
```


## Get Involved

Join our community in [![Discord](https://readmecodegen.vercel.app/api/social-icon?name=discord&size=10) Discord](https://discord.gg/Zyduu5C7M3) and follow us on [![X](https://readmecodegen.vercel.app/api/social-icon?name=x&size=10&color=6b6a69)](https://x.com/rekonosec).

Rekono is an open source project with only one maintainer, working in his free time and with no external funds. You can support the project or simply appreciate our work with your donations on [![Ko-fi](https://readmecodegen.vercel.app/api/social-icon?name=kofi&size=10) Ko-fi](https://ko-fi.com/pablosnt) or [![Buy me a Coffee](https://readmecodegen.vercel.app/api/social-icon?name=buymeacoffee&size=10) Buy me a Coffee](https://buymeacoffee.com/pablosnt).

![GitHub](https://readmecodegen.vercel.app/api/social-icon?name=github&size=10&color=6b6a69) Rekono CLI is open to suggestions and improvements, don't hesitate to create an [issue](https://github.com/pablosnt/rekono-cli/issues) or contribute something cool to the project. Check our [CONTRIBUTING](./CONTRIBUTING.md) guidelines


## License

Rekono CLI is licensed under the [GNU GENERAL PUBLIC LICENSE Version 3](./LICENSE.txt)
