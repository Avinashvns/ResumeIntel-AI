from app.config.settings import Settings


def test_settings_defaults() -> None:
    settings = Settings()

    assert settings.app_name == "ResumeIntel AI"
    assert settings.environment == "development"
    assert settings.api_prefix == "/api/v1"
    assert settings.debug is False
    assert settings.max_resume_size_mb == 5


def test_settings_accept_environment_values() -> None:
    settings = Settings(
        environment="production",
        debug=False,
        max_resume_size_mb=10,
    )

    assert settings.environment == "production"
    assert settings.debug is False
    assert settings.max_resume_size_mb == 10


def test_settings_llm_configuration() -> None:
    settings = Settings(
        ollama_base_url="http://localhost:11434",
        llm_model="qwen3:4b",
    )

    assert (
        settings.ollama_base_url
        == "http://localhost:11434"
    )

    assert settings.llm_model == "qwen3:4b"


def test_settings_values_are_used_by_llm_configuration() -> None:
    settings = Settings(
        ollama_base_url="http://test-ollama:11434",
        llm_model="test-model",
    )

    assert (
        settings.ollama_base_url
        == "http://test-ollama:11434"
    )

    assert settings.llm_model == "test-model"