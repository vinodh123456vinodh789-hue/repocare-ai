from repocare.analyzer import analyze_repository


def test_empty_repository(tmp_path):
    result = analyze_repository(tmp_path)
    assert result["score"] == 0
    assert result["total"] == 7


def test_complete_repository_and_license_suffix(tmp_path):
    for name in ("README.md", "LICENSE-MIT", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md"):
        (tmp_path / name).write_text("sample", encoding="utf-8")
    (tmp_path / "tests").mkdir()
    (tmp_path / ".github" / "workflows").mkdir(parents=True)
    assert analyze_repository(tmp_path)["score"] == 100


def test_missing_path_raises(tmp_path):
    try:
        analyze_repository(tmp_path / "missing")
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")
