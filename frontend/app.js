const genericTerms = ["escrow", "bounty", "oracle", "marketplace", "payment", "token", "clone"];

const samples = {
  generic: {
    title: "Generic bounty dApp",
    description: "A simple escrow bounty marketplace clone for rewards and payments.",
    repo_url: "https://github.com/example/bounty",
    demo_url: "",
    category: "Bounty"
  },
  strong: {
    title: "OriginaLayer submission verifier",
    description: "OriginaLayer is a GenLayer-native pre-submission review protocol for builders. Its Intelligent Contract uses AI reasoning and subjective judgment to verify natural-language project evidence, web data, README documentation, architecture, setup instructions, deployed contract details, and test evidence. Normal Solidity cannot reliably assess this unstructured evidence. The contract records a meaningful on-chain review state transition. Unlike generic review tools, it focuses on mission, grant, and hackathon readiness, with a clear demo flow, limitations, and roadmap.",
    repo_url: "https://github.com/example/originalayer",
    demo_url: "https://demo.example.com/originalayer",
    category: "Builder tooling"
  }
};

const form = document.querySelector("#project-form");
const result = document.querySelector("#result");
const description = document.querySelector("#description");
const descriptionCount = document.querySelector("#description-count");
const hasAny = (text, terms) => terms.some((term) => text.includes(term));

const verdictCopy = {
  excellent_submission: "A differentiated, well-evidenced project with a compelling reason to use GenLayer.",
  ready_to_submit: "The core submission is credible; tighten the remaining weak signals before the deadline.",
  needs_improvement: "The idea has potential, but judges will need clearer evidence and GenLayer-native reasoning.",
  too_generic: "The current pitch does not yet show a specific problem or a defensible need for GenLayer.",
  likely_duplicate: "Generic project patterns dominate the pitch, creating a high similarity risk."
};

function loadSample(sample) {
  Object.entries(sample).forEach(([key, value]) => {
    form.elements[key].value = value;
  });
  updateWordCount();
  document.querySelector("#title").focus();
}

function reviewProject(project) {
  const description = project.description.toLowerCase();
  const text = `${project.title} ${project.description} ${project.category}`.toLowerCase();

  const completenessChecks = [
    /^https?:\/\//.test(project.repo_url),
    project.description.trim().split(/\s+/).length >= 20,
    /^https?:\/\//.test(project.demo_url),
    hasAny(description, ["readme", "docs", "setup"]),
    hasAny(description, ["contract", "deploy", "test evidence", "tests"])
  ];
  const fitChecks = [
    hasAny(text, ["intelligent contract", "genlayer"]),
    hasAny(text, ["ai reasoning", "subjective judgment", "llm"]),
    hasAny(text, ["web data", "unstructured", "natural language", "evidence verification"]),
    hasAny(text, ["normal solidity cannot", "cannot be done with solidity"]),
    hasAny(text, ["on-chain state", "state transition", "onchain state"])
  ];

  const genericCount = genericTerms.filter((term) => text.includes(term)).length;
  let originality = genericCount === 0 ? 7 : genericCount === 1 ? 3 : 0;
  originality += hasAny(text, ["builder", "mission", "grant", "hackathon", "submission"]) ? 6 : 0;
  originality += hasAny(text, ["unlike", "different", "differenti", "unique", "focused"]) ? 6 : 0;
  originality += hasAny(text, ["ecosystem", "readiness", "real problem", "pre-submission"]) ? 6 : 0;

  const completeness = completenessChecks.filter(Boolean).length * 6;
  const genlayerFit = fitChecks.filter(Boolean).length * 6;
  const presentation =
    (hasAny(description, ["pitch", "protocol", "helps"]) ? 4 : 0) +
    (hasAny(description, ["architecture", "flow", "contract"]) ? 4 : 0) +
    (hasAny(description, ["demo", "walkthrough"]) ? 4 : 0) +
    (hasAny(description, ["limitation", "roadmap", "future"]) ? 3 : 0);

  const duplicateRisk = genericCount >= 3 || (genericCount >= 2 && originality <= 6)
    ? "high"
    : genericCount >= 1 || originality < 18 ? "medium" : "low";
  const total = completeness + genlayerFit + originality + presentation;
  let verdict = "needs_improvement";
  if (duplicateRisk === "high") verdict = "likely_duplicate";
  else if (originality <= 8 && genlayerFit <= 8) verdict = "too_generic";
  else if (total >= 85 && duplicateRisk === "low") verdict = "excellent_submission";
  else if (total >= 70) verdict = "ready_to_submit";

  const suggestions = [];
  if (completeness < 24) suggestions.push("Add repo, demo, setup, deployment, and test evidence.");
  if (genlayerFit < 24) suggestions.push("Explain why AI judgment and GenLayer state are essential.");
  if (originality < 19 || duplicateRisk !== "low") suggestions.push("Narrow the niche and state clear differentiation from clones.");
  if (presentation < 12) suggestions.push("Clarify the pitch, architecture, demo flow, and roadmap.");

  return {
    project_id: 1,
    completeness_score: completeness,
    genlayer_fit_score: genlayerFit,
    originality_score: originality,
    presentation_score: presentation,
    total_score: total,
    duplicate_risk: duplicateRisk,
    verdict,
    recommendation: suggestions.join(" ") || "Submission is strong; verify links and portal metadata.",
    reviewed_at: new Date().toISOString()
  };
}

function scoreRow(label, description, value, maximum) {
  return `<div class="score-row"><div class="score-row-head"><div><span>${label}</span><small>${description}</small></div><strong>${value}/${maximum}</strong></div><div class="track"><span style="width:${(value / maximum) * 100}%"></span></div></div>`;
}

function renderReview(review, title) {
  const verdictLabel = review.verdict.replaceAll("_", " ");
  result.className = "panel result-panel";
  result.innerHTML = `
    <div class="panel-heading"><div><span class="step-badge">02</span><div><h3>Readiness review</h3><p>Structured signals for a stronger submission.</p></div></div><span class="risk risk-${review.duplicate_risk}">${review.duplicate_risk} duplicate risk</span></div>
    <div class="result-summary">
      <div class="score-ring" style="--score:${review.total_score}"><strong>${review.total_score}</strong><span>/100</span></div>
      <div><p class="project-name">${escapeHtml(title)}</p><h3>${verdictLabel}</h3><p class="verdict-copy">${verdictCopy[review.verdict]}</p></div>
    </div>
    <div class="recommendation"><span>Recommended next move</span><p>${review.recommendation}</p></div>
    <div class="score-list">
      ${scoreRow("Completeness", "Repo, demo, docs, deployment, and tests", review.completeness_score, 30)}
      ${scoreRow("GenLayer fit", "Intelligent Contract necessity and state", review.genlayer_fit_score, 30)}
      ${scoreRow("Originality", "Specific niche and differentiation", review.originality_score, 25)}
      ${scoreRow("Presentation", "Pitch, architecture, demo, and roadmap", review.presentation_score, 15)}
    </div>
    <div class="result-footer"><span>Browser MVP · deterministic rubric</span><span>${new Date(review.reviewed_at).toLocaleString()}</span></div>`;
}

function updateWordCount() {
  const words = description.value.trim() ? description.value.trim().split(/\s+/).length : 0;
  descriptionCount.textContent = `${words} ${words === 1 ? "word" : "words"}`;
}

function escapeHtml(value) {
  const element = document.createElement("div");
  element.textContent = value;
  return element.innerHTML;
}

document.querySelector("#sample-generic").addEventListener("click", () => loadSample(samples.generic));
document.querySelector("#sample-strong").addEventListener("click", () => loadSample(samples.strong));
form.addEventListener("reset", () => {
  result.className = "panel result-panel is-empty";
  result.innerHTML = `<div class="empty-state"><span class="empty-icon" aria-hidden="true">◎</span><span class="section-label">Readiness review</span><h3>Your result will appear here.</h3><p>Load the strong and generic samples to show judges how the verdict responds to project quality and duplicate risk.</p><div class="empty-metrics"><span>Completeness</span><span>GenLayer fit</span><span>Originality</span><span>Presentation</span></div></div>`;
  window.setTimeout(updateWordCount, 0);
});
description.addEventListener("input", updateWordCount);
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const project = Object.fromEntries(new FormData(form).entries());
  renderReview(reviewProject(project), project.title);
});
