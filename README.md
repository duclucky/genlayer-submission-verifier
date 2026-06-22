# OriginaLayer

**A browser-first submission readiness webapp for GenLayer builders.**

OriginaLayer helps builders find weak evidence, unclear GenLayer fit, generic positioning, and duplicate risk before submitting to a mission, grant, or hackathon. The main product is a standalone webapp that turns project details into an immediate, judge-friendly readiness review.

## The builder problem

A technically working project can still be a weak submission. Reviewers need to understand what is complete, why the product belongs on GenLayer, how it differs from familiar clones, and whether the demo proves the claim. Builders often discover those gaps after the deadline—or in judge feedback.

OriginaLayer moves that review earlier. It gives builders a structured second look while they can still improve the submission.

## The webapp experience

Open the webapp, describe a project, and receive:

- A **readiness score out of 100**
- **Completeness** analysis for repository, demo, docs, deployment, and test evidence
- **GenLayer fit** analysis for Intelligent Contracts, AI judgment, web evidence, and meaningful state
- **Originality** analysis for niche specificity and differentiation
- A separate **duplicate-risk** signal for common clone patterns
- A plain-language **verdict** and prioritized **recommendation**

Two built-in samples make the contrast easy to demonstrate:

- **Generic bounty app** shows high duplicate risk and weak GenLayer necessity.
- **Strong GenLayer-native verifier** shows specific evidence, differentiated value, and a credible Intelligent Contract use case.

## What the scores mean

| Signal | Weight | Question it answers |
| --- | ---: | --- |
| Completeness | 30 | Can a reviewer inspect, run, and understand the project? |
| GenLayer fit | 30 | Does the product genuinely require GenLayer-style reasoning and state? |
| Originality | 25 | Is it specific and differentiated from generic ecosystem clones? |
| Presentation | 15 | Are the pitch, architecture, demo flow, and roadmap clear? |

Duplicate risk is reported separately as `low`, `medium`, or `high`. The final verdict combines the score with originality and risk signals: `excellent_submission`, `ready_to_submit`, `needs_improvement`, `too_generic`, or `likely_duplicate`.

## Try the webapp

No installation, wallet, API, or server is required.

**Live demo:** [https://genlayer-submission-verifier.vercel.app/](https://genlayer-submission-verifier.vercel.app/)

1. Open the live demo above, or open `frontend/index.html` directly in Chrome, Edge, Firefox, or Safari.
2. Click **Generic bounty app**, then **Generate readiness review**.
3. Note the duplicate-risk badge, verdict, recommendation, and score breakdown.
4. Load **Strong GenLayer-native verifier** and compare the result.
5. Replace the sample with your own project details.

## Demo Flow

For a fast judge walkthrough:

1. Start at the hero and explain that OriginaLayer is a pre-flight review for GenLayer submissions.
2. Show how the 100-point rubric maps to completeness, GenLayer fit, originality, and presentation.
3. Load **Generic bounty app** and generate its high-risk, likely-duplicate result.
4. Load **Strong GenLayer-native verifier** and compare its evidence, low risk, and excellent verdict.
5. Close on the GenLayer path: validator-mediated LLM judgment, cited web evidence, and a consensus-backed review record.

Use `VIDEO_SCRIPT.md` for the polished two-minute narration and `VIDEO_RECORDING_GUIDE.md` for the exact manual recording sequence.

### Automated demo media

The generated, no-voiceover demo is available at `media/originalayer_demo.mp4`. It is a 120-second, 1920×1080 H.264 presentation covering the problem, product, generic and strong examples, GenLayer rationale, and closing pitch.

Regenerate it from the project root with:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\create_demo_video.ps1
```

The source storyboard and browser fallback remain available at `media/demo_storyboard.md` and `media/demo_slides.html`.

## Product architecture

```text
Browser product
├── frontend/index.html    Product page, education, form, and result view
├── frontend/styles.css   Responsive visual system
└── frontend/app.js       Interaction and demo scoring mirror

Supporting protocol reference
├── contracts/submission_verifier.py  Python scoring and in-memory state
└── tests/test_submission_verifier.py unittest behavior coverage
```

The browser is the MVP product surface. Python remains the source-of-truth reference for the intended contract interface and deterministic scoring rules. Since the webapp runs directly from disk with no server, `frontend/app.js` mirrors the rubric for demonstration. Any scoring change should be made in Python first, then synchronized to JavaScript.

## Why GenLayer underneath

Keyword scoring is useful for a transparent MVP, but real submission review is subjective. Originality, ecosystem fit, repository evidence, and whether AI reasoning is genuinely necessary cannot be established by ordinary deterministic Solidity.

A production GenLayer Intelligent Contract can evaluate natural language and cited web evidence, coordinate validator-mediated LLM judgments, and record consensus-backed review state. The current Python class proves the interface and review shape without introducing SDK or deployment complexity before the product experience is validated.

## GenLayer Integration Notes

OriginaLayer is currently a browser-first MVP. `contracts/submission_verifier.py` is the stable local reference for project storage, deterministic scoring, and structured review output. `contracts/submission_verifier_genlayer.py` is a separate GenLayer adaptation draft showing where persistent storage, public write/view methods, AI review, web verification, and the on-chain review record belong.

The draft deliberately avoids unverified SDK imports and decorators. Final integration and deployment should be completed from a current official template in GenLayer Studio or the GenLayer CLI. Before submission, record the target **network**, deployed **contract address**, and deployment **transaction hash**.

## Supporting validation

The project uses Python's standard-library `unittest` only. The local suite was run successfully from the project root:

```powershell
py -m unittest discover -s tests -p "test_*.py" -v
```

Result: **Ran 7 tests — OK.** See `TESTING.md` for the verification record and alternative Python commands.

## Current limitations

- The browser does not call Python; it uses a synchronized demo copy of the rubric.
- URLs are not fetched or verified.
- Keyword heuristics can be gamed and cannot prove originality.
- Python state is in memory and disappears when the process ends.
- There is no wallet, SDK, deployed contract, crawler, API, or on-chain consensus yet.

## Roadmap

1. Validate the webapp and scoring model with GenLayer builders.
2. Port the review interface and state to a GenLayer Intelligent Contract.
3. Add validator-mediated LLM assessment with cited web evidence.
4. Compare projects against an ecosystem index for semantic duplicate detection.
5. Connect the browser product to deployed, verifiable review results.

## Submission checklist

Before publishing, replace the placeholders in `SUBMISSION.md` with the real GitHub repository, demo video, deployed contract address, transaction hash, network, and hosted frontend URL.
