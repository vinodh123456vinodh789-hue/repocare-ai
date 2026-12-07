
import pytest

from repocare.github_client import parse_repo


@pytest.mark.parametrize(
    "value,expected",
    [
        ("octocat/Hello-World", ("octocat", "Hello-World")),
        (
            "https://github.com/octocat/Hello-World.git",
            ("octocat", "Hello-World"),
        ),
    ],
)
def test_valid_repo(value, expected):
    assert parse_repo(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "",
        "owner",
        "a/b/c",
        "../repo",
        "owner/..",
        "https://example.com/a/b",
    ],
)
def test_invalid_repo(value):
    with pytest.raises(ValueError):
        parse_repo(value)
