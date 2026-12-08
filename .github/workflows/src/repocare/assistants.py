def suggest_issue_labels(title: str, body: str = "") -> list[str]:
    text = f"{title} {body}".lower()
    rules = [
        (("crash", "error", "exception", "bug", "broken"), "bug"),
        (("feature", "please add", "enhancement"), "enhancement"),
        (("documentation", "docs", "readme", "typo"), "documentation"),
        (("question", "how do i", "how can i", "help"), "question"),
    ]
    labels = [label for words, label in rules if any(word in text for word in words)]
    return labels or ["needs-triage"]


def pull_request_checklist(title: str, body: str = "") -> list[str]:
    checks = [
        "Confirm the change matches the stated goal.",
        "Run relevant automated tests.",
        "Review error handling and edge cases.",
        "Check documentation and user-facing behavior.",
        "Check that no secrets or personal data are included.",
    ]
    if not body.strip():
        checks.insert(0, "Add a clear PR description and testing notes.")
    if any(word in f"{title} {body}".lower() for word in ("security", "auth", "token", "permission")):
        checks.insert(1, "Request an additional security-focused human review.")
    return checks


def draft_release_notes(version: str, merged_titles: list[str]) -> str:
    lines = [f"# Release {version.strip() or 'Unreleased'}", "", "## Changes"]
    titles = [title.strip() for title in merged_titles if title.strip()]
    lines.extend(f"- {title}" for title in titles)
    if not titles:
        lines.append("- No merged pull-request titles were supplied.")
    lines.extend(["", "Please review these notes before publishing."])
    return "\n".join(lines)


def summarize_issue(title: str, body: str, max_chars: int = 240) -> str:
    text = " ".join((body or "").split())
    if not text:
        return title.strip() or "No issue description provided."
    return text if len(text) <= max_chars else text[: max_chars - 1].rstrip() + "…"
