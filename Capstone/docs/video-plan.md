# Recording plan — archived pre-recording notes

All three videos must be uploaded to YouTube as **Unlisted or Public**, never Private, with your face on camera and transcripts enabled. Put the corrected transcripts or their GitHub links in the repository. The opening disclosure below is a draft: update it after your real Purdue interaction and say only what you actually did.

**Opening statement for every video:** “I used OpenAI Codex to help adapt my Project 1 model, build and check the capstone app, and draft my documentation. I used Purdue GenAI Studio to review a sourced JNJ disclosure, and I independently checked that output.”

**Second opening statement:** “The analysis and committee decision are mine. This is educational work, not investment advice.”

For Video 3, show the **running app from the first frame** while saying both statements. Keep the camera view visible.

## Video 1 — How I built it with AI (maximum 6:00)

| Time | Demonstration / argument |
|---|---|
| 0:00–0:35 | Opening disclosures; identify Project 1 as the reused system and Project 2 as unused. |
| 0:35–1:40 | Show the Project 1 beta and Treasury problem, the dated Treasury correction, and the effect on WACC and DCF/share. |
| 1:40–2:40 | Explain why sector beta values are comparators and why the legacy 0.24 is still unverified. |
| 2:40–4:15 | Show the **actual** Purdue prompt, raw response, output guard, and independent SEC passage check. Describe one output you accepted, corrected, qualified, or rejected. Do not use the synthetic software-test output. |
| 4:15–5:30 | Explain how your judgment changed the investment and system recommendations; name what remains unresolved. |

## Video 2 — Technical overview (maximum 10:00)

| Time | Demonstration / argument |
|---|---|
| 0:00–0:35 | Opening disclosures and the local startup command. |
| 0:35–2:15 | Follow data through `jnj_project1_fcff.py` into `decision.py`: FCFF, WACC, DCF/share, dated price, margin of safety, and WACC +75 bp downside. |
| 2:15–3:30 | Show the AI call in `ai_review.py:call_purdue`, the validator in `ai_review.py:validate_output`, and the manual fallback. |
| 3:30–5:10 | Show server-side input bounds and the as-of guards; trigger one invalid WACC/terminal-growth combination and recover. |
| 5:10–6:40 | Run the tests and cold-run script. Explain the cross-component contradiction and the shared-date failure test. |
| 6:40–8:40 | Present the completed Locked Changed-Input Record: pre-run AI-off prediction commit, actual outputs, direction, decision effect, and reconciliation. |
| 8:40–9:30 | State limitations and reproducibility steps. |

## Video 3 — Committee presentation (maximum 8:00)

| Time | Demonstration / argument |
|---|---|
| 0:00–0:40 | **App already running on screen.** Say both opening statements with face visible. |
| 0:40–2:20 | Move a bounded JNJ growth driver, recalculate, show how valuation, margin, and downside change, then reset. |
| 2:20–3:20 | Select the sourced sector beta comparator and explain why it challenges initiation. Show the validated disclosure review and gate. |
| 3:20–5:20 | Recommend the JNJ action with conditions; explain the one-input downside and method disagreement without averaging methods. |
| 5:20–6:40 | Give the separate approve/revise/defer/reject recommendation for system decision use, and what the system cannot establish. |
| 6:40–7:40 | Name the evidence and thresholds that would reverse each recommendation; make the committee ask explicit. |

Verify the final durations, access settings, enabled transcripts, and corrected terms after upload. The manifest should contain YouTube links and timestamps, while every nonvideo location must be a GitHub link.
