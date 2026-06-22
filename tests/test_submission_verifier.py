import unittest

from contracts.submission_verifier import SubmissionVerifier


STRONG_DESCRIPTION = """
OriginaLayer is a GenLayer-native pre-submission review protocol for builders.
Its Intelligent Contract uses AI reasoning and subjective judgment to verify
natural-language project evidence, web data, README documentation, architecture,
setup instructions, deployed contract details, and test evidence. Normal Solidity
cannot reliably assess this unstructured evidence. The contract records a meaningful
on-chain review state transition. Unlike generic review tools, it focuses on mission,
grant, and hackathon readiness, with a clear demo flow, limitations, and roadmap.
"""


class SubmissionVerifierTests(unittest.TestCase):
    def setUp(self):
        self.verifier = SubmissionVerifier()

    def submit_strong_project(self):
        return self.verifier.submit_project(
            "OriginaLayer submission verifier",
            STRONG_DESCRIPTION,
            "https://github.com/example/originalayer",
            "https://demo.example.com/originalayer",
            "Builder tooling",
        )

    def test_submit_project_assigns_id_and_increments_count(self):
        project = self.submit_strong_project()

        self.assertEqual(project["project_id"], 1)
        self.assertEqual(project["submitter"], "anonymous_builder")
        self.assertEqual(self.verifier.get_project_count(), 1)
        self.assertIn("created_at", project)

    def test_get_project_returns_submitted_fields(self):
        submitted = self.submit_strong_project()

        stored = self.verifier.get_project(submitted["project_id"])

        self.assertEqual(stored["title"], "OriginaLayer submission verifier")
        self.assertEqual(stored["category"], "Builder tooling")
        self.assertIsNone(self.verifier.get_project(999))

    def test_review_strong_submission(self):
        project = self.submit_strong_project()

        review = self.verifier.review_project(project["project_id"])

        self.assertGreaterEqual(review["total_score"], 85)
        self.assertEqual(review["duplicate_risk"], "low")
        self.assertEqual(review["verdict"], "excellent_submission")
        self.assertEqual(self.verifier.get_review(project["project_id"]), review)

    def test_review_generic_submission(self):
        project = self.verifier.submit_project(
            "Generic bounty dApp",
            "A simple escrow bounty marketplace clone for rewards and payments.",
            "https://github.com/example/bounty",
            "",
            "Bounty",
        )

        review = self.verifier.review_project(project["project_id"])

        self.assertLess(review["total_score"], 50)
        self.assertEqual(review["duplicate_risk"], "high")
        self.assertEqual(review["verdict"], "likely_duplicate")

    def test_total_score_equals_sub_score_sum(self):
        project = self.submit_strong_project()

        review = self.verifier.review_project(project["project_id"])
        expected = sum(
            review[field]
            for field in (
                "completeness_score",
                "genlayer_fit_score",
                "originality_score",
                "presentation_score",
            )
        )

        self.assertEqual(review["total_score"], expected)

    def test_verdict_changes_with_score_and_duplicate_risk(self):
        strong = self.submit_strong_project()
        generic = self.verifier.submit_project(
            "Escrow bounty clone",
            "A generic escrow, bounty, oracle, marketplace and payment clone.",
            "https://github.com/example/clone",
            "",
            "Bounty",
        )

        strong_review = self.verifier.review_project(strong["project_id"])
        generic_review = self.verifier.review_project(generic["project_id"])

        self.assertNotEqual(strong_review["verdict"], generic_review["verdict"])
        self.assertNotEqual(
            strong_review["duplicate_risk"], generic_review["duplicate_risk"]
        )

    def test_review_unknown_project_returns_none(self):
        self.assertIsNone(self.verifier.review_project(999))
        self.assertIsNone(self.verifier.get_review(999))


if __name__ == "__main__":
    unittest.main()
