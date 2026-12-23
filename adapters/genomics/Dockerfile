# Copyright 2026 Dylan. SPDX-License-Identifier: Apache-2.0
FROM ghcr.io/astral-sh/uv:0.14.0@sha256:63f073253f2826c7776cfd6072c08003422c4ada0ed87c7edc734ad2358f2c7f AS uv
FROM python:3.15.3-slim-trixie@sha256:0f67aa500f18586fe4e9bb124c4431661e28e5254fddab76027fc8b8fc751b8a AS base

FROM python:3.15.3-trixie@sha256:75ff2c421ef26d5a83ea3bfa5296d8fb66942745325809744f930547dc74067d AS build
COPY --from=uv /uv /usr/local/bin/uv
ENV UV_PROJECT_ENVIRONMENT=/opt/genomics \
    UV_PYTHON_DOWNLOADS=never \
    UV_LINK_MODE=copy
WORKDIR /build
COPY pyproject.toml uv.lock README.md LICENSE CITATION.cff config.yaml ./
COPY config/ config/
COPY configs/ configs/
COPY src/ src/
RUN uv sync --locked --no-dev --no-editable --python /usr/local/bin/python \
    --extra deployment --extra reporting --extra visualization

FROM base
COPY --from=build /opt/genomics /opt/genomics
RUN mkdir /prepared
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MPLCONFIGDIR=/tmp/matplotlib
USER 10001:10001
WORKDIR /tmp
EXPOSE 8080
ENTRYPOINT ["/opt/genomics/bin/gunicorn", "--no-control-socket", "--bind", "0.0.0.0:8080", "--workers", "1", "genomics_microcosting.web:create_app('/prepared')"]
