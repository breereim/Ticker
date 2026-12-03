"""Guarded Purdue GenAI Studio disclosure interpretation.

The AI supplies a qualitative litigation-cash-risk classification. Code
validates its schema and source quote; the AI cannot set prices or WACC.
"""

import json
import os
from datetime import date
from urllib.request import Request, urlopen
from urllib.parse import urlparse

API_URL = "https://genai.rcac.purdue.edu/api/chat/completions"
DEFAULT_MODEL = "gpt-oss:120b"
SOURCE_URL = "https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm"
SOURCE_DATE = "2026-02-11"
DISCLOSURE = (
    "JNJ's FY2025 filing says a proposed bankruptcy resolution for talc claims "
    "was dismissed, after which the company reversed about $7 billion of a "
    "previous reserve. At fiscal year end it reported about $3.4 billion in "
    "remaining talc reserves for settlements, defense, and other costs. It "
    "returned to the tort system, with ovarian-cancer trials scheduled in "
    "2026 and beyond. The filing says potential loss beyond amounts accrued "
    "cannot be estimated. This is a paraphrased research capsule from Note 19 "
    "and the auditor's talc discussion; consult the linked filing for context."
)


def exact_prompt(disclosure: str = DISCLOSURE) -> str:
    return (
        "You are an analyst reviewing only the supplied JNJ disclosure capsule. "
        "Classify whether future litigation cash exposure is bounded by the stated "
        "reserve for purposes of an initiation gate. Do not forecast a dollar amount, "
        "recommend a trade, or use outside knowledge. Return one JSON object only, "
        "with exactly these string keys: status, evidence, reason. status must be "
        "bounded, ongoing, or unclear. evidence must be an exact contiguous quote "
        "from the supplied capsule, 8 to 160 characters. reason must be at most "
        "280 characters and explain the classification. If the capsule does not "
        "establish a bound, do not choose bounded.\n\nCAPSULE:\n" + disclosure
    )


def validate_output(raw: str, disclosure: str = DISCLOSURE) -> dict:
    try:
        item = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError("AI response is not a single JSON object.") from exc
    if not isinstance(item, dict) or set(item) != {"status", "evidence", "reason"}:
        raise ValueError("AI response must have exactly status, evidence, and reason.")
    if any(not isinstance(item[key], str) for key in item):
        raise ValueError("Every AI response field must be text.")
    if item["status"] not in {"bounded", "ongoing", "unclear"}:
        raise ValueError("AI status is outside the allowed categories.")
    if not 8 <= len(item["evidence"]) <= 160 or item["evidence"] not in disclosure:
        raise ValueError("AI evidence is not an exact short span of the supplied capsule.")
    if not item["reason"].strip() or len(item["reason"]) > 280:
        raise ValueError("AI reason is empty or too long.")
    # A deterministic contradiction guard, not a substitute for human review.
    if item["status"] == "bounded" and "cannot be estimated" in disclosure.lower():
        raise ValueError("AI marked exposure bounded despite the capsule's unestimated-loss statement.")
    return item


def call_purdue(disclosure: str = DISCLOSURE) -> tuple[str, str]:
    key = os.environ.get("GENAI_API_KEY")
    if not key:
        raise RuntimeError("GENAI_API_KEY is absent. Use the documented manual protocol.")
    model = os.environ.get("GENAI_MODEL", DEFAULT_MODEL)
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": exact_prompt(disclosure)}],
        "stream": False,
    }).encode("utf-8")
    request = Request(API_URL, data=body, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"
    }, method="POST")
    with urlopen(request, timeout=120) as response:
        payload = json.load(response)
    if not isinstance(payload, dict) or not payload.get("choices"):
        raise RuntimeError("Purdue API returned no choices; retry later or use manual protocol.")
    raw = payload["choices"][0]["message"]["content"]
    if not isinstance(raw, str):
        raise RuntimeError("Purdue API returned non-text content.")
    return raw, model


def assess(*, disclosure: str = DISCLOSURE, source_url: str = SOURCE_URL,
           source_date: str = SOURCE_DATE,
           manual_output: str | None = None) -> dict:
    if not isinstance(disclosure, str) or not 80 <= len(disclosure) <= 3000:
        raise ValueError("Disclosure must contain 80 to 3000 characters.")
    parsed = urlparse(source_url)
    if parsed.scheme != "https" or parsed.hostname not in {"www.sec.gov", "sec.gov"}:
        raise ValueError("Disclosure source must be an SEC HTTPS filing URL.")
    try:
        filed = date.fromisoformat(source_date)
    except (TypeError, ValueError) as exc:
        raise ValueError("Disclosure source date must be YYYY-MM-DD.") from exc
    if filed > date.today():
        raise ValueError("Disclosure source date cannot be in the future.")
    if manual_output is None:
        raw, model = call_purdue(disclosure)
        route = "Purdue GenAI Studio API"
    else:
        raw, model = manual_output, "manual protocol: record actual model and date separately"
        route = "manual protocol"
    item = validate_output(raw, disclosure)
    return {**item, "route": route, "model": model, "raw": raw,
            "source_url": source_url, "source_date": source_date,
            "disclosure": disclosure}
