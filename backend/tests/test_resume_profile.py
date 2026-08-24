from pathlib import Path
from unittest.mock import MagicMock

from app.job.resume_profile import (
    ResumeProfile,
    _normalize_experience,
    _normalize_skills,
)


def test_normalize_skills_removes_category_prefixes() -> None:
    result = _normalize_skills(
        [
            "programming_languages: Python",
            "ai_ml_skills: PyTorch",
            "Machine Learning",
        ]
    )

    assert result == [
        "Python",
        "PyTorch",
        "Machine Learning",
    ]

def test_normalize_skills_removes_category_prefix() -> None:
    result = _normalize_skills(
        [
            "skills: Python",
            "technical: PyTorch",
            "Machine Learning",
        ]
    )

    assert result == [
        "Python",
        "PyTorch",
        "Machine Learning",
    ]

def test_normalize_skills_deduplicates_case_insensitively() -> None:
    result = _normalize_skills(
        [
            "Python",
            "python",
            "PYTHON",
            "PyTorch",
        ]
    )

    assert result == [
        "Python",
        "PyTorch",
    ]


def test_normalize_experience_removes_empty_values() -> None:
    result = _normalize_experience(
        [
            "Software Engineer at Google",
            "",
            "   ",
            "Data Analyst at Microsoft",
        ]
    )

    assert result == [
        "Software Engineer at Google",
        "Data Analyst at Microsoft",
    ]


def test_normalize_experience_deduplicates() -> None:
    result = _normalize_experience(
        [
            "Software Engineer at Google",
            "software engineer at google",
        ]
    )

    assert result == [
        "Software Engineer at Google",
    ]


def test_resume_profile_defaults_are_empty() -> None:
    result = ResumeProfile()

    assert result.skills == []
    assert result.experience == []