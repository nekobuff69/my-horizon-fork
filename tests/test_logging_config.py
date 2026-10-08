import logging
from pathlib import Path

from rich.console import Console

from src.logging_config import configure_logging


def _flush_handlers() -> None:
    for handler in logging.getLogger().handlers:
        handler.flush()


def test_configure_logging_forces_shared_console(monkeypatch):
    calls = []
    console = Console(stderr=True)
    monkeypatch.setattr(logging, "basicConfig", lambda **kwargs: calls.append(kwargs))

    configure_logging(console)

    assert len(calls) == 1
    assert calls[0]["force"] is True
    assert calls[0]["level"] == logging.WARNING
    assert calls[0]["handlers"][0].console is console


def test_file_log_keeps_debug_while_console_stays_at_requested_level(tmp_path: Path):
    log_path = tmp_path / "logs" / "horizon.log"

    configure_logging(Console(stderr=True), level="WARNING", log_path=log_path)
    logging.getLogger("src.ai.analyzer").debug("scored item score=7.0")
    logging.getLogger("src.run_recorder").info("score distribution: unscored=0")
    _flush_handlers()

    written = log_path.read_text(encoding="utf-8")
    assert "scored item score=7.0" in written
    assert "score distribution: unscored=0" in written


def test_file_log_drops_third_party_debug_noise(tmp_path: Path):
    log_path = tmp_path / "horizon.log"

    configure_logging(Console(stderr=True), log_path=log_path)
    logging.getLogger("httpcore.connection").debug("connect_tcp.started")
    logging.getLogger("openai._base_client").debug("Request options: {...}")
    logging.getLogger("src.ai.analyzer").debug("scored item")
    _flush_handlers()

    written = log_path.read_text(encoding="utf-8")
    assert "connect_tcp.started" not in written
    assert "Request options" not in written
    assert "scored item" in written


def test_no_log_file_is_written_when_path_is_omitted(tmp_path: Path):
    configure_logging(Console(stderr=True))

    assert not list(tmp_path.iterdir())