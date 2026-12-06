AI use: OpenAI Codex helped adapt the Project 1 model, research source corrections, build the decision and validation code, and draft this memo. The app uses Purdue GenAI Studio for a guarded disclosure review; its real output and the student's initial judgment are recorded.

The analysis and the committee decision are mine; this is educational work, not investment advice.

# JNJ committee decision memo — working draft

**Security and horizon:** Johnson & Johnson common stock, 12-month decision horizon. **Frozen valuation and market reference:** September 10, 2026; $266.35/share. **Action:** **watch/defer initiation**. **System verdict:** **revise before decision use**. The student confirmed both calls and the investment thresholds on December 6, 2026. Dated source checks remain before submission.

## Why the attractive base value does not clear the decision

After correcting the Treasury maturity error, the reused five-year FCFF model gives a **$359.78/share** base value and **5.98% WACC** on the legacy 0.24 beta. At $266.35, `1 - price / base value` is **26.0%**. The student-selected investment rule asks for at least 25% base-case margin of safety and no more than 15% loss against a one-input downside. With only WACC increased by 75 basis points, value is **$285.39/share**, 7.2% above the frozen price. Both numerical gates pass on this input set.

The 25% rule is a policy buffer for valuation error, and the 15% rule limits the modeled loss in the specified WACC stress. These are explicit committee hurdles, not measured probabilities or guarantees. They do not absorb an unsupported beta or unquantified litigation exposure, so those risks remain separate gates.

Those passes are insufficient. The 0.24 beta has no named, dated provider or reproducible estimation method in Project 1. [NYU Stern's January 2026 U.S. industry table](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html) supplies a challenge, not a JNJ replacement: beta 0.91 for Healthcare Products and 0.98 for Drugs (Pharmaceutical). Holding other assumptions fixed, those beta choices imply **$170.60** and **$161.43/share**, respectively, both below the frozen price. The DCF also derives about 87% of enterprise value from its terminal value, which magnifies the WACC and growth judgment. The original stacked $205.80–$569.96 low/high cases are retained as historical Project 1 outputs, **not used by the new investment rule**.

The [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm) describes unresolved talc litigation, a remaining reserve, and possible loss beyond accruals that cannot be estimated. The app's AI review interprets a sourced capsule and must supply an exact evidence span. The guard rejects malformed output or a claim that the default capsule establishes a complete bound. The real Purdue review returned `ongoing`, so the disclosure gate stays closed. The student accepts that classification and notes that the reserve may still prove sufficient. The student challenged the AI's evidence support: its quoted words come from the analyst-written capsule, so the app now identifies them as a capsule quote and the memo cites the filing separately. The exact output and challenge are in [the validation record](validation-and-ai-use.md).

## Corporate-to-investment flow and contradiction

The corporate engine supplies five-year forecast FCFF, DCF/share, WACC, terminal-value share, and statement checks. The investment component consumes DCF/share and the *same* forecast FCFF under WACC +75 basis points, compares them with a dated observed price, and applies the student-selected gates. A lower revenue-growth path reduces both the base value and downside value; the test confirms the investment margin falls. The base numerical gates currently pass while the beta provenance and disclosure gates fail. The interface presents that contradiction to the committee rather than treating a positive DCF spread as an automatic buy.

In the [locked changed-input run](validation-and-ai-use.md#locked-changed-input-record--completed-december-6-2026), raising only WACC from its 5.98% displayed base to 6.48% lowered DCF/share from $359.78 to $306.66 and margin of safety from 25.97% to 13.14%. The 25% margin gate changed from pass to fail. The overall action remained WATCH / DEFER because other gates were already closed. The five projected cash flows were unchanged; the higher discount rate lowered their present value.

## Conditions that could reverse the calls

**JNJ action:** reconsider initiation only after the committee accepts a dated JNJ-specific beta estimate or explicitly adopts a sourced sector proxy, verifies the ERP and marginal debt-cost basis, refreshes the cash/debt bridge and product forecast, and obtains two consecutive quarters that support the replacement-medicine/MedTech bridge and normalized FCFF. Recompute the margin and single-input downside at a sourced, matching price date. A validated disclosure review must support a bounded cash-risk conclusion, with the underlying filing checked by the analyst. If a source-supported beta or new operating evidence moves value below the observed price, move from watch/defer to **do not initiate**.

**System verdict:** consider **approve for conditional decision use** only after the unresolved beta basis, dated-source reconciliation, source/date checks, and committee review of the thresholds are complete. The student's Purdue-output challenge, Locked Changed-Input Record, and clean run are documented in [the validation record](validation-and-ai-use.md). Keep **revise** if a material input remains unresolved; **defer** if a necessary course or filing source is temporarily unavailable; **reject** if the accounting engine or shared input checks cannot be repaired.

## What this system cannot establish

The frozen FY2025 opening balances do not establish current cash, debt, share count, or forecast accuracy at a later price date. Sector beta averages do not measure JNJ's own historical covariance. A 5% ERP is a judgment, with [Damodaran's 2025 implied ERP of 4.23%](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histimpl.html) used only as a dated comparison. A 4.5% note coupon is not necessarily the September 2026 marginal borrowing yield. A qualitative AI classification cannot quantify unaccrued litigation losses or replace analyst review. The student confirmed the 25% and 15% thresholds; they are policy choices, not empirically established loss limits.

The source correction, beta computations, and reuse boundary are documented in [the valuation input audit](valuation-input-audit.md), [the Project 1 accounting note](reused-project1/accounting-basis-and-normalization.md), and [the validation and AI-use record](validation-and-ai-use.md).
