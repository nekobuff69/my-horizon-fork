#!/usr/bin/env bash
# Horizon daily run (the pipeline publishes to GitHub Pages when
# github_pages.enabled is set in data/config.json)
# Usage: ./scripts/daily-run.sh
# Cron:  0 8 * * * /path/to/horizon/scripts/daily-run.sh >> /path/to/horizon/logs/cron.log 2>&1

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
LOG_PREFIX="[$(date '+%Y-%m-%d %H:%M:%S')]"

cd "$PROJECT_DIR"

echo "$LOG_PREFIX Starting Horizon daily run..."

# 1. Install/update dependencies
uv sync --quiet

# 2. Run Horizon. The pipeline publishes docs/ to the configured Pages
#    branch itself (github_pages in the config), so there is no separate
#    deploy step here.
uv run horizon --hours 24

echo "$LOG_PREFIX Done."
