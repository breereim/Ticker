AI use: OpenAI Codex helped me adapt the Project 1 model, build the decision and validation code, research source corrections, and draft these documents. The app uses Purdue GenAI Studio for a guarded disclosure review; I recorded its real output and my initial judgment.

The analysis and the committee decision are mine; this is educational work, not investment advice.

# JNJ integrated decision workbench

**Committee action:** watch/defer JNJ. **System verdict:** revise before decision use. I confirmed both recommendations and the 25% margin and 15% downside gates on December 6, 2026. The frozen analysis uses JNJ common stock, the September 10, 2026 $266.35/share price, FY2025 filing-based starting balances, and a five-year FCFF DCF. A newer price can be entered with its date as a scenario, but the app marks a price/valuation date mismatch and will not treat that as a current investment decision.

## Start the Python web app

Python 3.10 or newer is required. No packages need installing. From this `Capstone` folder:

```powershell
python app.py
```

Open <http://127.0.0.1:8765> if the browser does not open automatically. To use another port, set `CAPSTONE_PORT`. The app runs locally; it sends a request to Purdue only when **Review with Purdue API** is selected.

1. Select the beta basis. The legacy 0.24 JNJ estimate is unverified; the 0.91 and 0.98 values are dated sector averages and require an explicit modeling judgment.
2. Change the dated price or bounded corporate drivers, select **Recalculate**, and read the valuation, +75-basis-point WACC downside, and investment gates together.
3. Review the sourced disclosure capsule. With `GENAI_API_KEY` set in your environment, select **Review with Purdue API**. The app displays the unedited response and model name below the review; copy them into the validation record with the exact prompt, run time, and your SEC check. The default model is `gpt-oss:120b`; set `GENAI_MODEL` to an ID available to your Purdue account if needed. Never put the key in a file or commit it.
4. If the API fails, open the **Manual protocol**, copy the exact displayed prompt to Purdue GenAI Studio, paste the *unedited* JSON output into the app, and select **Validate pasted output**. Record the prompt, output, model, date, and your independent source check in `docs/validation-and-ai-use.md`.
5. Select **Reset base** to restore the frozen price and model inputs. A terminal-growth setting at or above WACC should fail visibly.

## What passes between components

The reused Project 1 pro-forma and FCFF engine in `jnj_project1_fcff.py` produces five-year FCFF, per-share valuation, WACC, and accounting checks. `decision.py` consumes those outputs, computes `margin of safety = 1 - observed price / DCF value`, and reruns the *same forecast* at WACC +75 basis points for a single-input downside value. It applies my 25% minimum margin and 15% maximum downside-loss gates. `ai_review.py` asks Purdue to interpret a sourced litigation disclosure; code checks its JSON and exact evidence span before the classification enters the decision gate. Invalid or absent review keeps that gate closed.

The app shows an action for JNJ and a separate verdict on the system. The price date, beta basis, source review, and accounting checks can block action even when the base DCF appears attractive. The sector beta comparisons are source-based stress cases, not JNJ-specific estimates. They sharply lower the DCF, as documented in [the valuation input audit](docs/valuation-input-audit.md).

The [frozen decision output](docs/decision-output.md) records the material inputs, gate results, and two-part recommendation without requiring the app to run. Regenerate it with `python decision_report.py` after changing the model or decision rules. The [submission manifest](submission-manifest.md) links the evidence bundle.

## Reuse and repair disclosure

- **Reused from Project 1:** `jnj_project1_fcff.py` (three-statement pro-forma, FCFF DCF, source-defined opening balances, checks, and sensitivities), and the local HTTP-app pattern from `jnj_valuation_app.py`. Key historical research and accounting documents are copied into `docs/reused-project1/`.
- **Repaired:** the September 10 Treasury ten-year input (4.95%, correcting a seven-year/ten-year mix-up), the WACC grid's base row, source labels for beta/ERP, and explicit warning about the unverified legacy beta. The former stacked low/high cases remain in the reused engine as labeled historical outputs; the new investment downside uses one WACC move only.
- **New for capstone:** `decision.py`, `ai_review.py`, `app.py`, `index.html`, and `tests/test_capstone.py`. No Project 2 code, ETF data, or foundation mandate is used.

## Validate

```powershell
python -m unittest discover -s tests -v
```

The seven tests include a corporate-to-investment changed-input response, beta repricing, direct API driver bounds, invalid and future-dated shared inputs, an AI-output rejection, and a synthetic case where the AI classification changes the action. I document the results and remaining evidence in `docs/validation-and-ai-use.md`.

## Decision limits and next evidence

This working build cannot establish a JNJ-specific beta at the frozen date, current JNJ cash/debt from the FY2025 opening bridge, or unaccrued litigation cash costs. My 5% ERP and investment thresholds remain open to committee challenge. The system verdict stays **revise** on the frozen base. I completed the [AI-off prediction](docs/locked-prediction.md) and committed it before the designated WACC run; I recorded the results and reconciliation in [the validation record](docs/validation-and-ai-use.md). I uploaded [Video 1](https://youtu.be/3sUIZcGjdFA), [Video 2](https://youtu.be/IdEtfvmlGRQ), and [Video 3](https://youtu.be/OYCMYH9EaS8). Timestamped [Video 1](transcript-video-1.txt), [Video 2](transcript-video-2.txt), and [Video 3](transcript-video-3.txt) transcripts are on GitHub. I still need to complete my final audio review.

Use [submission readiness](docs/submission-readiness.md) to track the remaining evidence and final access checks.
