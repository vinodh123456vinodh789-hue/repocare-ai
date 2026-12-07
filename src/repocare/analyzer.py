from pathlib import Path

CHECKS = {
    "README.md": ("README", "Add project overview and usage instructions."),
    "LICENSE": ("License", "Add a license file."),
    "CONTRIBUTING.md": ("Contributing guide", "Explain how contributors can help."),
    "tests": ("Tests", "Add automated tests."),
    ".github/workflows": ("CI workflow", "Run tests automatically."),
    "SECURITY.md": ("Security policy", "Explain how to report vulnerabilities."),
    "CHANGELOG.md": ("Changelog", "Record user-visible changes."),
}


def _exists(root: Path, item: str) -> bool:
    if item == "LICENSE":
        return any(
            p.is_file() and (
                p.name == "LICENSE"
                or p.name.startswith(("LICENSE.", "LICENSE-", "LICENSE_"))
            )
            for p in root.iterdir()
        )
    return (root / item).exists()


def analyze_repository(path: str | Path) -> dict:
    root = Path(path).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Not a directory: {path}")
    checks = []
    for item, (label, advice) in CHECKS.items():
        passed = _exists(root, item)
        checks.append({
            "item": item,
            "label": label,
            "passed": passed,
            "recommendation": "" if passed else advice,
        })
    passed_count = sum(c["passed"] for c in checks)
    return {
        "path": str(root),
        "score": round(passed_count / len(checks) * 100),
        "passed": passed_count,
        "total": len(checks),
        "checks": checks,
        "score_note": "Existence-only checklist; not a code-quality or security certification.",
    }
