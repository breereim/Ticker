AI use: OpenAI Codex helped adapt the Project 1 code, identify and document the Treasury correction, build tests, and draft this record. The app's in-system generative-AI route is Purdue GenAI Studio; a real API response is recorded below, and the student's judgment of it is pending.

The analysis and the committee decision are mine; this is educational work, not investment advice.

# Validation and AI-use record — working draft

## Provenance and reuse

The frozen decision date is September 10, 2026. FY2025 JNJ filing figures and the five-year corporate model come from Project 1's `jnj_project1_fcff.py`; the local HTTP app pattern comes from Project 1's `jnj_valuation_app.py`. `decision.py`, `ai_review.py`, the integrated interface, and capstone tests are new. No Project 2 code, ETF data, or foundation mandate is used. Historical Project 1 research copied into `docs/reused-project1/` supports opening figures and the model's accounting basis. [The SEC FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm) is the primary filing source. [The Treasury daily table](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?page=30&type=daily_treasury_yield_curve) and [NYU Stern January 2026 beta table](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html) support the WACC challenge in `valuation-input-audit.md`.

| Project 1 basis | Capstone change | Why / attribution |
|---|---|---|
| 4.84% labeled ten-year Treasury | 4.95% ten-year Treasury on September 10, 2026 | Source-table maturity correction found during AI-assisted audit; student must verify the source before final submission. |
| Beta 0.24, unnamed provider | Retained but flagged unverified; dated 0.91/0.98 sector comparison added | Professor feedback challenged beta; NYU Stern supplies pre-valuation sector comparators, not a JNJ-specific beta. |
| Stacked low/high scenarios | One-input WACC +75 bp downside supplies investment gate | Professor feedback called for causal cases. The original stacked outputs remain historical and do not set the capstone action. |
| Valuation dashboard with conditional prose action | Corporate outputs feed explicit investment gates and a separate system verdict | Capstone integration requirement; draft thresholds remain a student decision. |

## Executed checks

On December 2, 2026, `python -m unittest discover -s tests -v` ran **seven passing tests**: corporate revenue growth change flows into the margin and downside, sector beta reprices the same cash flows, direct API input cannot bypass the driver bounds, invalid shared price date fails, a future-dated disclosure cannot enter the frozen decision, a contradictory bounded AI output is rejected, and AI status changes the action in a **synthetic $100-price case** where the other gates clear. The $100 price is test data, not a JNJ market observation.

On December 1, 2026, the local HTTP app returned **$359.78/share** at the frozen base and **$349.15/share** after the five annual revenue-growth rates were each lowered by one percentage point. The app still returned **WATCH / DEFER**, consistent with beta and disclosure gates remaining closed. A pasted manual JSON test classified the default disclosure `ongoing` and passed schema/evidence validation. That test JSON was constructed for software validation; it is **not a real model output** and does not satisfy the capstone AI challenge requirement.

The reused engine's opening-balance, forecast balance-sheet, cash tie, minimum-cash, EV-to-equity, and DCF monotonicity checks still run. The September 10 ten-year rate correction moves the legacy-beta WACC from 5.88% to 5.98% and DCF/share from $372.95 to $359.78. The sector beta stress produces $170.60 and $161.43/share. All of these are model outputs, not sourced market facts.

On December 3, 2026, `python cold_run.py` passed a fresh-temporary-directory check in Python isolated mode: engine startup, app HTML and frozen decision, corporate-to-investment revenue change, sector-beta contradiction, and deliberate invalid WACC/terminal-growth rejection. The dated result is in [cold-run-log.md](cold-run-log.md). The cold run did not call Purdue; the separate real API response is recorded below. The [generated frozen output](decision-output.md) shows the material model and decision results, including the saved Purdue classification, without running the app.

**Pending validation:** reconcile the course Week 3 training-case answer of **27.4974/share** using its published inputs (those inputs are absent locally); obtain an independently dated JNJ beta or defend the sector choice; verify the price source and as-of matching; and complete the Locked Changed-Input Record below. The real AI-output challenge is documented above.

## In-app generative AI and guard

The load-bearing function is **`ai_review.py:assess`**, which calls **`ai_review.py:call_purdue`** through the [Purdue GenAI Studio chat-completions API](https://docs.rcac.purdue.edu/services/genai/api/). It asks a language model to interpret whether a sourced legal-disclosure capsule establishes a bound on future litigation cash exposure. Code alone cannot reliably resolve that qualitative filing interpretation. The result enters `decision.py:evaluate_decision` as the `disclosure_risk_bounded` gate. Without a validated `bounded` result, that gate stays closed. The code never lets the model change cash flows, beta, WACC, price, or the policy thresholds.

The guard in **`ai_review.py:validate_output`** requires exactly three string fields (`status`, `evidence`, `reason`), an allowed status, a short exact quote from the supplied capsule, a bounded reason length, and rejection of `bounded` when the default disclosure says loss beyond accrual cannot be estimated. The app requires an SEC HTTPS source URL and a filing date; **the analyst must still open and compare the filing passage**. A failed API call leaves the gate closed and exposes the manual protocol.

On December 3, 2026, Codex checked the [SEC FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm): Note 19 reports the roughly $7 billion reserve reversal, roughly $3.4 billion remaining reserve, return to tort litigation, and trials scheduled for 2026 and later; the auditor's talc discussion says management cannot estimate possible loss beyond amounts accrued. The filing is signed February 11, 2026, matching the app's source date. This checks the research capsule's factual basis; it does not replace the student's independent evaluation of an actual Purdue response.

Default exact prompt from `ai_review.py:exact_prompt` (the app regenerates this when the capsule changes):

```text
You are an analyst reviewing only the supplied JNJ disclosure capsule. Classify whether future litigation cash exposure is bounded by the stated reserve for purposes of an initiation gate. Do not forecast a dollar amount, recommend a trade, or use outside knowledge. Return one JSON object only, with exactly these string keys: status, evidence, reason. status must be bounded, ongoing, or unclear. evidence must be an exact contiguous quote from the supplied capsule, 8 to 160 characters. reason must be at most 280 characters and explain the classification. If the capsule does not establish a bound, do not choose bounded.

CAPSULE:
JNJ's FY2025 filing says a proposed bankruptcy resolution for talc claims was dismissed, after which the company reversed about $7 billion of a previous reserve. At fiscal year end it reported about $3.4 billion in remaining talc reserves for settlements, defense, and other costs. It returned to the tort system, with ovarian-cancer trials scheduled in 2026 and beyond. The filing says potential loss beyond amounts accrued cannot be estimated. This is a paraphrased research capsule from Note 19 and the auditor's talc discussion; consult the linked filing for context.
```

## Real Purdue API response and challenge

On December 3, 2026, the student ran the app's **Review with Purdue API** action with model `gpt-oss:120b` and pasted the displayed response into this conversation. The actual API call time was not recorded; Codex received the pasted response by **17:33:45 UTC**. The exact prompt is shown above and is generated by `ai_review.py:exact_prompt` from the default capsule. The [unedited response](purdue-response-2026-12-03.json) was:

```json
{
  "status": "ongoing",
  "evidence": "potential loss beyond amounts accrued cannot be estimated.",
  "reason": "The filing states the company cannot estimate loss beyond the accrued reserves, indicating that future litigation cash exposure may exceed the $3.4 billion reserve and is not bounded."
}
```

**Guard verdict:** passed the app's JSON schema, exact-span, and contradiction checks; `ongoing` keeps the `disclosure_risk_bounded` investment gate closed. **Codex source check:** the [SEC FY2025 10-K](https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm), Note 19 and the auditor's talc discussion, supports the reserve and unresolved-loss interpretation. The `evidence` string is an exact quote from the **paraphrased capsule**, not a verbatim SEC filing quote.

**Student judgment and countercheck, December 3, 2026:** “I agree with the Purdue API output becasue lawsuits can be unprdictable. The $3.4 billion in reserve may be enough to cover the cost be we will not know until everything is settled.” The student correctly limits the meaning of “may exceed”: the reserve could also suffice. The model itself used “may,” not “will,” so this is an accepted output with a careful interpretation. On its own, this may be graded as **validation rather than the required challenge or correction**.

**Student's direct filing check, December 3, 2026:** “I belive it supports my conclusion becasue it says that they cannot estimate what the legal cost are becasue there are many complex factors that determine what the cost will be.” This matches the [SEC filing's talc audit discussion](https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm), which says possible loss beyond amounts accrued cannot be estimated and lists factors that make the assessment uncertain. The student's judgment is to accept `ongoing` while resisting a prediction of a specific loss above the reserve.

**Student-owned challenge and correction, confirmed December 3, 2026:** The student agreed to challenge the AI output's evidentiary support. Purdue's `evidence` field quotes the analyst-written capsule exactly, but that text is **not** a verbatim line from the SEC filing. The student checked the filing's talc discussion and found independent support for the substantive conclusion. The student therefore accepts `ongoing` but corrects how the evidence is presented: the app now labels the AI evidence as a *capsule quote* and directs the reader to check the filing separately. The student's further condition is that “may exceed” not be treated as a prediction that costs will exceed the reserve. The raw Purdue response above is preserved unchanged. This is a challenge to source support and presentation, not a claim that the AI selected the wrong category.

## Locked Changed-Input Record — student-owned, pending

The student must turn AI assistance **off**, write a directional prediction with old/new input values and units, expected base/downside/action changes, and timestamp it in [locked-prediction.md](locked-prediction.md). Commit that prediction to GitHub **before** making the designated run. Then preserve the immutable pre-run commit URL, actual before/after outputs, decision effect, reconciliation, and any failure diagnosis here. This file intentionally contains **no AI-authored prediction or invented commit**. An exploratory beta audit or automated test does not satisfy the locked record.

The prepared one-input test changes WACC from its displayed 5.98% base to 6.48%, with other inputs fixed. These values identify the test only; the directional prediction belongs to the student and must be written before the run.

## Limits

The model combines a September 2026 decision date with FY2025 opening cash/debt because a sourced interim bridge has not yet been incorporated. A later observed price does not refresh the DCF's operating forecast or capital weights; the app closes the date-alignment gate. The 0.24 JNJ beta remains unverified; sector betas represent different companies. The 5% ERP, 4.5% debt coupon proxy, 3% terminal growth, and draft 25%/15% investment thresholds require defense. About 87% of enterprise value is terminal value. AI disclosure classification cannot quantify legal loss. No live allocation or trade is authorized by this educational app.
