"""Shared logging configuration for Horizon entry points."""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from rich.console import Console
from rich.logging import RichHandler


LOG_FILE_MAX_BYTES = 5 * 1024 * 1024
LOG_FILE_BACKUP_COUNT = 3
# The console stays quiet at the requested level while the file keeps the full
# pipeline history: per-item scores, filter decisions, and analysis failures.
LOG_FILE_LEVEL = logging.DEBUG
# Third-party HTTP clients log every request body at DEBUG, which drowns the
# pipeline records and fills the rotating budget within a single run.
APPLICATION_LOGGER_PREFIX = "src"


class ApplicationOnlyFilter(logging.Filter):
    """Keep DEBUG records for Horizon's own modules, drop third-party ones."""

    def filter(self, record: logging.LogRecord) -> bool:
        if record.levelno >= logging.INFO:
            return True
        return record.name.startswith(APPLICATION_LOGGER_PREFIX)


def configure_logging(
    console: Console,
    level: int | str = logging.WARNING,
    log_path: Path | None = None,
) -> None:
    """Route application logging through the entry point's Rich console.

    When ``log_path`` is given, records at DEBUG are also appended to a
    rotating file so a completed run can be inspected afterwards.
    """
    console_level = _resolve_level(level)
    # The console inherits the same DEBUG pass-through as the file, so it needs
    # the same filter; otherwise -l DEBUG floods the terminal with the HTTP
    # clients' per-request records.
    handlers: list[logging.Handler] = [
        RichHandler(console=console, show_path=False, level=console_level)
    ]
    handlers[0].addFilter(ApplicationOnlyFilter())
    file_level: int | None = None

    if log_path is not None:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = RotatingFileHandler(
            log_path,
            maxBytes=LOG_FILE_MAX_BYTES,
            backupCount=LOG_FILE_BACKUP_COUNT,
            encoding="utf-8",
        )
        file_handler.setLevel(LOG_FILE_LEVEL)
        file_handler.addFilter(ApplicationOnlyFilter())
        file_handler.setFormatter(
            logging.Formatter("%(asctime)s %(levelname)-8s %(name)s: %(message)s")
        )
        handlers.append(file_handler)
        file_level = LOG_FILE_LEVEL

    # The root logger must pass the file's DEBUG records through even when the
    # console level is higher; the console handler filters by its own level.
    root_level = min(console_level, file_level) if file_level is not None else console_level

    logging.basicConfig(
        level=root_level,
        format="%(message)s",
        handlers=handlers,
        force=True,
    )


def _resolve_level(level: int | str) -> int:
    if isinstance(level, int):
        return level
    resolved = logging.getLevelName(str(level).upper())
    return resolved if isinstance(resolved, int) else logging.WARNING