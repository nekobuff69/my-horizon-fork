"""Publish the generated static site to a GitHub Pages branch.

The pipeline renders the daily digest into ``<site_dir>/_posts``. Copying files
there does not publish anything: GitHub Pages serves whatever is on the Pages
branch. This module updates that branch from a temporary git worktree, so the
working tree and the checked-out branch are never touched.

If the Pages branch does not exist yet it is created as an orphan branch. When
it does exist it is used as the base, which keeps previously published posts
and other site files that the current local ``site_dir`` no longer contains.
"""

from __future__ import annotations

import logging
import os
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from ..models import GitHubPagesConfig

logger = logging.getLogger(__name__)

PublishStatus = Literal["disabled", "published", "unchanged", "failed"]

# Network git operations (fetch/push) go through the user's proxy, which fails
# in waves: 12 of 15 probes failed over 93 seconds, then every probe succeeded.
# Retry long enough to ride out a wave; permanent failures (auth,
# non-fast-forward) surface immediately.
_NETWORK_RETRY_DELAYS = (5, 15, 30, 60, 120, 180)
_NETWORK_TIMEOUT_SECONDS = 120
# A failed push keeps its commit here so the next run or a manual
# `git push <remote> <ref>:<branch>` can finish the deploy.
_PENDING_REF = "refs/horizon/pages-pending"
_TRANSIENT_GIT_ERRORS = (
    "gnutls",
    "handshake",
    "ssl",
    "tls",
    "could not resolve",
    "temporary failure in name resolution",
    "unable to access",
    "failed to connect",
    "connection reset",
    "connection timed out",
    "operation timed out",
    "timed out",
    "network is unreachable",
    "early eof",
    "rpc failed",
    "remote end hung up unexpectedly",
    "recv failure",
    "send failure",
)


def _is_transient_git_error(message: str) -> bool:
    lowered = message.lower()
    return any(marker in lowered for marker in _TRANSIENT_GIT_ERRORS)


def _is_missing_remote_branch(message: str) -> bool:
    lowered = message.lower()
    return "couldn't find remote ref" in lowered or "could not find remote ref" in lowered


class GitHubPagesError(RuntimeError):
    """Raised when the site cannot be published to the Pages branch."""


@dataclass(frozen=True)
class PublishResult:
    status: PublishStatus
    branch: str = ""
    detail: str = ""

    @property
    def published(self) -> bool:
        return self.status == "published"

    def to_dict(self) -> dict[str, str]:
        return {
            "status": self.status,
            "branch": self.branch,
            "detail": self.detail,
        }


def _run_git(
    args: list[str],
    *,
    cwd: Path,
    check: bool = True,
    timeout: float | None = None,
) -> subprocess.CompletedProcess[str]:
    env = {
        **os.environ,
        "GIT_TERMINAL_PROMPT": "0",
        # Make git abort a stalled HTTP transfer itself rather than waiting
        # forever on a half-open proxy connection.
        "GIT_HTTP_LOW_SPEED_LIMIT": "1000",
        "GIT_HTTP_LOW_SPEED_TIME": "30",
    }
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=cwd,
            env=env,
            text=True,
            capture_output=True,
            check=False,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        completed = subprocess.CompletedProcess(
            ["git", *args],
            124,
            "",
            f"git {' '.join(args)} timed out after {timeout}s",
        )
    if check and completed.returncode != 0:
        message = (completed.stderr or completed.stdout).strip()
        raise GitHubPagesError(f"git {' '.join(args)} failed: {message}")
    return completed


def _run_git_network(
    args: list[str],
    *,
    cwd: Path,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    """Run a network git command, retrying transient proxy/TLS failures."""
    attempts = len(_NETWORK_RETRY_DELAYS) + 1
    for attempt in range(1, attempts + 1):
        completed = _run_git(
            args, cwd=cwd, check=False, timeout=_NETWORK_TIMEOUT_SECONDS
        )
        if completed.returncode == 0:
            return completed

        message = (completed.stderr or completed.stdout).strip()
        if attempt == attempts or not _is_transient_git_error(message):
            if check:
                raise GitHubPagesError(f"git {' '.join(args)} failed: {message}")
            return completed

        delay = _NETWORK_RETRY_DELAYS[attempt - 1]
        logger.warning(
            "git %s failed (attempt %d/%d), retrying in %ds: %s",
            " ".join(args),
            attempt,
            attempts,
            delay,
            message,
        )
        time.sleep(delay)

    raise AssertionError("unreachable")


def _fetch_pages_branch(repo_root: Path, remote: str, branch: str) -> None:
    """Fetch *branch*, tolerating its absence but not a broken network.

    Publishing from a stale ref would make the final push non-fast-forward, so
    an exhausted transient failure aborts before the site is rebuilt.
    """
    completed = _run_git_network(
        ["fetch", "--quiet", remote, branch], cwd=repo_root, check=False
    )
    if completed.returncode == 0:
        return
    message = (completed.stderr or completed.stdout).strip()
    if _is_missing_remote_branch(message):
        return
    raise GitHubPagesError(f"git fetch --quiet {remote} {branch} failed: {message}")


def _pending_pages_commit(repo_root: Path) -> str | None:
    completed = _run_git(
        ["rev-parse", "--verify", "--quiet", _PENDING_REF],
        cwd=repo_root,
        check=False,
    )
    revision = completed.stdout.strip()
    return revision or None


def _clear_pending_pages_commit(repo_root: Path) -> None:
    _run_git(["update-ref", "-d", _PENDING_REF], cwd=repo_root, check=False)


def _publish_pending_pages_commit(repo_root: Path, config: GitHubPagesConfig) -> None:
    """Push a commit kept by a failed run, so a later run finishes that deploy."""
    revision = _pending_pages_commit(repo_root)
    if revision is None:
        return
    try:
        _run_git_network(
            [
                "push",
                "--quiet",
                config.remote,
                f"{_PENDING_REF}:refs/heads/{config.branch}",
            ],
            cwd=repo_root,
        )
    except GitHubPagesError as exc:
        message = str(exc).lower()
        if "non-fast-forward" in message or "rejected" in message:
            logger.warning(
                "dropping stale pending Pages commit %s: %s", revision, exc
            )
            _clear_pending_pages_commit(repo_root)
            return
        raise
    _clear_pending_pages_commit(repo_root)
    logger.info(
        "published pending Pages commit %s to %s/%s",
        revision,
        config.remote,
        config.branch,
    )


def _repo_root() -> Path:
    if shutil.which("git") is None:
        raise GitHubPagesError("git is not installed")
    completed = _run_git(
        ["rev-parse", "--show-toplevel"],
        cwd=Path.cwd(),
        check=False,
    )
    if completed.returncode != 0:
        raise GitHubPagesError(
            f"not inside a git repository: {(completed.stderr or completed.stdout).strip()}"
        )
    return Path(completed.stdout.strip())


def _copy_site(site_dir: Path, worktree: Path) -> None:
    for entry in site_dir.iterdir():
        if entry.name == ".git":
            continue
        destination = worktree / entry.name
        if entry.is_dir():
            shutil.copytree(entry, destination, dirs_exist_ok=True)
        else:
            shutil.copy2(entry, destination)


def _commit_identity(cwd: Path) -> tuple[str, str]:
    name = _run_git(["config", "user.name"], cwd=cwd, check=False).stdout.strip()
    email = _run_git(["config", "user.email"], cwd=cwd, check=False).stdout.strip()
    return name or "Horizon", email or "horizon@localhost"


def publish_site(
    config: GitHubPagesConfig,
    *,
    date: str,
    site_dir: Path | None = None,
) -> PublishResult:
    """Publish *site_dir* to ``<remote>/<branch>`` and report what happened.

    ``site_dir`` defaults to the configured path resolved against the current
    working directory, matching where the pipeline writes the rendered posts.
    """
    if not config.enabled:
        return PublishResult("disabled")

    repo_root = _repo_root()
    source = (site_dir or Path(config.site_dir)).resolve()
    if not (source / "_posts").is_dir():
        raise GitHubPagesError(
            f"{source} has no _posts directory; nothing to publish"
        )

    # Finish a deploy an earlier run could not push before building another.
    _publish_pending_pages_commit(repo_root, config)

    branch = config.branch
    branch_ref = f"refs/remotes/{config.remote}/{branch}"

    _fetch_pages_branch(repo_root, config.remote, branch)
    has_branch = (
        _run_git(
            ["rev-parse", "--verify", "--quiet", branch_ref],
            cwd=repo_root,
            check=False,
        ).returncode
        == 0
    )
    local_ref = f"refs/heads/{branch}"
    has_local_branch = (
        _run_git(
            ["rev-parse", "--verify", "--quiet", local_ref],
            cwd=repo_root,
            check=False,
        ).returncode
        == 0
    )
    base_ref = branch_ref if has_branch else (local_ref if has_local_branch else None)

    worktree = Path(tempfile.mkdtemp(prefix="horizon-pages-"))
    worktree_added = False
    try:
        _run_git(
            ["worktree", "prune"],
            cwd=repo_root,
            check=False,
        )
        if base_ref is not None:
            _run_git(
                ["worktree", "add", "--detach", str(worktree), base_ref],
                cwd=repo_root,
            )
        else:
            # No Pages branch yet: start an orphan branch so the digest does
            # not inherit the source branch's history.
            _run_git(
                ["worktree", "add", "--detach", str(worktree), "HEAD"],
                cwd=repo_root,
            )
            _run_git(["checkout", "--orphan", branch], cwd=worktree)
            _run_git(["rm", "--quiet", "-rf", "--ignore-unmatch", "."], cwd=worktree)
        worktree_added = True

        _copy_site(source, worktree)
        # -f is required because generated posts are ignored in the source
        # branch's .gitignore and the Pages worktree may inherit that file.
        _run_git(["add", "-A", "-f", "--", "."], cwd=worktree)

        if _run_git(["diff", "--cached", "--quiet"], cwd=worktree, check=False).returncode == 0:
            return PublishResult("unchanged", branch, "no changes since last publish")

        name, email = _commit_identity(worktree)
        message = config.commit_message.format(date=date)
        _run_git(
            [
                "-c",
                f"user.name={name}",
                "-c",
                f"user.email={email}",
                "commit",
                "--no-verify",
                "-m",
                message,
            ],
            cwd=worktree,
        )
        revision = _run_git(
            ["rev-parse", "--short", "HEAD"], cwd=worktree
        ).stdout.strip()

        try:
            _run_git_network(
                ["push", "--quiet", config.remote, f"HEAD:{branch}"],
                cwd=worktree,
            )
        except GitHubPagesError:
            full_revision = _run_git(
                ["rev-parse", "HEAD"], cwd=worktree, check=False
            ).stdout.strip()
            if full_revision:
                _run_git(
                    ["update-ref", _PENDING_REF, full_revision],
                    cwd=repo_root,
                    check=False,
                )
                logger.warning(
                    "kept failed Pages commit %s at %s; run "
                    "`git push %s %s:refs/heads/%s` to retry it",
                    revision,
                    _PENDING_REF,
                    config.remote,
                    _PENDING_REF,
                    branch,
                )
            raise
        _clear_pending_pages_commit(repo_root)
        logger.info("published %s to %s/%s at %s", source, config.remote, branch, revision)
        return PublishResult("published", branch, revision)
    except Exception:
        logger.exception("failed to publish %s to %s/%s", source, config.remote, branch)
        raise
    finally:
        if worktree_added:
            _run_git(
                ["worktree", "remove", "--force", str(worktree)],
                cwd=repo_root,
                check=False,
            )
            _run_git(["worktree", "prune"], cwd=repo_root, check=False)
        shutil.rmtree(worktree, ignore_errors=True)
