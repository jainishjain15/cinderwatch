# Validation of the CinderWatch redesign

Verified on 30 November 2026:

- Five Node tests passed: HTML escaping, source URL validation, combined filtering, derived metrics and CSV formula handling.
- Thirty-three focused Python tests passed across the browser workspace mount and authentication boundary, endpoint collectors, agent lifecycle, report display, safe source links and intelligence context.
- Python compilation passed for the backend, advanced console, endpoint agent and native scanner.
- Browser checks passed for the overview, threat filtering, evidence detail dialog, sample state updates, intelligence search and predefined investigation replies. No console errors were captured in those flows.
- The CPU PyTorch pin was successfully resolved against the official CPU wheel index without downloading model weights.

The full MongoDB integration suite, real embedding model, paid AI providers and an actual Windows scan were not exercised. Docker Desktop was unavailable on the validation machine. Full server operation requires MongoDB, configured secrets and optional model/provider dependencies. Pages publishes only the demonstration.

## Docker configuration update - 1 December 2026

- Added API/database readiness and Streamlit health checks; Compose starts the console only after API readiness.
- Forwarded the six bootstrap environment variables required by the documented administrator setup command.
- Added build-context exclusions for local secrets, environments, caches and generated reports.
- Added Docker Desktop host addresses for the optional agent bridge and Ollama.
- Added a GitHub Actions workflow to build and smoke-test the complete Compose stack.
- Two readiness tests passed, including rejection of a disconnected database. Python compilation, YAML parsing, Compose service/dependency checks and whitespace validation passed.

Docker is not installed on the local machine. No local image build, `docker compose config`, container startup or Docker smoke-test result is claimed. The added Docker CI workflow has not been run from this workspace.
