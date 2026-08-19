#!/usr/bin/env bash
set -euo pipefail

echo "=== HOST-LEVEL SMOKE TEST ==="
uv run python -m scripts.smoke_compose

echo
echo "=== UI -> API INTERNAL NETWORK ==="
docker compose exec -T ui uv run python - <<'PY'
import httpx

response = httpx.get(
    "http://api:8000/ready",
    timeout=5.0,
)

response.raise_for_status()

payload = response.json()

expected = {
    "status": "ready",
    "database": "reachable",
}

if payload != expected:
    raise SystemExit(
        f"Unexpected readiness payload: {payload}"
    )

print("PASS: UI container reached API through Compose DNS.")
PY

echo
echo "=== COMPOSE STATUS ==="
docker compose ps

echo
echo "PASS: Full Compose smoke test succeeded."
