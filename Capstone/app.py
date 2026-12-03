"""Local JNJ committee web app, adapted from Project 1's HTTP dashboard.

Run: python app.py; then visit http://127.0.0.1:8765 .
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from math import isfinite
import os
from pathlib import Path
import secrets
from threading import Timer
from urllib.parse import urlparse
import webbrowser

from ai_review import DISCLOSURE, SOURCE_DATE, SOURCE_URL, assess, exact_prompt
from decision import evaluate_decision
from jnj_project1_fcff import BASE_ASSUMPTIONS, MARKET_PRICE, calculate_wacc, evaluate_model

ROOT = Path(__file__).resolve().parent
HTML = ROOT / "index.html"
REVIEWS: dict[str, dict] = {}


def validate_drivers(drivers: dict) -> dict:
    """Apply the same limits on direct API input as the visible controls."""
    if set(drivers) - {"revenue_growth", "wacc", "terminal_growth"}:
        raise ValueError("Only the exposed revenue, WACC, and terminal-growth drivers are adjustable.")
    clean = {}
    if "revenue_growth" in drivers:
        path = drivers["revenue_growth"]
        if not isinstance(path, list) or len(path) != 5:
            raise ValueError("Revenue growth must have five annual values.")
        path = [float(value) for value in path]
        if not all(isfinite(value) for value in path):
            raise ValueError("Revenue growth values must be finite.")
        shifts = [value - base for value, base in zip(path, BASE_ASSUMPTIONS["revenue_growth"])]
        if abs(shifts[0]) > .0100001 or any(abs(shift - shifts[0]) > 1e-8 for shift in shifts):
            raise ValueError("Revenue growth must be a parallel shift within ±1 percentage point.")
        clean["revenue_growth"] = path
    for key, lower, upper in (("wacc", .045, .11), ("terminal_growth", .015, .08)):
        if key in drivers:
            value = float(drivers[key])
            if not isfinite(value) or not lower <= value <= upper:
                raise ValueError(f"{key} is outside the documented control bounds.")
            clean[key] = value
    return clean


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def send_json(self, status: int, item: dict):
        self.send_body(status, json.dumps(item).encode("utf-8"), "application/json")

    def send_body(self, status: int, body: bytes, content_type: str):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_payload(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if not 0 < length <= 32000:
            raise ValueError("Request body must be 1 to 32000 bytes.")
        payload = json.loads(self.rfile.read(length))
        if not isinstance(payload, dict):
            raise ValueError("Expected a JSON object.")
        return payload

    def do_GET(self):
        route = urlparse(self.path).path
        if route in ("/", "/index.html"):
            self.send_body(200, HTML.read_bytes(), "text/html; charset=utf-8")
        elif route == "/api/state":
            model = evaluate_model()
            decision = evaluate_decision(model, price=MARKET_PRICE,
                                         price_date="2026-09-10",
                                         beta_basis_documented=False)
            decision["beta_basis"] = "legacy"
            self.send_json(200, {"model": model, "decision": decision,
                                 "disclosure": DISCLOSURE, "source_url": SOURCE_URL,
                                 "source_date": SOURCE_DATE,
                                 "ai_prompt": exact_prompt()})
        else:
            self.send_json(404, {"error": "Not found."})

    def do_POST(self):
        route = urlparse(self.path).path
        try:
            payload = self.read_payload()
            if route == "/api/evaluate":
                drivers = payload.get("drivers", {})
                if not isinstance(drivers, dict):
                    raise ValueError("Drivers must be a JSON object.")
                drivers = dict(drivers)
                beta_basis = payload.get("beta_basis", "legacy")
                beta_by_basis = {"legacy": None, "healthcare_products": 0.91,
                                 "pharmaceutical": 0.98}
                if beta_basis not in beta_by_basis:
                    raise ValueError("Unknown beta basis.")
                if beta_basis != "legacy":
                    beta = beta_by_basis[beta_basis]
                    drivers["wacc"] = calculate_wacc(BASE_ASSUMPTIONS["tax_rate"], beta=beta)["wacc"]
                drivers = validate_drivers(drivers)
                model = evaluate_model(drivers)
                review_id = payload.get("review_id")
                review = REVIEWS.get(review_id) if isinstance(review_id, str) else None
                decision = evaluate_decision(
                    model, price=float(payload.get("price", MARKET_PRICE)),
                    price_date=payload.get("price_date", "2026-09-10"),
                    ai_review=review, beta_basis_documented=beta_basis != "legacy",
                )
                decision["beta_basis"] = beta_basis
                self.send_json(200, {"model": model, "decision": decision,
                                     "ai_review": review})
            elif route == "/api/ai-review":
                review = assess(
                    disclosure=payload.get("disclosure", DISCLOSURE),
                    source_url=payload.get("source_url", SOURCE_URL),
                    source_date=payload.get("source_date", SOURCE_DATE),
                    manual_output=payload.get("manual_output"),
                )
                review_id = secrets.token_hex(12)
                REVIEWS[review_id] = review
                self.send_json(200, {"review_id": review_id, "review": review})
            elif route == "/api/prompt":
                disclosure = payload.get("disclosure", DISCLOSURE)
                if not isinstance(disclosure, str) or not 80 <= len(disclosure) <= 3000:
                    raise ValueError("Disclosure must contain 80 to 3000 characters.")
                self.send_json(200, {"prompt": exact_prompt(disclosure)})
            else:
                self.send_json(404, {"error": "Not found."})
        except (ValueError, TypeError, AssertionError, RuntimeError) as exc:
            self.send_json(400, {"error": str(exc)})
        except OSError as exc:
            self.send_json(503, {"error": f"AI service unavailable: {exc}"})


if __name__ == "__main__":
    host = "127.0.0.1"
    port = int(os.environ.get("CAPSTONE_PORT", "8765"))
    print(f"JNJ capstone app: http://{host}:{port}")
    print("Press Ctrl+C to stop. Purdue calls occur only when AI review is requested.")
    if os.environ.get("CAPSTONE_OPEN_BROWSER", "1") != "0":
        Timer(0.5, lambda: webbrowser.open(f"http://{host}:{port}")).start()
    ThreadingHTTPServer((host, port), Handler).serve_forever()
