FROM odoo:20.0
USER root
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*
# the image has no en_US locale: psql warns at each call without this
ENV LANG=C.UTF-8
