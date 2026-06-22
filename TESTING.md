# Testing OriginaLayer

## Local unittest result

The Python test suite was run successfully from the project root in a local Windows Python environment on June 22, 2026.

Command used:

```powershell
py -m unittest discover -s tests -p "test_*.py" -v
```

Reported result:

```text
Ran 7 tests

OK
```

This validates the local `SubmissionVerifier` behavior covered by the suite: project submission and retrieval, strong and generic reviews, score totals, duplicate risk, verdict changes, and unknown-project handling.

## Codex environment note

Codex did not rerun the suite because `python.exe` could not be accessed in its execution environment. The successful result above was produced locally and supplied by the project owner.

## Other supported unittest commands

Run commands from the project root. Depending on the local Python installation, either of these can target the same test file directly:

```powershell
python -m unittest -v tests/test_submission_verifier.py
```

```powershell
python3 -m unittest -v tests/test_submission_verifier.py
```

No third-party test dependency is required; the suite uses Python's standard-library `unittest` module.

## Manual frontend review

Open `frontend/index.html` directly in Chrome, Edge, Firefox, or Safari. No server or package installation is required. Load both sample projects and generate their reviews to compare the total score, four sub-scores, duplicate risk, verdict, and recommendation.
