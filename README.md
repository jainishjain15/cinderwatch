# CinderWatch

**Evidence before action.** A security operations workspace that connects endpoint observations, threat intelligence, internal references and AI-assisted investigation.

[Open the interactive demonstration](https://jainishjain15.github.io/cinderwatch/)

## A new operational picture

CinderWatch introduces an ivory and graphite interface with an amber identity, task-oriented navigation and an evidence-first review flow. The public demonstration contains fictional endpoint observations and predefined investigation replies. It never scans a device, sends files to a server or calls an AI provider.

The full application keeps authenticated, tenant-scoped security workflows:

| Workspace | Purpose |
| --- | --- |
| Overview | Review counts and severity derived from stored records |
| Threat queue | Filter observations, inspect evidence, update review state and export a briefing |
| Endpoint evidence | Inspect stored Windows reports, collection coverage and findings |
| Intelligence library | Search imported CVE, ATT&CK, CAPEC, Sigma and CISA KEV records |
| Reference vault | Upload PDF, TXT and Markdown documents and search indexed excerpts |
| Investigation desk | Ask the configured AI provider questions with authorized reference and scan context |
| Advanced console | Run agent scans, manage imports, inspect source relationships, export full reports, review conversation history and administer accounts |

## Run the published Docker images

Download [docker-compose.registry.yml](docker-compose.registry.yml) and [.env.example](.env.example) into one folder. Copy `.env.example` to `.env`, set a unique `JWT_SECRET_KEY` of at least 32 characters, and run:

```powershell
docker compose -f docker-compose.registry.yml pull
docker compose -f docker-compose.registry.yml up -d --no-build --wait --wait-timeout 180
```

No source download or local build is required. Open http://127.0.0.1:8000/workspace/ for CinderWatch, or http://127.0.0.1:8501 for the advanced console.

| Published image | Package |
| --- | --- |
| `ghcr.io/jainishjain15/cinderwatch-api:latest` | [API and browser workspace](https://github.com/users/jainishjain15/packages/container/package/cinderwatch-api) |
| `ghcr.io/jainishjain15/cinderwatch-console:latest` | [Advanced console](https://github.com/users/jainishjain15/packages/container/package/cinderwatch-console) |

Images target Linux AMD64, including Docker Desktop on Intel/AMD Windows PCs. The workflow publishes images only after build, health, authorization and database integration tests pass. Each release also has an immutable commit tag `sha-<full-commit-id>`; set `CINDERWATCH_IMAGE_TAG` in `.env` to select it instead of `latest`.

For the first account, set the six `CINDERWATCH_BOOTSTRAP_*` fields in `.env` before starting, then run:

```powershell
docker compose -f docker-compose.registry.yml exec backend python -m backend.app.bootstrap_admin --confirm
```

Clear the bootstrap fields afterward and recreate the backend using `docker compose -f docker-compose.registry.yml up -d backend`. For stopping or inspecting this deployment, include `-f docker-compose.registry.yml` in every Compose command. Keep named volumes to preserve records and embeddings. AI providers require your own optional server-side credentials.

## Run the full application

Requirements: Docker Desktop with Compose, or Python 3.11 and MongoDB 7. The browser demonstration requires neither.

```powershell
Copy-Item .env.example .env
```

Set a unique `JWT_SECRET_KEY` of at least 32 characters in `.env`. Choose `AI_PROVIDER` (`gemini`, `openai` or `ollama`) and configure its server-side credentials if you want generated investigations. No provider key is bundled.

```powershell
docker compose up -d --build
docker compose ps
```

| Service | Address |
| --- | --- |
| New browser workspace | http://127.0.0.1:8000/workspace/ |
| Advanced operations console | http://127.0.0.1:8501 |
| API schema | http://127.0.0.1:8000/docs |
| API health | http://127.0.0.1:8000/health |
| MongoDB | 127.0.0.1:27030 |

For a fresh development database, fill the six `CINDERWATCH_BOOTSTRAP_*` fields in `.env`, then create the first administrator:

```powershell
docker compose exec backend python -m backend.app.bootstrap_admin --confirm
```

Open the browser workspace, select **Connect workspace**, and sign in. The token stays in memory; refreshing returns to the demonstration. The backend independently checks account roles and tenant scope for every protected request. Use the advanced console for agent controls and administrative workflows.

Named `mongo_data` and `embedding_cache` volumes retain data. Keep them when restarting the app. Services bind to loopback by default. For a hosted installation, provide HTTPS through a reverse proxy and configure secrets outside Git.

Compose waits for MongoDB readiness before starting the API, and for API/database readiness before starting the advanced console. Both application images include health checks. To wait until all three services report healthy, use:

```powershell
docker compose up -d --build --wait --wait-timeout 180
```

The first build downloads CPU model libraries and can take several minutes. The embedding model itself downloads on first use. The new browser workspace is included in the API image; no Node build or separate web server is required.

After administrator setup, clear the `CINDERWATCH_BOOTSTRAP_*` values from `.env` and recreate the API container with `docker compose up -d backend`. To stop the stack while preserving its data, run `docker compose down`.

The Windows endpoint agent runs on the Windows host because Linux containers cannot inspect Windows processes, registry entries or Defender. Use `ENDPOINT_AGENT_URL` for its bridge address. For Ollama on the Docker Desktop host, use `OLLAMA_BASE_URL=http://host.docker.internal:11434`.

The [verified GitHub Docker run](https://github.com/jainishjain15/cinderwatch/actions/runs/46488771269) built both images, started all three services healthy, passed the workspace and API smoke checks, and completed 64 database-backed tests (one optional model integration skipped). The Docker workflow repeats these checks on future code updates. Local validation details are in [docs/VALIDATION.md](docs/VALIDATION.md).

## Windows evidence collection

The optional agent runs in the foreground on Windows 10/11. It collects read-only observations and requires consent. It does not install persistence or execute remediation commands. See [the agent guide](endpoint-agent/README.md) for coverage, privacy and commands.

```powershell
cd endpoint-agent
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python agent.py --check-connection
python agent.py --serve
```

Start scans through **Endpoint Security** in the advanced console. The new browser workspace displays stored reports and JSON downloads. Scanner observations are evidence to review, not proof that a system is compromised or safe.

## Documents, intelligence and AI

Documents are tenant scoped, limited to 10 MiB by default, and embedded using `sentence-transformers/all-MiniLM-L6-v2`. The first indexing request downloads model weights into the embedding cache. Intelligence imports are explicit actions in the advanced console, with bounded request counts and retained job records.

AI features require a configured provider. Retrieved documents, scan records and intelligence are untrusted evidence; verify citations before acting. Provider keys remain on the server. The Pages demonstration uses local predefined replies instead of generated answers.

## GitHub Pages

The Pages workflow publishes only `web/`. In repository **Settings → Pages**, choose **GitHub Actions** as the source. The workflow runs browser-core tests before deployment.

GitHub Pages hosts the demonstration; it cannot run FastAPI, MongoDB, embeddings or the Windows bridge. Run the full stack on a server for those capabilities. The public site does not accept account credentials or upload files.

## Development checks

The new browser workspace uses native JavaScript modules and CSS with no build dependencies:

```powershell
npm test
npm run preview
```

Open http://127.0.0.1:4173 for the demo. The full workspace is served by FastAPI at `/workspace/`, with API calls on the same origin.

```powershell
python -m pip install -r backend/requirements.txt
python -m pip install -r frontend/requirements.txt
python -m pytest -q
python -m compileall -q backend frontend endpoint-agent scanner
```

Some inherited backend tests require a running MongoDB test database. Real embedding integration is opt-in with `CINDERWATCH_RUN_EMBEDDING_INTEGRATION=1`. Never point test suites at a production database.

## Project structure

```text
web/              New responsive browser workspace and local demo data
backend/          FastAPI, tenant authorization, intelligence, retrieval and AI
frontend/         Advanced Streamlit operations console
endpoint-agent/   Optional consent-based Windows bridge
scanner/          Native read-only scanner CLI
tests/            Backend and workflow regression tests
.github/workflows/ Validation and Pages deployment
```

## Project origin

This project is a redesign and extension of [ThreatGuard-AI by jayansh1208](https://github.com/jayansh1208/ThreatGuard-AI). CinderWatch changes the public identity, primary interface, navigation, configuration namespace and documentation while retaining and adapting the existing security backend and advanced workflows. See [NOTICE.md](NOTICE.md) for provenance. A new name does not imply original authorship of the inherited implementation.
