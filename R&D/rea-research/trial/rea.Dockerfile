FROM node:24.24.0-bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends procps && rm -rf /var/lib/apt/lists/*
WORKDIR /opt/rea
RUN npm init -y >/dev/null && npm install --ignore-scripts --no-audit --no-fund rea-agents@7.2.0 wakaru@1.14.0
ENV PATH=/opt/rea/node_modules/.bin:$PATH REA_WAKARU_COMMAND=/opt/rea/node_modules/@wakaru/cli-linux-x64/wakaru
USER node
