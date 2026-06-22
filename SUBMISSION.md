# OriginaLayer — GenLayer Portal Submission

## Project links

- Frontend demo: [https://genlayer-submission-verifier.vercel.app/](https://genlayer-submission-verifier.vercel.app/)
- Demo video: [https://github.com/duclucky/genlayer-submission-verifier/blob/main/media/originalayer_demo.mp4](https://github.com/duclucky/genlayer-submission-verifier/blob/main/media/originalayer_demo.mp4)
- Repository video file: `media/originalayer_demo.mp4`
- Browser slideshow fallback: `media/demo_slides.html`
- GitHub repository: [https://github.com/duclucky/genlayer-submission-verifier](https://github.com/duclucky/genlayer-submission-verifier)
- Deployed contract address: `[DEPLOYED_CONTRACT_ADDRESS]`
- Deployment transaction hash: `[TRANSACTION_HASH]`
- Network: `[NETWORK]`

## One-line pitch

OriginaLayer is a browser-based submission readiness webapp that helps GenLayer builders identify missing proof, weak GenLayer fit, generic positioning, and duplicate risk before applying to missions, grants, or hackathons.

## What builders can do

A builder enters a project title, description, repository, demo, and category. OriginaLayer returns a judge-friendly review with:

- A 100-point readiness score
- Completeness, GenLayer fit, originality, and presentation breakdowns
- Low, medium, or high duplicate risk
- A clear submission verdict
- A prioritized recommendation for the next improvement

The webapp includes contrasting generic and GenLayer-native samples, making the value understandable in under two minutes.

## Problem

Builders often focus on implementation and discover submission gaps too late. A project may work but still lack inspectable evidence, a convincing reason to use GenLayer, meaningful differentiation, or a demo flow that judges can follow. Static checklists verify whether a field exists; they do not assess whether the project is credible or ecosystem-native.

## Solution

OriginaLayer acts as a pre-flight review before the official submission. It turns project evidence into structured signals that builders can understand and act on. The MVP is deliberately browser-first and dependency-free: judges can open it, load a sample, and see the full review flow without installing packages, connecting a wallet, or starting a server.

## Why GenLayer

Submission readiness is ultimately a subjective verification problem. Determining whether a project is original, whether external evidence supports its claims, and whether AI judgment is truly essential requires reasoning over natural language and unstructured web data.

A GenLayer Intelligent Contract can coordinate validator-mediated LLM assessment, inspect cited evidence, reach consensus on the review, and persist a meaningful on-chain state transition. Standard deterministic Solidity cannot perform that analysis meaningfully.

## MVP architecture

The browser webapp is the primary product surface. It contains the educational homepage, submission form, sample projects, score visualization, verdict, risk badge, and recommendation.

The supporting Python `SubmissionVerifier` class defines the intended project and review interfaces, in-memory state, and deterministic source-of-truth rubric. The browser mirrors this rubric only because the MVP intentionally has no server or API. Standard-library `unittest` cases support the contract logic.

Local Python tests are included and were run successfully: **7 tests, OK**. See `TESTING.md` for the command and environment note.

## Demo flow

1. Open the webapp and briefly explain the four scoring dimensions.
2. Load **Generic bounty app** and generate its review.
3. Highlight high duplicate risk, low GenLayer fit, and the corrective recommendation.
4. Load **Strong GenLayer-native verifier**.
5. Compare its evidence, score breakdown, low risk, and excellent verdict.
6. Explain how GenLayer consensus can replace deterministic keyword review in the production protocol.

## Current limitations

- The webapp uses deterministic text heuristics and does not fetch URLs.
- The browser mirrors the Python rubric rather than calling it through a server.
- Storage is in memory.
- The MVP is not yet connected to a deployed GenLayer Intelligent Contract.

## Roadmap

1. Validate the webapp workflow with GenLayer builders.
2. Port scoring state and review interfaces to an Intelligent Contract.
3. Add validator-mediated LLM judgment and cited web evidence.
4. Build semantic duplicate detection against ecosystem submissions.
5. Connect the webapp to verifiable on-chain reviews.
