"""Shared CLI argument helpers for Horizon entrypoints."""

import argparse


def add_log_level_argument(
    parser: argparse.ArgumentParser, default: str = "WARNING"
) -> None:
    parser.add_argument(
        "-l", "--log-level",
        default=default,
        type=str.upper,
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        metavar="LEVEL",
        help=f"Logging level (default: {default})",
    )


def add_log_file_argument(
    parser: argparse.ArgumentParser, default: str = "logs/horizon.log"
) -> None:
    parser.add_argument(
        "--log-file",
        default=default,
        metavar="PATH",
        help=(
            "Write a verbose rotating run log (default: %(default)s). "
            "Use --log-file '' to disable file logging."
        ),
    )


def add_data_dir_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "-d", "--data-dir",
        default="data",
        metavar="PATH",
        help="Path to the data directory (default: 'data')",
    )
    parser.add_argument(
        "-c", "--config",
        default=None,
        metavar="PATH",
        help="Path to config file (default: <data-dir>/config.json)",
    )
