# Copyright 2026 Dylan. SPDX-License-Identifier: Apache-2.0
FROM ghcr.io/astral-sh/uv:0.13.14@sha256:c27ad011934a5ce853963fef628d402706dac38f6621bf9ccdae416e8fb225e8 AS uv
FROM python:3.15.2-slim-trixie@sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e AS base

FROM python:3.15.2-trixie@sha256:3d1658e01618252971a86afa386e04d9ec4128d65815a685f51d8b885c8e59f7 AS build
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
