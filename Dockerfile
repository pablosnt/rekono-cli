FROM ghcr.io/astral-sh/uv:trixie-slim AS build

COPY .python-version pyproject.toml uv.lock /code/
COPY src /code/src
WORKDIR /code

RUN mkdir -p /opt/python/ /data && \
    # Explicitly install python in order to export it to the next stage
    uv python install --managed-python --install-dir /tmp/python && \
    # Save python environment
    mv $(find /tmp/python -maxdepth 1 -type d -name 'cpython-*')/* /opt/python/ && \
    # Remove pip as uv doesn't need it
    uv pip uninstall --python /opt/python/bin/python --break-system-packages pip && \
    rm -rf /opt/python/lib/python*/ensurepip && \
    # Install python dependencies
    uv sync --compile-bytecode --no-dev --no-editable --locked --project /code --python /opt/python/bin/python


FROM gcr.io/distroless/base-debian13:nonroot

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

ENV PATH=/code/.venv/bin:$PATH

COPY --from=build /code/.venv /code/.venv
COPY --from=build /opt/python /opt/python
COPY --from=build --chown=65532:65532 /data /data

WORKDIR /data

# nosemgrep: dockerfile.security.missing-user-entrypoint.missing-user-entrypoint
ENTRYPOINT ["rekono-cli"]
# nosemgrep: dockerfile.security.missing-user.missing-user
CMD ["--help"]
