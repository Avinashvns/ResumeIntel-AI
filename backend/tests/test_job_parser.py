import pytest

from app.job import parser
from app.job.parser import (
    parse_job_description,
)
from app.job.schemas import (
    JobRequirements,
)


JOB_DESCRIPTION = """
We are looking for an AI/ML Engineer.

Requirements:
- 2+ years of experience in machine learning.
- Strong Python and PyTorch skills.
- Experience with LangChain, RAG and FastAPI.
- Knowledge of AWS and Docker.
- Bachelor's or Master's degree in Computer Science.

Responsibilities:
- Build and deploy machine learning applications.
- Develop RAG-based AI systems.
- Build production APIs.
"""


@pytest.fixture
def mock_job_requirements() -> JobRequirements:
    return JobRequirements(
        skills=[
            "Python",
            "PyTorch",
            "RAG",
            "FastAPI",
        ],
        experience=[
            "2+ years of experience in machine learning",
        ],
        education=[
            "Bachelor's or Master's degree in Computer Science",
        ],
        tools=[
            "LangChain",
            "AWS",
            "Docker",
        ],
        responsibilities=[
            "Build and deploy machine learning applications",
            "Develop RAG-based AI systems",
            "Build production APIs",
        ],
    )


def test_parse_job_description(
    monkeypatch,
    mock_job_requirements,
) -> None:

    monkeypatch.setattr(
        parser,
        "_parse_with_llm",
        lambda _: mock_job_requirements,
    )

    result = parse_job_description(
        JOB_DESCRIPTION
    )

    assert isinstance(
        result,
        JobRequirements,
    )

    assert result.skills == [
        "Python",
        "PyTorch",
        "RAG",
        "FastAPI",
    ]

    assert result.experience == [
        "2+ years of experience in machine learning",
    ]

    assert result.education == [
        "Bachelor's or Master's degree in Computer Science",
    ]

    assert result.tools == [
        "LangChain",
        "AWS",
        "Docker",
    ]

    assert result.responsibilities == [
        "Build and deploy machine learning applications",
        "Develop RAG-based AI systems",
        "Build production APIs",
    ]


def test_parse_job_description_rejects_empty_input() -> None:

    with pytest.raises(
        ValueError,
        match="Job description cannot be empty.",
    ):
        parse_job_description("")


def test_parse_job_description_rejects_whitespace_input() -> None:

    with pytest.raises(
        ValueError,
        match="Job description cannot be empty.",
    ):
        parse_job_description("   ")

