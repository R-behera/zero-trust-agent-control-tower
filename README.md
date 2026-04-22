# Zero-Trust Agent Control Tower

Security teams need a control tower for policy enforcement, identity, and reliability across autonomous agent deployments.

Inspired by [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit).

## What is included

- Production-style FastAPI app scaffold
- 3D GitHub Pages landing page
- Upstream issue and pull request review memo
- Docker, Compose, CI, and smoke test

## Run locally

```bash
pip install -r requirements.txt
uvicorn src.app.main:app --reload
```

## Pages target

`https://r-behera.github.io/zero-trust-agent-control-tower/`
