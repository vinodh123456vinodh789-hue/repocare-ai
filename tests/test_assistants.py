
from repocare.assistants import (
    draft_release_notes,
    pull_request_checklist,
    summarize_issue,
    suggest_issue_labels,
)


def test_issue_label_suggestions():
    assert "bug" in suggest_issue_labels("App crashes")
    assert "documentation" in suggest_issue_labels("Typo in README")
    assert suggest_issue_labels("Unclear topic") == ["needs-triage"]


def test_security_pr_adds_review():
    assert any(
        "security-focused" in item
        for item in pull_request_checklist("Change token permissions")
    )


def test_release_notes_and_summary():
    assert "- Add feature" in draft_release_notes("v1", ["Add feature"])
    assert len(summarize_issue("Title", "x" * 400, 50)) == 50
