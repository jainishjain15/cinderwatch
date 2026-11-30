import io
import pytest
from backend.app import container_health


@pytest.mark.parametrize("mongo", ["connected", "disconnected"])
def test_container_readiness_requires_database(monkeypatch, mongo):
    monkeypatch.setattr(container_health, "urlopen", lambda *args, **kwargs:
                        io.BytesIO(('{"status":"ok","mongo":"' + mongo + '"}').encode()))
    if mongo == "connected":
        container_health.check_health()
    else:
        with pytest.raises(SystemExit):
            container_health.check_health()
