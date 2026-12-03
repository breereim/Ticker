"""Fresh-directory app and engine smoke check; writes a dated evidence log."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
FILES = ("app.py", "index.html", "jnj_project1_fcff.py", "decision.py", "ai_review.py")


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def request(url: str, payload: dict | None = None) -> tuple[int, dict | str]:
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = Request(url, data=data, headers={"Content-Type": "application/json"} if data else {})
    try:
        with urlopen(req, timeout=5) as response:
            raw = response.read().decode("utf-8")
            return response.status, json.loads(raw) if "json" in response.headers.get("Content-Type", "") else raw
    except HTTPError as exc:
        return exc.code, json.loads(exc.read())


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="jnj-capstone-") as temp:
        folder = Path(temp)
        for name in FILES:
            shutil.copy2(ROOT / name, folder / name)
        engine = subprocess.run(
            [sys.executable, "-I", "-B", "-c",
             "import runpy,sys;sys.path.insert(0,'.');runpy.run_path('jnj_project1_fcff.py',run_name='__main__')"],
            cwd=folder, capture_output=True, text=True, check=False,
        )
        if engine.returncode:
            raise AssertionError(engine.stdout + engine.stderr)
        port = free_port()
        env = os.environ | {"CAPSTONE_OPEN_BROWSER": "0", "CAPSTONE_PORT": str(port)}
        server = subprocess.Popen(
            [sys.executable, "-I", "-B", "-c",
             "import runpy,sys;sys.path.insert(0,'.');runpy.run_path('app.py',run_name='__main__')"],
            cwd=folder, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
        )
        try:
            url = f"http://127.0.0.1:{port}"
            for _ in range(50):
                try:
                    status, initial = request(url + "/api/state")
                    if status == 200:
                        break
                except OSError:
                    time.sleep(.1)
            else:
                raise AssertionError("Fresh app did not start.")
            assert abs(initial["decision"]["base_value"] - 359.7803241471691) < .01
            assert initial["decision"]["action"] == "WATCH / DEFER"
            status, html = request(url)
            assert status == 200 and "JNJ committee decision workbench" in html
            status, changed = request(url + "/api/evaluate", {
                "drivers": {"revenue_growth": [.04, .03, .03, .025, .02]},
                "price": 266.35, "price_date": "2026-09-10", "beta_basis": "legacy",
            })
            assert status == 200 and changed["decision"]["base_value"] < initial["decision"]["base_value"]
            status, sector = request(url + "/api/evaluate", {
                "drivers": {}, "price": 266.35, "price_date": "2026-09-10",
                "beta_basis": "healthcare_products",
            })
            assert status == 200
            assert abs(sector["decision"]["base_value"] - 170.60) < .01
            assert "base_margin_at_least_draft_minimum" in sector["decision"]["failed_gates"]
            status, invalid = request(url + "/api/evaluate", {
                "drivers": {"wacc": .05, "terminal_growth": .06},
                "price": 266.35, "price_date": "2026-09-10", "beta_basis": "legacy",
            })
            assert status == 400 and "below WACC" in invalid["error"]
        finally:
            server.kill()
            server.wait(timeout=5)
            if server.stderr:
                server.stderr.close()
    log = (
        "# Cold-run log\n\n"
        f"- UTC: {datetime.now(timezone.utc).isoformat()}\n"
        "- Environment: fresh temporary directory, Python isolated mode, no installed packages.\n"
        "- Engine: PASS; app startup and HTML: PASS; frozen decision: PASS.\n"
        "- Corporate-to-investment growth change: PASS; sector-beta contradiction: PASS; invalid WACC/growth rejection: PASS.\n"
        "- Purdue API: not exercised (no GENAI_API_KEY available).\n"
    )
    (ROOT / "docs" / "cold-run-log.md").write_text(log, encoding="utf-8")
    print("PASS: fresh-directory engine and app; log written to docs/cold-run-log.md")


if __name__ == "__main__":
    main()
