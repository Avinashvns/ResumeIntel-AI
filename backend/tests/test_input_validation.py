import pytest
from pydantic import ValidationError

from app.job.schemas import AnalyzeRequest


def test_analyze_request_accepts_valid_input() -> None:
    result = AnalyzeRequest(
        stored_filename="resume.pdf",
        job_description="Flutter Developer with Dart experience.",
    )

    assert result.stored_filename == "resume.pdf"

    assert (
        result.job_description
        == "Flutter Developer with Dart experience."
    )


def test_analyze_request_strips_whitespace() -> None:
    result = AnalyzeRequest(
        stored_filename="  resume.pdf  ",
        job_description="  Flutter Developer  ",
    )

    assert result.stored_filename == "resume.pdf"
    assert result.job_description == "Flutter Developer"


@pytest.mark.parametrize(
    "field",
    [
        "stored_filename",
        "job_description",
    ],
)
def test_analyze_request_rejects_empty_input(
    field: str,
) -> None:
    data = {
        "stored_filename": "resume.pdf",
        "job_description": "Flutter Developer",
    }

    data[field] = ""

    with pytest.raises(ValidationError):
        AnalyzeRequest(**data)


@pytest.mark.parametrize(
    "field",
    [
        "stored_filename",
        "job_description",
    ],
)
def test_analyze_request_rejects_whitespace_input(
    field: str,
) -> None:
    data = {
        "stored_filename": "resume.pdf",
        "job_description": "Flutter Developer",
    }

    data[field] = "   "

    with pytest.raises(ValidationError):
        AnalyzeRequest(**data)


def test_analyze_request_requires_stored_filename() -> None:
    with pytest.raises(ValidationError):
        AnalyzeRequest(
            job_description="Flutter Developer",
        )


def test_analyze_request_requires_job_description() -> None:
    with pytest.raises(ValidationError):
        AnalyzeRequest(
            stored_filename="resume.pdf",
        )