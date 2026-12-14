# Copyright 2026 Dylan. SPDX-License-Identifier: Apache-2.0
FROM ghcr.io/astral-sh/uv:0.13.15@sha256:9e1afff0fa28872489c48436636abdb8b81f1a7cb4ad2052e73cb28b834f0027 AS uv
FROM python:3.15.3-slim-trixie@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d AS base

FROM python:3.15.3-trixie@sha256:4150102bd245c4ac13cad52d3ab4f6e9ecfc725283a6b3775fcb00a6934fdeeb AS build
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
