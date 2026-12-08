import subprocess
from pathlib import Path

import pytest

from src.models import GitHubPagesConfig
from src.services import github_pages
from src.services.github_pages import GitHubPagesError, publish_site


def git(*args: str, cwd: Path | None = None) -> str:
    completed = subprocess.run(
        ["git", *args],
        cwd=cwd,
        text=True,
        capture_output=True,
        check=True,
    )
    return completed.stdout.strip()


def branch_files(remote: Path, branch: str, tmp_path: Path, name: str) -> Path:
    checkout = tmp_path / name
    git("clone", "--quiet", "--branch", branch, str(remote), str(checkout))
    return checkout


@pytest.fixture
def pages_repo(tmp_path, monkeypatch):
    work = tmp_path / "work"
    work.mkdir()
    remote = tmp_path / "remote.git"
    git("init", "--quiet", "--bare", str(remote))
    git("init", "--quiet", "-b", "main", str(work))
    git("config", "user.name", "Test", cwd=work)
    git("config", "user.email", "test@example.com", cwd=work)

    posts = work / "docs" / "_posts"
    posts.mkdir(parents=True)
    (posts / "2026-12-05-summary-en.md").write_text("# old\n", encoding="utf-8")
    (work / "docs" / "_config.yml").write_text("title: Test\n", encoding="utf-8")
    (work / ".gitignore").write_text("docs/_posts/*.md\n", encoding="utf-8")

    git("add", "-A", cwd=work)
    git("commit", "--quiet", "-m", "initial", cwd=work)
    git("remote", "add", "origin", str(remote), cwd=work)
    git("push", "--quiet", "-u", "origin", "main", cwd=work)

    monkeypatch.chdir(work)
    return work, remote


def enabled_config(**overrides) -> GitHubPagesConfig:
    return GitHubPagesConfig(enabled=True, remote="origin", branch="gh-pages", **overrides)


def test_publishes_ignored_posts_to_new_orphan_branch(pages_repo, tmp_path):
    work, remote = pages_repo
    (work / "docs" / "_posts" / "2026-12-06-summary-en.md").write_text(
        "# new\n", encoding="utf-8"
    )

    result = publish_site(enabled_config(), date="2026-12-06")

    assert result.status == "published"
    assert result.branch == "gh-pages"
    checkout = branch_files(remote, "gh-pages", tmp_path, "checkout")
    assert (checkout / "_posts" / "2026-12-05-summary-en.md").exists()
    assert (checkout / "_posts" / "2026-12-06-summary-en.md").read_text(
        encoding="utf-8"
    ) == "# new\n"
    assert (checkout / "_config.yml").exists()
    assert git("rev-list", "--count", "HEAD", cwd=checkout) == "1"


def test_second_publish_reports_unchanged(pages_repo):
    publish_site(enabled_config(), date="2026-12-06")

    result = publish_site(enabled_config(), date="2026-12-06")

    assert result.status == "unchanged"


def test_existing_branch_keeps_files_missing_locally(pages_repo, tmp_path):
    work, remote = pages_repo
    publish_site(enabled_config(), date="2026-12-06")

    checkout = branch_files(remote, "gh-pages", tmp_path, "seed")
    (checkout / "_posts" / "2026-01-01-summary-en.md").write_text(
        "# archived\n", encoding="utf-8"
    )
    git("add", "-A", cwd=checkout)
    git("commit", "--quiet", "-m", "archived post", cwd=checkout)
    git("push", "--quiet", "origin", "gh-pages", cwd=checkout)

    (work / "docs" / "_posts" / "2026-12-07-summary-en.md").write_text(
        "# newest\n", encoding="utf-8"
    )
    result = publish_site(enabled_config(), date="2026-12-07")

    assert result.status == "published"
    updated = branch_files(remote, "gh-pages", tmp_path, "updated")
    assert (updated / "_posts" / "2026-01-01-summary-en.md").exists()
    assert (updated / "_posts" / "2026-12-07-summary-en.md").exists()


def test_disabled_config_does_not_create_branch(pages_repo):
    work, remote = pages_repo

    result = publish_site(GitHubPagesConfig(enabled=False), date="2026-12-06")

    assert result.status == "disabled"
    refs = git("branch", "--list", cwd=remote)
    assert "gh-pages" not in refs


def test_missing_posts_directory_raises(pages_repo):
    work, _ = pages_repo
    (work / "docs" / "_posts").rename(work / "docs" / "empty")

    with pytest.raises(GitHubPagesError, match="no _posts directory"):
        publish_site(enabled_config(), date="2026-12-06")


def test_transient_push_failure_is_retried(pages_repo, tmp_path, monkeypatch):
    work, remote = pages_repo
    (work / "docs" / "_posts" / "2026-12-06-summary-en.md").write_text(
        "# new\n", encoding="utf-8"
    )
    real_run_git = github_pages._run_git
    failed_once = []

    def flaky(args, *, cwd, check=True, timeout=None):
        if args[0] == "push" and not failed_once:
            failed_once.append(True)
            return subprocess.CompletedProcess(
                ["git", *args],
                1,
                "",
                "fatal: unable to access 'https://example/repo.git/': GnuTLS, "
                "handshake failed: The TLS connection was non-properly terminated.",
            )
        return real_run_git(args, cwd=cwd, check=check)

    monkeypatch.setattr(github_pages, "_run_git", flaky)
    monkeypatch.setattr(github_pages.time, "sleep", lambda _seconds: None)

    result = publish_site(enabled_config(), date="2026-12-06")

    assert result.status == "published"
    assert failed_once
    checkout = branch_files(remote, "gh-pages", tmp_path, "retried")
    assert (checkout / "_posts" / "2026-12-06-summary-en.md").exists()


def test_permanent_push_failure_is_not_retried(monkeypatch, tmp_path):
    calls = []

    def failing(args, *, cwd, check=True, timeout=None):
        calls.append(args)
        return subprocess.CompletedProcess(
            ["git", *args],
            1,
            "",
            "fatal: Authentication failed for 'https://example/repo.git/'",
        )

    monkeypatch.setattr(github_pages, "_run_git", failing)

    with pytest.raises(GitHubPagesError, match="Authentication failed"):
        github_pages._run_git_network(
            ["push", "origin", "HEAD:gh-pages"], cwd=tmp_path
        )

    assert len(calls) == 1


def test_transient_failure_surfaces_after_all_attempts(monkeypatch, tmp_path):
    calls = []
    delays = []

    def failing(args, *, cwd, check=True, timeout=None):
        calls.append(args)
        return subprocess.CompletedProcess(
            ["git", *args], 1, "", "fatal: TLS connection was non-properly terminated"
        )

    monkeypatch.setattr(github_pages, "_run_git", failing)
    monkeypatch.setattr(github_pages.time, "sleep", delays.append)

    with pytest.raises(GitHubPagesError, match="TLS"):
        github_pages._run_git_network(
            ["push", "origin", "HEAD:gh-pages"], cwd=tmp_path
        )

    assert len(calls) == len(github_pages._NETWORK_RETRY_DELAYS) + 1
    assert delays == list(github_pages._NETWORK_RETRY_DELAYS)


def test_fetch_missing_remote_branch_is_tolerated(monkeypatch, tmp_path):
    def missing(args, *, cwd, check=True, timeout=None):
        return subprocess.CompletedProcess(
            ["git", *args], 128, "", "fatal: couldn't find remote ref gh-pages"
        )

    monkeypatch.setattr(github_pages, "_run_git", missing)

    github_pages._fetch_pages_branch(tmp_path, "origin", "gh-pages")


def test_failed_push_keeps_pending_commit(pages_repo, monkeypatch):
    work, remote = pages_repo
    (work / "docs" / "_posts" / "2026-12-06-summary-en.md").write_text(
        "# new\n", encoding="utf-8"
    )
    real_network = github_pages._run_git_network

    def failing_push(args, *, cwd, check=True):
        if args[0] == "push":
            raise GitHubPagesError("git push failed: fatal: GnuTLS, handshake failed")
        return real_network(args, cwd=cwd, check=check)

    monkeypatch.setattr(github_pages, "_run_git_network", failing_push)

    with pytest.raises(GitHubPagesError, match="GnuTLS"):
        publish_site(enabled_config(), date="2026-12-06")

    assert "gh-pages" not in git("branch", "--list", cwd=remote)
    pending = git("rev-parse", github_pages._PENDING_REF, cwd=work)
    assert git("log", "-1", "--format=%s", pending, cwd=work) == (
        "Daily summary: 2026-12-06"
    )


def test_next_publish_finishes_the_pending_deploy(pages_repo, tmp_path, monkeypatch):
    work, remote = pages_repo
    (work / "docs" / "_posts" / "2026-12-06-summary-en.md").write_text(
        "# new\n", encoding="utf-8"
    )
    real_network = github_pages._run_git_network

    def failing_push(args, *, cwd, check=True):
        if args[0] == "push":
            raise GitHubPagesError("git push failed: fatal: GnuTLS, handshake failed")
        return real_network(args, cwd=cwd, check=check)

    monkeypatch.setattr(github_pages, "_run_git_network", failing_push)
    with pytest.raises(GitHubPagesError):
        publish_site(enabled_config(), date="2026-12-06")

    monkeypatch.setattr(github_pages, "_run_git_network", real_network)

    result = publish_site(enabled_config(), date="2026-12-06")

    assert result.status == "unchanged"
    checkout = branch_files(remote, "gh-pages", tmp_path, "pending")
    assert (checkout / "_posts" / "2026-12-06-summary-en.md").read_text(
        encoding="utf-8"
    ) == "# new\n"
    assert git("for-each-ref", "--format=%(refname)", "refs/horizon", cwd=work) == ""


def test_stale_pending_commit_is_dropped(pages_repo, monkeypatch):
    work, _ = pages_repo
    head = git("rev-parse", "HEAD", cwd=work)
    git("update-ref", github_pages._PENDING_REF, head, cwd=work)

    def rejected(args, *, cwd, check=True):
        raise GitHubPagesError("git push failed: ! [rejected] (non-fast-forward)")

    monkeypatch.setattr(github_pages, "_run_git_network", rejected)

    github_pages._publish_pending_pages_commit(work, enabled_config())

    assert git("for-each-ref", "--format=%(refname)", "refs/horizon", cwd=work) == ""


def test_git_timeout_is_reported_as_transient(monkeypatch, tmp_path):
    def boom(*_args, **_kwargs):
        raise subprocess.TimeoutExpired(cmd="git", timeout=1)

    monkeypatch.setattr(github_pages.subprocess, "run", boom)

    completed = github_pages._run_git(
        ["fetch", "origin", "gh-pages"], cwd=tmp_path, check=False, timeout=1
    )

    assert completed.returncode == 124
    assert "timed out" in completed.stderr
    assert github_pages._is_transient_git_error(completed.stderr)


def test_fetch_aborts_when_network_stays_down(monkeypatch, tmp_path):
    def down(args, *, cwd, check=True, timeout=None):
        return subprocess.CompletedProcess(
            ["git", *args],
            128,
            "",
            "fatal: unable to access 'https://github.com/': GnuTLS, "
            "handshake failed: The TLS connection was non-properly terminated.",
        )

    monkeypatch.setattr(github_pages, "_run_git", down)
    monkeypatch.setattr(github_pages.time, "sleep", lambda _seconds: None)

    with pytest.raises(GitHubPagesError, match="fetch"):
        github_pages._fetch_pages_branch(tmp_path, "origin", "gh-pages")
