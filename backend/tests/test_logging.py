import logging

from app.config.logging import (
    configure_logging,
)


def test_configure_logging() -> None:
    configure_logging()

    root_logger = logging.getLogger()

    assert root_logger.level == logging.INFO


def test_application_logger_can_log(
    caplog,
) -> None:
    logger = logging.getLogger(
        "app.test"
    )

    with caplog.at_level(
        logging.INFO,
        logger="app.test",
    ):
        logger.info(
            "test logging message"
        )

    assert (
        "test logging message"
        in caplog.text
    )