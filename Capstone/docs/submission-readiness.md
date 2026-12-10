# Capstone submission readiness

This page separates completed evidence from open work and decision limitations. The [course student checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md) and Brightspace header govern submission. The capstone is due December 10, 2026 at 11:59 PM Eastern.

## Completed and documented

- [x] Reused the Project 1 JNJ three-statement and FCFF engine in `jnj_project1_fcff.py`. The separate Project 1 and Project 2 folders were not changed; no Project 2 code is used.
- [x] Built a locally runnable Python web app that passes corporate valuation outputs to a margin-of-safety and one-input WACC downside decision layer. The app shows separate JNJ action and system-use recommendations.
- [x] Ran seven automated tests and a fresh-directory cold run, including a cross-component beta contradiction and shared-date failure. The run and checks are documented in `validation-and-ai-use.md` and `cold-run-log.md`.
- [x] I recorded the real Purdue API response, exact prompt, output guard, source check, and my challenge to the AI evidence label. The app now identifies the quoted evidence as text from my analyst summary, not a verbatim SEC quote.
- [x] I committed my AI-off changed-input prediction to GitHub before the designated WACC run. `validation-and-ai-use.md` records the commit, input change, observed outputs, decision effect, and correction to my causal explanation.
- [x] Checked the September 10 unadjusted JNJ price and ten-year Treasury rate, January 2026 sector-beta and ERP comparisons, and FY2025 SEC talc disclosure against dated sources on December 9, 2026. These checks are detailed in `validation-and-ai-use.md`; they do **not** verify JNJ's 0.24 beta.
- [x] I confirmed the 25% margin-of-safety and 15% modeled-downside thresholds and the two-part recommendation on December 6, 2026. These are committee policy choices, not observed facts or guarantees.
- [x] I uploaded three playable YouTube videos: [Video 1](https://youtu.be/3sUIZcGjdFA) at 5:06, [Video 2](https://youtu.be/IdEtfvmlGRQ) at 8:05, and [Video 3](https://youtu.be/OYCMYH9EaS8) at 7:24. All are within their respective time limits. I checked the local recordings: each shows my face at the opening, and Video 3 opens with the running app.
- [x] I prepared timestamped transcript files from the local recordings, corrected finance terms and file names against the app and scripts, and uploaded all three to GitHub under `Capstone/`. Matching `docs/captions-video-1.srt`, `docs/captions-video-2.srt`, and `docs/captions-video-3.srt` files are ready for YouTube Studio. I still need to review the transcripts against the audio.
- [x] Video 3 discusses the beta limitation, the selected numerical thresholds, and why the action remains watch/defer after a margin gate fails.
- [x] I documented Video 3's “about 80%” terminal-value statement as an imprecise spoken approximation; the analysis uses 87.2%. The Video 3 transcript preserves the spoken wording and marks the correction as editorial.

## Decision limitations that remain

- **JNJ-specific beta 0.24 is unverified.** Project 1 did not retain a named, dated provider or reproducible estimation method. The dated 0.91 healthcare-products and 0.98 pharmaceutical industry betas are sensitivity comparators, not validated JNJ replacements. At the frozen $266.35 price, the 0.24-beta base gives $359.78/share and a 25.97% margin of safety, while those sector-beta stresses give about $170.60 and $161.43/share. That reversal makes the favorable base margin unreliable as an initiation basis. Keep **WATCH / DEFER** for JNJ and **REVISE BEFORE DECISION USE** for the system until a dated JNJ beta or an explicitly justified proxy is accepted and the valuation and gates are rerun.
- The Purdue review classifies talc exposure as `ongoing`. The filing does not establish a bound on possible loss beyond amounts accrued. The AI result cannot estimate the loss, so the disclosure gate remains closed and also supports watch/defer.
- The model uses FY2025 opening balances for a September 2026 decision date. It does not establish an interim cash/debt bridge or current forecast accuracy. The 5% ERP, 4.5% debt-cost proxy, 3% terminal growth, and committee thresholds still require defense before decision use.
- **Course training-case reconciliation is not completed.** The published Week 3 answer is $27.4974/share, but its input set was not available locally. Do not describe this as a passed known-answer test. If the inputs become available, run and document the reconciliation or explain the missing evidence. It is an additional validation opportunity, not one of the capstone's seven base requirements.

## Submission work still open

- [ ] Refresh dated evidence if the decision date changes.
- [ ] Check the spoken and on-screen opening statements, visibility settings, and captions on YouTube. Videos 1 and 2 exposed automatic caption tracks when checked; Video 3 did not. Upload or enable Video 3 captions and attach or link the reviewed transcript files.
- [ ] Video 3 shows both required statements in the app at the opening, but its spoken opening does not repeat the ownership and education statement. Decide whether the visible statement satisfies the course instruction; rerecord if a spoken opening is required.
- [ ] Verify the manifest's GitHub and YouTube links while signed out. The caption files remain local for YouTube Studio.
- [ ] Attach the required Markdown files and transcripts in Brightspace and submit the manifest there.

The local environment has a Python interpreter at `..\.venv\Scripts\python.exe`. No YouTube upload or Brightspace submission is claimed by this checklist.
