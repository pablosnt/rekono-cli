ARG PYTHON_VERSION=3.13


FROM ghcr.io/astral-sh/uv:python${PYTHON_VERSION}-trixie-slim AS build

ENV UV_COMPILE_BYTECODE=1

WORKDIR /app
COPY pyproject.toml uv.lock ./
COPY src ./src

RUN uv sync --locked --no-dev --no-editable


FROM python:${PYTHON_VERSION}-slim-trixie

ARG LABEL_CREATED
ARG LABEL_VERSION
ARG LABEL_REVISION

LABEL org.opencontainers.image.created=$LABEL_CREATED \
      org.opencontainers.image.version=$LABEL_VERSION \
      org.opencontainers.image.revision=$LABEL_REVISION \
      org.opencontainers.image.authors="Pablo Santiago López" \
      org.opencontainers.image.url="https://github.com/pablosnt/rekono-cli" \
      org.opencontainers.image.documentation="https://github.com/pablosnt/rekono-cli#readme" \
      org.opencontainers.image.title="Rekono CLI" \
      org.opencontainers.image.description="Rekono API client" \
      org.opencontainers.image.source="https://github.com/pablosnt/rekono-cli" \
      org.opencontainers.image.licenses="GPL-3.0"

RUN useradd --system --uid 65532 rekono \
    && mkdir /data \
    && chown rekono:rekono /data

COPY --from=build /app/.venv /app/.venv

ENV PATH=/app/.venv/bin:$PATH

USER rekono
WORKDIR /data

ENTRYPOINT ["rekono-cli"]
CMD ["--help"]
