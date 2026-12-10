# Capstone submission manifest

**Status:** video and transcript links are entered. Final audio review, access checks, and Brightspace submission remain. The December 10, 2026 Brightspace deadline is 11:59 PM Eastern. The [course checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md) and [submission architecture](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/PROJECT-SUBMISSION-ARCHITECTURE.md) define the bundle. Nonvideo locations are GitHub links; video locations are YouTube links.

| # | Manifest row | Location and status |
|---:|---|---|
| 1 | Research evolution / Editions A and B | Not required for the capstone. |
| 2 | Repository, README, runnable source, environment | [Capstone folder](https://github.com/breereim/Ticker/tree/main/Capstone); [README](https://github.com/breereim/Ticker/blob/main/Capstone/README.md); [requirements](https://github.com/breereim/Ticker/blob/main/Capstone/requirements.txt). |
| 3 | Visible executed output | [Frozen decision output](https://github.com/breereim/Ticker/blob/main/Capstone/docs/decision-output.md). |
| 4 | Decision memo | [decision-memo.md](https://github.com/breereim/Ticker/blob/main/Capstone/docs/decision-memo.md). |
| 5 | Validation and AI use, including locked record | [validation-and-ai-use.md](https://github.com/breereim/Ticker/blob/main/Capstone/docs/validation-and-ai-use.md); [immutable AI-off prediction commit](https://github.com/breereim/Ticker/commit/ff8a81a4fb62a6d8ca499723a721c60b7b1b9b5b). |
| 6 | Video 1 — build with AI, maximum 6:00 | [Capstone Video 1](https://youtu.be/3sUIZcGjdFA), 5:06. |
| 7 | Corrected Video 1 transcript | [transcript-video-1.txt](https://github.com/breereim/Ticker/blob/main/Capstone/transcript-video-1.txt) — final audio review pending. |
| 8 | Video 2 — technical overview, maximum 10:00 | [Capstone Video 2](https://youtu.be/IdEtfvmlGRQ), 8:05. |
| 9 | Corrected Video 2 transcript | [transcript-video-2.txt](https://github.com/breereim/Ticker/blob/main/Capstone/transcript-video-2.txt) — final audio review pending. |
| 10 | Video 3 — committee presentation, maximum 8:00 | [Capstone Video 3](https://youtu.be/OYCMYH9EaS8), 7:24; running app and face visible at opening. |
| 11 | Corrected Video 3 transcript | [transcript-video-3.txt](https://github.com/breereim/Ticker/blob/main/Capstone/transcript-video-3.txt) — final audio review pending. |
| 12 | Optional deployed output | Not used; the Python app runs locally. |
| 13 | Launch-post draft | [launch-post.md](https://github.com/breereim/Ticker/blob/main/Capstone/docs/launch-post.md). |
| 14 | Load-bearing AI component pointer | [ai_review.py — `assess`, `call_purdue`, `validate_output`](https://github.com/breereim/Ticker/blob/main/Capstone/ai_review.py); [validation evidence](https://github.com/breereim/Ticker/blob/main/Capstone/docs/validation-and-ai-use.md#in-app-generative-ai-and-guard). |

## Video evidence index

| Video | YouTube title and duration | Required moment and timestamp |
|---|---|---|
| 1 | Capstone Video 1, 5:06 | Opening statements 0:02–0:28; Project 1 reuse 0:28; real Purdue output 3:06 and evidence-label correction 3:23–3:36; two-part recommendation 4:15–4:31. |
| 2 | Capstone Video 2, 8:05 | Opening statements 0:02–0:27; code map 0:57; corporate-to-investment flow 1:32; cross-component test 4:32; locked run and causal correction 5:09–6:17; beta limitation 6:49. |
| 3 | Capstone Video 3, 7:24 | Running app and face visible 0:00; growth change and margin gate 1:08–1:49; invalid terminal-growth rejection 2:00–2:29; two-part recommendation 3:13–3:40; locked run 4:41–5:31; reversal conditions 5:36–6:42. |

## Final access and frozen-file check

- [ ] All three videos are Public or Unlisted, not Private, with face on camera and transcripts enabled.
- [ ] Review the transcript files against the recordings and attach or link them in Brightspace.
- [x] All three transcript files are present on GitHub under `Capstone/`.
- [ ] `docs/decision-memo.md`, `docs/validation-and-ai-use.md`, and `docs/launch-post.md` are attached to Brightspace as the same Markdown content in GitHub.
- [ ] Every linked GitHub page and YouTube video opens while signed out.
- [x] Video titles, durations, and timestamp indices are entered above from the recordings.
- [ ] The final action, system verdict, material figures, source dates, and AI disclosure agree across app output, memo, validation record, launch draft, videos, and transcripts.
- [ ] No API key, token, password, or `.env` file is in the repository or attachments.
