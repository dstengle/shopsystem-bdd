---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-a-first-devcontainer-image-tried
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# A first devcontainer image tried

A first devcontainer image, built and tried locally on x86_64 for i1550 (quote-290); nothing was published.

From mcr.microsoft.com/devcontainers/python:3.13-bookworm, with gh from GitHub's own package source, Claude Code by its installer, the plugin as git archive gives it and the grammar tools by shop tools install: each installed without help. Claude Code 2.1.346, gh 2.107.0, Python 3.13.18, gf 3.12, pgf 1.1, clingo 5.8.2, gf-rgl 20250812. The image is 2.14 GB, of which Claude Code is 203 MB, the grammar tools 27 MB and the plugin 4.5 MB; the rest is the base image.

Not settled: the plugin sits in the image as a folder and is not yet installed in Claude Code; pgf and clingo go into a project's own virtual environment, so a new project still downloads them; signing in to Claude and GitHub; arm64, for which GF has no binary; a smaller base.

```dockerfile
FROM mcr.microsoft.com/devcontainers/python:3.13-bookworm
RUN install -d -m 755 /etc/apt/keyrings \
 && curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg -o /etc/apt/keyrings/githubcli.gpg \
 && echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli.gpg] https://cli.github.com/packages stable main" > /etc/apt/sources.list.d/github-cli.list \
 && apt-get update -qq && apt-get install -y -qq gh && rm -rf /var/lib/apt/lists/*
USER vscode
RUN curl -fsSL https://claude.ai/install.sh | bash
ENV PATH=/home/vscode/.local/bin:$PATH
COPY --chown=vscode plugin /opt/shopfloor
RUN mkdir -p /tmp/p && cd /tmp/p && git init -q && python3 -m venv .venv && .venv/bin/pip install -q pytest==9.1.1 pytest-bdd==8.1.0 \
 && .venv/bin/python /opt/shopfloor/scripts/shop tools install; .venv/bin/python /opt/shopfloor/scripts/shop tools probe; true
RUN claude --version; gh --version | head -1; python3 --version
```
