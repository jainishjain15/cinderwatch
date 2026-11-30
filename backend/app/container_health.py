"""Container readiness: the API must respond and MongoDB must be reachable."""
import json
from urllib.request import urlopen


def check_health() -> None:
    with urlopen("http://127.0.0.1:8000/health", timeout=7) as response:
        status = json.load(response)
    if status.get("status") != "ok" or status.get("mongo") != "connected":
        raise SystemExit("API or MongoDB is not ready")


if __name__ == "__main__":
    check_health()
