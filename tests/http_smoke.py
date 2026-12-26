"""Actual HTTP socket smoke test (launches a temporary local Uvicorn server)."""
import subprocess
import sys
import time
from pathlib import Path
import socket
import httpx


def run():
    root = Path(__file__).resolve().parent.parent
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1",
         "--port", str(port), "--no-access-log", "--log-level", "warning"],
        cwd=root,
    )
    try:
        with httpx.Client(base_url=f"http://127.0.0.1:{port}", trust_env=False, timeout=5) as client:
            for _ in range(50):
                try:
                    assert client.get("/health").json() == {"status": "ok"}
                    break
                except httpx.TransportError:
                    time.sleep(.1)
            else:
                raise RuntimeError("Server did not become reachable.")
            for path in ("/", "/static/css/style.css", "/static/js/app.js", "/docs", "/openapi.json"):
                response = client.get(path)
                assert response.status_code == 200, (path, response.status_code)
                print(f"PASS GET {path}: HTTP 200")
            response = client.post("/api/v1/validate", json={"identifiers": [
                "L17110MH1973PLC019786", "AAA-1234", "AAA1234", "U12345XX2099ZZZ12345X"
            ]})
            assert response.status_code == 200
            assert response.json()["summary"] == {"total": 4, "valid": 2, "invalid": 2,
                                                   "companies": 2, "llps": 2, "unknown": 0}
            assert len(response.json()["results"][3]["errors"]) == 4
            print("PASS POST /api/v1/validate: HTTP 200, 2 valid, 2 invalid, 4 field errors")
            assert client.post("/api/v1/validate", json={"identifiers": []}).status_code == 422
            print("PASS empty schema: HTTP 422")
            assert client.post("/api/v1/validate", content=b"x" * 524289).status_code == 413
            print("PASS raw request body limit: HTTP 413")
    finally:
        process.terminate()
        process.wait(timeout=10)


if __name__ == "__main__":
    run()
