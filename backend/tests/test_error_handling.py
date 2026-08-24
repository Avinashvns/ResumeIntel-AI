from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.config.exceptions import (
    unhandled_exception_handler,
)


def create_test_app() -> FastAPI:
    test_app = FastAPI()

    test_app.add_exception_handler(
        Exception,
        unhandled_exception_handler,
    )

    @test_app.get("/test-error")
    def trigger_error():
        raise RuntimeError(
            "secret internal error"
        )

    return test_app


def test_unhandled_exception_returns_safe_error() -> None:
    app = create_test_app()

    client = TestClient(
        app,
        raise_server_exceptions=False,
    )

    response = client.get(
        "/test-error"
    )

    assert response.status_code == 500

    assert response.json() == {
        "detail": (
            "An unexpected internal error occurred."
        )
    }

    assert (
        "secret internal error"
        not in response.text
    )