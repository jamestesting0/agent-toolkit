"""Exercise the CLI in a disposable checkout and user profile."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Installer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.home = self.root / "test user"
        self.home.mkdir()
        self.repo = self.root / "source"
        self.repo.mkdir()
        self.codex = self.home / "custom codex"
        self.env = dict(
            {
                key: value
                for key, value in os.environ.items()
                if not key.startswith("GIT_")
            },
            HOME=str(self.home),
            USERPROFILE=str(self.home),
            CODEX_HOME=str(self.codex),
            PYTHONUTF8="1",
            TMPDIR=tmp.name,
            TMP=tmp.name,
            TEMP=tmp.name,
        )
        for name in ("instructions", "skills", "scripts"):
            shutil.copytree(ROOT / name, self.repo / name)
        shutil.copy2(ROOT / "agent-toolkit", self.repo)
        self.git("init", "-q", "-b", "main")
        self.git("add", ".")
        self.git("commit", "-qm", "initial")
        self.shared = self.home / ".agents/skills"
        self.claude = self.home / ".claude/skills"

    def git(self, *args):
        subprocess.run(
            ["git", "-c", "user.name=test", "-c", "user.email=test@example.org", *args],
            cwd=self.repo,
            env=self.env,
            check=True,
            capture_output=True,
        )

    def cli(self, *args, fails=False):
        result = subprocess.run(
            [sys.executable, "agent-toolkit", *args],
            cwd=self.repo,
            env=self.env,
            encoding="utf-8",
            capture_output=True,
        )
        self.assertEqual(result.returncode != 0, fails, result.stdout + result.stderr)
        return result.stdout.strip()

    def test_defaults(self):
        staged = Path(self.cli("stage"))
        self.assertTrue((staged / "AGENTS.md").is_file())
        self.cli("install", "--dry-run")
        self.assertFalse(self.shared.exists())
        self.cli("install")
        self.cli("status")
        self.assertFalse((self.codex / "AGENTS.md").exists())
        for entry in (self.repo / "skills").glob("*/SKILL.md"):
            for base in (self.shared, self.claude):
                dest = base / entry.parent.name
                self.assertEqual(dest.is_symlink(), os.name != "nt")
                self.assertEqual((dest / "SKILL.md").read_bytes(), entry.read_bytes())
        self.cli("uninstall")
        self.assertEqual(list(self.shared.iterdir()), [])

    def test_copy_update_and_restore(self):
        dest = self.shared / "research"
        dest.mkdir(parents=True)
        (dest / "original").write_bytes(b"original")
        self.codex.mkdir()
        policy = self.codex / "AGENTS.md"
        policy.write_bytes(b"custom")
        args = ["install", "--copy", "--instructions", "--skills", "research"]
        self.cli(*args, fails=True)
        self.assertFalse(self.claude.exists())
        self.cli(*args, "--replace")
        upstream = self.repo
        self.git("clone", "-q", ".", "../client")
        changed = upstream / "skills/research/SKILL.md"
        changed.write_bytes(changed.read_bytes() + b"\nupdated\n")
        self.git("commit", "-qam", "refresh")
        self.repo = self.root / "client"
        self.cli("update")
        for base in (self.shared, self.claude):
            self.assertEqual([p.name for p in base.iterdir()], ["research"])
            self.assertEqual(
                (base / "research/SKILL.md").read_bytes(),
                (self.repo / "skills/research/SKILL.md").read_bytes(),
            )
        for path in (
            policy,
            self.home / ".claude/CLAUDE.md",
            self.home / ".gemini/config/AGENTS.md",
        ):
            self.assertEqual(
                path.read_bytes(), (self.repo / "instructions/AGENTS.md").read_bytes()
            )
        extra = dest / "personal.txt"
        extra.write_bytes(b"keep")
        self.cli("update", "--local", fails=True)
        self.cli("uninstall", fails=True)
        self.assertEqual(extra.read_bytes(), b"keep")
        extra.unlink()
        self.cli("uninstall")
        self.assertEqual(policy.read_bytes(), b"custom")
        self.assertEqual((dest / "original").read_bytes(), b"original")

    def test_partial_failure_restores_original(self):
        self.shared.mkdir(parents=True)
        original = self.shared / "research"
        original.write_bytes(b"keep")
        self.claude.parent.mkdir()
        self.claude.write_bytes(b"blocked")
        self.cli("install", "--copy", "--replace", "--skills", "research", fails=True)
        self.assertEqual(original.read_bytes(), b"keep")
        self.claude.unlink()
        self.cli("install", "--copy", "--replace", "--skills", "research")
        self.cli("uninstall")


if __name__ == "__main__":
    unittest.main()
