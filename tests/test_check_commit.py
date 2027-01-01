"""Tests for the Conventional Commit subject validator."""

import pytest

from utils.check_commit import valid_subject


@pytest.mark.parametrize(
    "subject",
    [
        "chore: bump ruff from 0.15.22 to 0.17.8",
        "ci(deps): bump the actions group with 5 updates",
        "feat(little-garden): define dual gameplay",
    ],
)
def test_accepts_conventional_subjects(subject: str) -> None:
    assert valid_subject(subject)


@pytest.mark.parametrize(
    "subject",
    [
        "bump ruff",
        "chore:",
        "chore: ",
        " chore: bump ruff",
        "chore: bump ruff\n\nbody",
        "chore: " + "x" * 100,
    ],
)
def test_rejects_invalid_subjects(subject: str) -> None:
    assert not valid_subject(subject)
