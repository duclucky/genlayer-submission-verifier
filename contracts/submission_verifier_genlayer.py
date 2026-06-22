"""GenLayer adaptation draft for the OriginaLayer review contract.

This file intentionally has no GenLayer SDK import yet. It is a deployment-oriented
map of the local MVP, not a claim that the placeholder annotations below are valid
GenLayer APIs. Replace each ``GENLAYER TODO`` only from the current Studio or CLI
contract template when preparing a real deployment.

The stable local reference remains ``contracts/submission_verifier.py``.
"""

from datetime import datetime, timezone


# GENLAYER TODO: Add imports generated or documented by the current GenLayer
# Studio/CLI template. No concrete package, base class, storage type, or decorator
# is named here because those APIs must be verified at integration time.


class SubmissionVerifierGenLayerDraft:
    """Draft mapping of OriginaLayer's local interface to an Intelligent Contract."""

    GENERIC_TERMS = (
        "escrow",
        "bounty",
        "oracle",
        "marketplace",
        "payment",
        "token",
        "clone",
    )

    def __init__(self):
        # GENLAYER TODO (persistent storage): replace these Python containers with
        # the persistent map/counter primitives from a verified GenLayer template.
        # The stored project and review dictionaries are the intended on-chain
        # record shapes; callers should not depend on the storage implementation.
        self._projects = {}
        self._reviews = {}
        self._next_project_id = 1

    # GENLAYER TODO (public write): apply the verified public state-changing method
    # annotation. Resolve the submitter from authenticated execution context rather
    # than accepting an untrusted user-supplied address.
    def submit_project(self, title, description, repo_url, demo_url, category):
        """Persist a new project and return its frontend-friendly record."""
        project_id = self._next_project_id
        self._next_project_id += 1
        project = {
            "project_id": project_id,
            "submitter": "GENLAYER_CALLER_PLACEHOLDER",
            "title": str(title).strip(),
            "description": str(description).strip(),
            "repo_url": str(repo_url).strip(),
            "demo_url": str(demo_url).strip(),
            "category": str(category).strip(),
            "created_at": self._timestamp(),
        }
        self._projects[project_id] = project
        return project.copy()

    # GENLAYER TODO (public write): apply the verified public state-changing method
    # annotation. This call writes the final consensus-backed review record.
    def review_project(self, project_id):
        """Score a stored project and persist its on-chain review record."""
        project = self._projects.get(project_id)
        if project is None:
            return None

        deterministic = self._deterministic_review(project)

        # GENLAYER TODO (AI/LLM review): use the currently supported Intelligent
        # Contract inference mechanism to assess specificity, differentiation, and
        # whether subjective reasoning is genuinely necessary. Require structured
        # output matching the score/risk/verdict fields below.
        ai_review = None

        # GENLAYER TODO (web verification): use only the currently supported web
        # access mechanism to inspect the submitted repo/demo and cite evidence.
        # Define timeout, unavailable-page, and conflicting-evidence behavior before
        # deployment. Never treat a submitted URL as verified merely because it exists.
        web_evidence = None

        # Until verified GenLayer inference and web primitives are wired in, the
        # deterministic result remains authoritative and reproducible.
        review = {
            **deterministic,
            "project_id": project_id,
            "reviewed_at": self._timestamp(),
            "review_mode": "deterministic_draft",
            "ai_review": ai_review,
            "web_evidence": web_evidence,
        }

        # On-chain review record: with persistent storage substituted above, this
        # assignment is the state transition validators should agree to commit.
        self._reviews[project_id] = review
        return review.copy()

    # GENLAYER TODO (public view): apply the verified read-only method annotation.
    def get_project(self, project_id):
        """Return one persisted project without exposing mutable storage."""
        project = self._projects.get(project_id)
        return project.copy() if project else None

    # GENLAYER TODO (public view): apply the verified read-only method annotation.
    def get_review(self, project_id):
        """Return the latest persisted review for a project."""
        review = self._reviews.get(project_id)
        return review.copy() if review else None

    # GENLAYER TODO (public view): apply the verified read-only method annotation.
    def get_project_count(self):
        """Return the number of projects stored by the contract."""
        return len(self._projects)

    def _deterministic_review(self, project):
        """Run the same bounded heuristic categories as the local MVP."""
        text = " ".join(
            (project["title"], project["description"], project["category"])
        ).lower()
        description = project["description"].lower()

        completeness = self._score_completeness(project, description)
        genlayer_fit = self._score_genlayer_fit(text)
        originality = self._score_originality(text)
        presentation = self._score_presentation(description)
        duplicate_risk = self._duplicate_risk(text, originality)
        total = completeness + genlayer_fit + originality + presentation

        return {
            "completeness_score": completeness,
            "genlayer_fit_score": genlayer_fit,
            "originality_score": originality,
            "presentation_score": presentation,
            "total_score": total,
            "duplicate_risk": duplicate_risk,
            "verdict": self._verdict(total, duplicate_risk, originality, genlayer_fit),
            "recommendation": self._recommendation(
                completeness, genlayer_fit, originality, presentation, duplicate_risk
            ),
        }

    @staticmethod
    def _timestamp():
        # GENLAYER TODO: replace local wall-clock time with the verified canonical
        # chain/block timestamp source so validators observe the same value.
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _contains_any(text, terms):
        return any(term in text for term in terms)

    def _score_completeness(self, project, description):
        checks = (
            project["repo_url"].startswith(("http://", "https://")),
            len(project["description"].split()) >= 20,
            project["demo_url"].startswith(("http://", "https://")),
            self._contains_any(description, ("readme", "docs", "setup")),
            self._contains_any(
                description, ("contract", "deploy", "test evidence", "tests")
            ),
        )
        return sum(6 for matched in checks if matched)

    def _score_genlayer_fit(self, text):
        checks = (
            self._contains_any(text, ("intelligent contract", "genlayer")),
            self._contains_any(text, ("ai reasoning", "subjective judgment", "llm")),
            self._contains_any(
                text,
                ("web data", "unstructured", "natural language", "evidence verification"),
            ),
            self._contains_any(
                text, ("normal solidity cannot", "cannot be done with solidity")
            ),
            self._contains_any(
                text, ("on-chain state", "state transition", "onchain state")
            ),
        )
        return sum(6 for matched in checks if matched)

    def _score_originality(self, text):
        generic_count = sum(term in text for term in self.GENERIC_TERMS)
        score = 7 if generic_count == 0 else (3 if generic_count == 1 else 0)
        score += 6 if self._contains_any(
            text, ("builder", "mission", "grant", "hackathon", "submission")
        ) else 0
        score += 6 if self._contains_any(
            text, ("unlike", "different", "differenti", "unique", "focused")
        ) else 0
        score += 6 if self._contains_any(
            text, ("ecosystem", "readiness", "real problem", "pre-submission")
        ) else 0
        return score

    def _score_presentation(self, description):
        score = 0
        score += 4 if self._contains_any(description, ("pitch", "protocol", "helps")) else 0
        score += 4 if self._contains_any(description, ("architecture", "flow", "contract")) else 0
        score += 4 if self._contains_any(description, ("demo", "walkthrough")) else 0
        score += 3 if self._contains_any(description, ("limitation", "roadmap", "future")) else 0
        return score

    def _duplicate_risk(self, text, originality):
        generic_count = sum(term in text for term in self.GENERIC_TERMS)
        if generic_count >= 3 or (generic_count >= 2 and originality <= 6):
            return "high"
        if generic_count >= 1 or originality < 18:
            return "medium"
        return "low"

    @staticmethod
    def _verdict(total, duplicate_risk, originality, genlayer_fit):
        if duplicate_risk == "high":
            return "likely_duplicate"
        if originality <= 8 and genlayer_fit <= 8:
            return "too_generic"
        if total >= 85 and duplicate_risk == "low":
            return "excellent_submission"
        if total >= 70 and duplicate_risk != "high":
            return "ready_to_submit"
        return "needs_improvement"

    @staticmethod
    def _recommendation(completeness, fit, originality, presentation, risk):
        suggestions = []
        if completeness < 24:
            suggestions.append("Add repo, demo, setup, deployment, and test evidence.")
        if fit < 24:
            suggestions.append("Explain why AI judgment and GenLayer state are essential.")
        if originality < 19 or risk != "low":
            suggestions.append("Narrow the niche and state clear differentiation from clones.")
        if presentation < 12:
            suggestions.append("Clarify the pitch, architecture, demo flow, and roadmap.")
        return " ".join(suggestions) or "Submission is strong; verify links and portal metadata."
