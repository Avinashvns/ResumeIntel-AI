from pathlib import Path

import fitz
import pytest

from app.ingestion.pdf_extractor import (
    PDFExtractionError,
    extract_pdf_text,
)


def test_extract_pdf_text_from_valid_pdf(
    tmp_path: Path,
) -> None:
    pdf_path = tmp_path / "resume.pdf"

    document = fitz.open()

    page = document.new_page()

    page.insert_text(
        (72, 72),
        "Python Machine Learning Engineer",
    )

    document.save(pdf_path)
    document.close()

    pages = extract_pdf_text(
        pdf_path
    )

    assert len(pages) == 1

    assert pages[0]["page_number"] == 1

    assert (
        "Python"
        in pages[0]["text"]
    )

    assert (
        "Machine Learning"
        in pages[0]["text"]
    )


def test_extract_pdf_text_requires_existing_file(
    tmp_path: Path,
) -> None:
    pdf_path = (
        tmp_path / "missing.pdf"
    )

    with pytest.raises(
        (FileNotFoundError, PDFExtractionError)
    ):
        extract_pdf_text(
            pdf_path
        )


def test_extract_pdf_text_rejects_invalid_pdf(
    tmp_path: Path,
) -> None:
    pdf_path = (
        tmp_path / "invalid.pdf"
    )

    pdf_path.write_bytes(
        b"this is not a valid pdf"
    )

    with pytest.raises(
        PDFExtractionError
    ):
        extract_pdf_text(
            pdf_path
        )