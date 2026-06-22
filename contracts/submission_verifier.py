"""Deterministic in-memory MVP for OriginaLayer submission reviews."""

from datetime import datetime, timezone


class SubmissionVerifier:
    """Store projects and generate structured, deterministic readiness reviews."""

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
        self._projects = {}
        self._reviews = {}
        self._next_project_id = 1

    def submit_project(self, title, description, repo_url, demo_url, category):
        project_id = self._next_project_id
        self._next_project_id += 1
        project = {
            "project_id": project_id,
            "submitter": "anonymous_builder",
            "title": str(title).strip(),
            "description": str(description).strip(),
            "repo_url": str(repo_url).strip(),
            "demo_url": str(demo_url).strip(),
            "category": str(category).strip(),
            "created_at": self._timestamp(),
        }
        self._projects[project_id] = project
        return project.copy()

    def review_project(self, project_id):
        project = self._projects.get(project_id)
        if project is None:
            return None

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

        review = {
            "project_id": project_id,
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
            "reviewed_at": self._timestamp(),
        }

        # Future GenLayer integration point: an Intelligent Contract could ask an
        # LLM to assess nuance and use web evidence to verify originality. Its
        # consensus result would replace or augment these deterministic scores.
        self._reviews[project_id] = review
        return review.copy()

    def get_project(self, project_id):
        project = self._projects.get(project_id)
        return project.copy() if project else None

    def get_review(self, project_id):
        review = self._reviews.get(project_id)
        return review.copy() if review else None

    def get_project_count(self):
        return len(self._projects)

    @staticmethod
    def _timestamp():
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _contains_any(text, terms):
        return any(term in text for term in terms)

    def _score_completeness(self, project, description):
        score = 0
        score += 6 if project["repo_url"].startswith(("http://", "https://")) else 0
        score += 6 if len(project["description"].split()) >= 20 else 0
        score += 6 if project["demo_url"].startswith(("http://", "https://")) else 0
        score += 6 if self._contains_any(description, ("readme", "docs", "setup")) else 0
        score += 6 if self._contains_any(
            description, ("contract", "deploy", "test evidence", "tests")
        ) else 0
        return score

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
