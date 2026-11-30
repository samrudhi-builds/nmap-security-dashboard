from pathlib import Path
import subprocess
import time

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware


# The hosted entry point has no scanner route.
app = FastAPI()
PROJECT_ROOT = Path(__file__).resolve().parent
BLOCKLIST = {"gov.in", "nic.in", "fbi.gov", "cia.gov", "gov.uk", "mil"}
RATE_LIMIT_COUNT = 5
RATE_LIMIT_WINDOW = 3600
request_tracker = {}


def scan_target(target_url: str, request: Request):
    if request.client is None or request.client.host != "127.0.0.1":
        raise HTTPException(status_code=403, detail="Live scans are local only.")
    if request.headers.get("sec-fetch-site") not in {None, "none", "same-origin"}:
        raise HTTPException(status_code=403, detail="Use the local dashboard to start a scan.")
    if target_url.startswith("-") or any(char.isspace() for char in target_url):
        raise HTTPException(status_code=400, detail="Enter a hostname or IP address.")
    if any(domain in target_url.lower() for domain in BLOCKLIST):
        raise HTTPException(status_code=403, detail="Scanning this target is forbidden.")

    client_ip = request.client.host
    now = time.monotonic()
    recent = [ts for ts in request_tracker.get(client_ip, []) if now - ts < RATE_LIMIT_WINDOW]
    if len(recent) >= RATE_LIMIT_COUNT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded. Please try again later.")
    request_tracker[client_ip] = [*recent, now]

    try:
        result = subprocess.run(
            ["nmap", "-F", target_url], capture_output=True, text=True, check=True, timeout=60
        )
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=504, detail="The scan timed out.") from None
    except (subprocess.CalledProcessError, FileNotFoundError):
        raise HTTPException(status_code=500, detail="Nmap failed. Check that it is installed.") from None

    open_ports = []
    for line in result.stdout.splitlines():
        parts = line.split()
        if len(parts) >= 3 and "/" in parts[0] and parts[1] == "open":
            open_ports.append({"port": parts[0], "state": parts[1], "service": parts[2]})
    return open_ports


def create_local_app():
    local_app = FastAPI()
    local_app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1"])
    local_app.add_api_route("/scan/{target_url}", scan_target, methods=["GET"])

    @local_app.get("/", include_in_schema=False)
    def dashboard():
        return FileResponse(PROJECT_ROOT / "index.html")

    @local_app.get("/sample-results", include_in_schema=False)
    def sample_results():
        return FileResponse(PROJECT_ROOT / "scan_results_scanme_nmap_org.json", media_type="application/json")

    return local_app


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(create_local_app(), host="127.0.0.1", port=8000, proxy_headers=False)
