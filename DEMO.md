# OriginaLayer — 2-Minute Webapp Demo

## 0:00–0:18 — Lead with the builder problem

Show the homepage hero.

“A working project is not automatically a strong GenLayer submission. Builders can reach the deadline with missing proof, weak ecosystem fit, or an idea that looks like another clone. OriginaLayer is a browser-based pre-flight check that catches those issues before judges do.”

## 0:18–0:32 — Explain the product

Scroll through **How it works** and the scoring cards.

“Builders get one structured readiness review: completeness, GenLayer fit, originality, presentation, duplicate risk, a verdict, and the most useful next improvement. The rubric maps directly to questions a judge is likely to ask.”

## 0:32–0:58 — Demonstrate a weak project

Scroll to the form and click **Generic bounty app**, then **Generate readiness review**.

“This sample is a generic escrow and bounty marketplace. The webapp immediately flags high duplicate risk. It also shows that a repository alone does not prove GenLayer necessity, originality, or a complete demo. The verdict is likely duplicate, and the recommendation tells the builder what to fix.”

Pause on the risk badge, verdict, recommendation, and four score bars.

## 0:58–1:28 — Demonstrate a strong project

Click **Clear**, load **Strong GenLayer-native verifier**, then generate the review.

“Now compare a GenLayer-native verifier. Its description includes an Intelligent Contract, subjective AI reasoning, unstructured web evidence, a meaningful state transition, documentation, tests, architecture, demo flow, limitations, and roadmap. The result becomes judge-friendly at a glance: high readiness, low duplicate risk, and an excellent-submission verdict.”

## 1:28–1:47 — Show the technical foundation

Show the repository structure, then briefly open `contracts/submission_verifier.py`.

Also point out `contracts/submission_verifier_genlayer.py` as the non-deployed adaptation draft for persistent storage, public methods, AI/web review, and an on-chain review record.

“The webapp is the MVP product. Underneath it, a dependency-free Python class is the source-of-truth reference for scoring, review fields, and in-memory state. The standalone browser mirrors that rubric so the demo needs no server, wallet, or installation.”

## 1:47–2:00 — Close with the GenLayer path

Return to the homepage’s final protocol section.

“The next step is a GenLayer Intelligent Contract that replaces keyword signals with validator-mediated LLM judgment and cited web evidence, then records the review state through consensus. OriginaLayer helps builders submit with clearer proof, stronger differentiation, and fewer surprises.”
