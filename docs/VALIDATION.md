# CinderWatch validation

Verified on 1 December 2026 (Asia/Calcutta).

## Docker implementation

The [Docker build and integration run](https://github.com/jainishjain15/cinderwatch/actions/runs/46488771269) completed successfully for application commit `1982c4f59e8070357611440ffcf7b2667913d70e`.

- Both Python application images built successfully from their Dockerfiles.
- MongoDB, the FastAPI service and the Streamlit console all reported healthy.
- The API served the CinderWatch browser workspace from `/workspace/`.
- API and console health endpoints responded successfully.
- The dashboard rejected unauthenticated requests.
- Database-backed authentication, tenant-isolation, scanner, intelligence, document retrieval, conversation and dashboard tests completed: **64 passed, 1 skipped**.
- The skipped test is the opt-in real embedding-model integration, which requires downloading model weights. Test providers exercise retrieval and chat flows without calling paid AI APIs.

Compose includes persistent database and embedding-cache volumes, explicit bootstrap configuration, readiness dependencies, loopback-bound host ports and build-context exclusions for local secrets and reports. The API image includes the browser workspace and native scanner CLI. The optional Windows endpoint agent runs on the Windows host for access to Windows APIs.

## Additional checks

- **41 focused Python tests passed locally**, covering workspace serving, authorization boundaries, endpoint collectors, agent lifecycle, report display, safe source links, intelligence context, scanner reliability and container readiness.
- **5 JavaScript tests passed**, covering HTML escaping, source URL validation, combined filtering, derived metrics and CSV formula handling.
- Python compilation, JavaScript syntax and whitespace checks passed.
- All **131 published implementation files** were downloaded from GitHub and compared with the finished workspace.
- [Workspace validation](https://github.com/jainishjain15/cinderwatch/actions/runs/46488771206) and [demo publishing](https://github.com/jainishjain15/cinderwatch/actions/runs/46488771140) completed successfully.
- The public demo was opened and visually verified. Browser checks covered filtering, evidence details, review-state updates, intelligence search and guided investigation replies.

## Scope of verification

The full Docker stack was built and tested on a GitHub-hosted Linux runner because Docker is not installed on the local Windows machine. An actual Windows host scan, paid AI-provider calls and real-model embedding retrieval were not performed. Windows collectors and providers were exercised with test fixtures. The public Pages site is an explicitly labeled demonstration, while the complete authenticated application runs through Docker Compose.
