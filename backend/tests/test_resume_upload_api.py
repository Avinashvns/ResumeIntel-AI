from pathlib import Path

from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_upload_resume_success(
    tmp_path,
    monkeypatch,
) -> None:
    from app.ingestion import storage

    monkeypatch.setattr(
        storage,
        "RESUME_STORAGE_DIR",
        tmp_path,
    )

    content = b"%PDF-1.4 test content"

    response = client.post(
        "/api/v1/resumes/upload",
        files={
            "file": (
                "resume.pdf",
                content,
                "application/pdf",
            )
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["filename"] == "resume.pdf"
    assert data["content_type"] == "application/pdf"
    assert data["status"] == "uploaded"
    assert data["file_size"] == len(content)
    assert data["stored_filename"].endswith(
        ".pdf"
    )

    stored_path = (
        Path(tmp_path)
        / data["stored_filename"]
    )

    assert stored_path.exists()
    assert stored_path.read_bytes() == content


def test_upload_rejects_non_pdf_content_type() -> None:
    response = client.post(
        "/api/v1/resumes/upload",
        files={
            "file": (
                "resume.pdf",
                b"plain text",
                "text/plain",
            )
        },
    )

    assert response.status_code == 400

    assert response.json()["detail"] == (
        "Only PDF files are allowed."
    )


def test_upload_rejects_non_pdf_extension() -> None:
    response = client.post(
        "/api/v1/resumes/upload",
        files={
            "file": (
                "resume.txt",
                b"text",
                "application/pdf",
            )
        },
    )

    assert response.status_code == 400

    assert response.json()["detail"] == (
        "File must have a .pdf extension."
    )


def test_upload_rejects_empty_file() -> None:
    response = client.post(
        "/api/v1/resumes/upload",
        files={
            "file": (
                "resume.pdf",
                b"",
                "application/pdf",
            )
        },
    )

    assert response.status_code == 400

    assert response.json()["detail"] == (
        "Uploaded file is empty."
    )


def test_upload_rejects_file_over_5_mb() -> None:
    content = b"x" * (
        5 * 1024 * 1024 + 1
    )

    response = client.post(
        "/api/v1/resumes/upload",
        files={
            "file": (
                "resume.pdf",
                content,
                "application/pdf",
            )
        },
    )

    assert response.status_code == 413

    assert response.json()["detail"] == (
        "Resume file must be smaller than 5 MB."
    )


