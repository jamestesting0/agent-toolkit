"""Exercise the CLI in a disposable checkout and user profile."""

import json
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
        for name in ("instructions", "skills", "scripts", "manual"):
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

    def test_antigravity_policy_migration(self):
        shared = self.home / ".agents/AGENTS.md"
        profile = self.home / ".t3/userdata/providers/antigravity/local"
        self.cli("install", "--copy", "--agents", "antigravity", "--instructions")
        self.assertEqual(shared.read_bytes(), (self.repo / "instructions/AGENTS.md").read_bytes())
        native = self.home / ".gemini/config/skills"
        self.assertTrue((native / "research/SKILL.md").is_file())
        (profile / "antigravity-acp").mkdir(parents=True)
        self.cli("update", "--local")
        policy = profile / "config/AGENTS.md"
        self.assertEqual(policy.read_bytes(), shared.read_bytes())
        self.cli("uninstall")
        self.assertFalse(policy.exists())
        self.assertFalse((native / "research").exists())
        self.assertFalse(shared.exists())

    def test_defaults(self):
        staged = Path(self.cli("stage"))
        self.assertTrue((staged / "AGENTS.md").is_file())
        self.cli("install", "--dry-run")
        self.assertFalse(self.shared.exists())
        self.cli("install")
        self.cli("status")
        self.assertFalse((self.codex / "AGENTS.md").exists())
        for base in (
            self.shared,
            self.home / ".gemini/config/skills",
            self.claude,
            self.codex / "skills",
            self.home / ".cursor/skills",
            staged / "skills",
        ):
            for manual_name in ("deep-init", "garden-codebase", "polish-loop"):
                self.assertFalse((base / manual_name).exists())
        for entry in (self.repo / "skills").glob("*/SKILL.md"):
            for base in (self.shared, self.claude):
                dest = base / entry.parent.name
                self.assertEqual(dest.is_symlink(), os.name != "nt")
                self.assertEqual((dest / "SKILL.md").read_bytes(), entry.read_bytes())
        self.cli("uninstall")
        self.assertEqual(list(self.shared.iterdir()), [])

    def test_manual_skill_is_private_and_survives_update(self):
        args = ["install", "--with-deep-init", "--skills", "research"]
        for mode in ([], ["--copy"]):
            with self.subTest(mode=mode):
                self.cli(*args, *mode)
                source = self.repo / "manual/deep-init/SKILL.md"
                with source.open("a", encoding="utf-8") as skill:
                    skill.write("\nUpdated guide.\n")
                self.cli("update", "--local")
                paths = [
                    base / "deep-init"
                    for base in (
                        self.codex / "skills",
                        self.claude,
                        self.home / ".gemini/config/skills",
                        self.home / ".cursor/skills",
                    )
                ]
                self.assertFalse((self.shared / "deep-init").exists())
                for path in paths:
                    installed = (path / "SKILL.md").read_text(encoding="utf-8")
                    self.assertEqual(
                        installed.split("---", 2)[2],
                        source.read_text(encoding="utf-8").split("---", 2)[2],
                    )
                    frontmatter = installed.split("---", 2)[1]
                    self.assertIn(
                        "disable-model-invocation: true", frontmatter.splitlines()
                    )
                    metadata = (path / "agents/openai.yaml").read_text(encoding="utf-8")
                    self.assertIn(
                        "policy:\n  allow_implicit_invocation: false", metadata
                    )
                self.cli("uninstall")
                for path in paths:
                    self.assertFalse(os.path.lexists(path))

    def test_polish_loop_explicit_install_and_update(self):
        args = ("install", "--copy", "--manual", "polish-loop", "--skills", "research")
        source = self.repo / "manual/polish-loop/SKILL.md"
        native = (
            self.codex / "skills",
            self.claude,
            self.home / ".gemini/config/skills",
            self.home / ".cursor/skills",
        )
        excluded = (self.shared,)
        preview = self.cli(*args, "--dry-run")
        self.assertIn("manual/polish-loop", preview.replace("\\", "/"))
        for base in (*native, *excluded):
            self.assertFalse(base.exists())

        self.cli(*args)
        self.assertIn("Manual command: polish-loop", self.cli("status"))
        for base in native:
            installed = (base / "polish-loop/SKILL.md").read_text(encoding="utf-8")
            self.assertEqual(
                installed,
                source.read_text(encoding="utf-8").replace(
                    "---\n", "---\ndisable-model-invocation: true\n", 1
                ),
            )
            metadata = (base / "polish-loop/agents/openai.yaml").read_text(encoding="utf-8")
            self.assertIn("allow_implicit_invocation: false", metadata)
            for other in ("deep-init", "garden-codebase"):
                self.assertFalse((base / other).exists())
        for base in excluded:
            self.assertFalse((base / "polish-loop").exists())

        with source.open("a", encoding="utf-8") as skill:
            skill.write("\nUpdated Polish Loop checklist fixture.\n")
        self.cli("update", "--local")
        for base in native:
            content = (base / "polish-loop/SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(content.endswith("Updated Polish Loop checklist fixture.\n"))
            self.assertFalse((base / "garden-codebase").exists())
        self.cli("uninstall")
        for base in (*native, *excluded):
            self.assertFalse(os.path.lexists(base / "polish-loop"))

    def test_manual_skill_respects_selected_host(self):
        self.cli("install", "--with-manual", "--manual", "garden-codebase", fails=True)
        self.assertFalse(self.shared.exists())
        self.cli("install", "--agents", "antigravity", "--with-manual", "--skills", "research")
        for name in ("deep-init", "garden-codebase", "polish-loop"):
            installed = (
                self.home / ".gemini/config/skills" / name / "SKILL.md"
            ).read_text(encoding="utf-8")
            self.assertIn(
                "disable-model-invocation: true", installed.split("---", 2)[1].splitlines()
            )
            self.assertFalse((self.shared / name).exists())
        self.assertFalse(self.claude.exists())
        self.assertFalse((self.codex / "skills").exists())
        self.assertFalse((self.home / ".cursor").exists())
        self.cli("uninstall")
        for name in ("deep-init", "garden-codebase", "polish-loop"):
            self.assertFalse(os.path.lexists(self.home / ".gemini/config/skills" / name))

        self.cli("install", "--agents", "codex", "--with-deep-init")
        self.assertTrue((self.codex / "skills/deep-init/SKILL.md").is_file())
        self.assertFalse((self.codex / "skills/garden-codebase").exists())
        self.assertFalse(self.claude.exists())
        self.assertEqual(list((self.home / ".gemini/config/skills").iterdir()), [])
        self.assertFalse((self.home / ".cursor").exists())
        self.assertFalse((self.shared / "deep-init").exists())
        self.cli("uninstall")

    def test_update_backfills_newly_supported_manual_host(self):
        self.cli(
            "install",
            "--agents",
            "antigravity",
            "claude",
            "codex",
            "--with-manual",
            "--skills",
            "research",
        )
        manifest = self.home / ".local/share/agent-toolkit/install.json"
        data = json.loads(manifest.read_text())
        for name in ("deep-init", "garden-codebase", "polish-loop"):
            dest = self.home / ".gemini/config/skills" / name
            if dest.is_symlink():
                dest.unlink()
            else:
                shutil.rmtree(dest)
            data["links"].pop(str(dest))
        manifest.write_text(json.dumps(data))

        self.cli("update", "--local")
        for name in ("deep-init", "garden-codebase", "polish-loop"):
            self.assertTrue((self.home / ".gemini/config/skills" / name / "SKILL.md").is_file())
            self.assertTrue((self.claude / name / "SKILL.md").is_file())
            self.assertTrue((self.codex / "skills" / name / "SKILL.md").is_file())
            self.assertFalse((self.shared / name).exists())
        updated = json.loads(manifest.read_text())
        codex_manual = [
            dest
            for dest, resource in updated["links"].items()
            if resource == "manual/garden-codebase" and str(self.codex) in dest
        ]
        self.assertEqual(codex_manual, [str(self.codex / "skills/garden-codebase")])
        self.cli("uninstall")

    def test_with_manual_syncs_added_and_retired_manual_commands(self):
        self.cli("install", "--with-manual", "--skills", "research")
        native = (
            self.codex / "skills",
            self.claude,
            self.home / ".gemini/config/skills",
            self.home / ".cursor/skills",
        )
        for name in ("deep-init", "garden-codebase", "polish-loop"):
            self.assertFalse((self.shared / name).exists())
            for base in native:
                installed = (base / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("disable-model-invocation: true", installed.split("---", 2)[1].splitlines())
                metadata = (base / name / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn("policy:\n  allow_implicit_invocation: false", metadata)
                if name == "garden-codebase":
                    self.assertTrue((base / name / "references/session-ledger.md").is_file())
        # Add a manual command and retire garden-codebase; update should follow both.
        shutil.copytree(self.repo / "manual/garden-codebase", self.repo / "manual/extra-cmd")
        shutil.rmtree(self.repo / "manual/garden-codebase")
        self.cli("update", "--local")
        for base in native:
            self.assertTrue((base / "extra-cmd/SKILL.md").is_file())
            self.assertFalse(os.path.lexists(base / "garden-codebase"))
        self.cli("uninstall")
        for base in native:
            self.assertFalse(os.path.lexists(base / "extra-cmd"))
            self.assertFalse(os.path.lexists(base / "deep-init"))
            self.assertFalse(os.path.lexists(base / "polish-loop"))

    def test_explicit_manual_selection_stays_scoped_and_legacy_full_upgrades(self):
        # Explicit --manual selection does not pick up later manual additions.
        self.cli("install", "--manual", "garden-codebase", "--skills", "research")
        self.assertTrue((self.codex / "skills/garden-codebase/SKILL.md").is_file())
        self.assertFalse((self.codex / "skills/deep-init").exists())
        shutil.copytree(self.repo / "manual/deep-init", self.repo / "manual/later-cmd")
        self.cli("update", "--local")
        self.assertFalse((self.codex / "skills/later-cmd").exists())
        self.assertFalse((self.codex / "skills/deep-init").exists())
        self.cli("uninstall")
        shutil.rmtree(self.repo / "manual/later-cmd")

        # Legacy install that enabled the full manual catalog at its revision upgrades on update.
        shutil.rmtree(self.repo / "manual/garden-codebase")
        shutil.rmtree(self.repo / "manual/polish-loop")
        self.git("add", "-A")
        self.git("commit", "-qm", "single manual command baseline")
        self.cli("install", "--with-deep-init", "--skills", "research")
        manifest = self.home / ".local/share/agent-toolkit/install.json"
        data = json.loads(manifest.read_text())
        data.pop("follow_manual", None)
        manifest.write_text(json.dumps(data))
        for name in ("garden-codebase", "polish-loop"):
            shutil.copytree(ROOT / "manual" / name, self.repo / "manual" / name)
        self.cli("update", "--local")
        for base in (
            self.codex / "skills",
            self.claude,
            self.home / ".gemini/config/skills",
            self.home / ".cursor/skills",
        ):
            self.assertTrue((base / "deep-init/SKILL.md").is_file())
            self.assertTrue((base / "garden-codebase/SKILL.md").is_file())
            self.assertTrue((base / "polish-loop/SKILL.md").is_file())
        self.assertFalse((self.shared / "garden-codebase").exists())
        self.assertFalse((self.shared / "polish-loop").exists())
        self.cli("uninstall")

    def test_full_update_follows_catalog_and_restores_displaced_skill(self):
        original = self.shared / "research"
        original.mkdir(parents=True)
        (original / "personal").write_bytes(b"mine")
        self.cli("install", "--replace", "--with-deep-init", "--instructions")
        # Older installations recorded the selected names but did not record the mode.
        manifest = self.home / ".local/share/agent-toolkit/install.json"
        data = json.loads(manifest.read_text())
        data.pop("follow_defaults", None)
        manifest.write_text(json.dumps(data))
        self.git("clone", "-q", ".", "../client")
        self.git("mv", "skills/research", "skills/new-skill")
        self.git("commit", "-qm", "change default skills")
        self.repo = self.root / "client"
        self.cli("update")
        for base in (self.shared, self.claude):
            self.assertTrue((base / "new-skill/SKILL.md").is_file())
        self.assertEqual((original / "personal").read_bytes(), b"mine")
        self.assertFalse(os.path.lexists(self.claude / "research"))
        self.assertTrue((self.codex / "skills/deep-init/SKILL.md").exists())
        self.assertTrue((self.codex / "AGENTS.md").exists())
        self.cli("uninstall")
        self.assertFalse(os.path.lexists(self.shared / "new-skill"))
        self.assertTrue((original / "personal").exists())

    def test_new_skill_conflict_keeps_previous_install(self):
        self.cli("install", "--copy")
        (self.repo / "skills/research").rename(self.repo / "skills/added")
        conflict = self.claude / "added"
        conflict.write_bytes(b"mine")
        self.cli("update", "--local", fails=True)
        self.cli("status")
        self.assertEqual(conflict.read_bytes(), b"mine")
        self.assertTrue((self.shared / "research/SKILL.md").exists())
        self.assertFalse((self.shared / "added").exists())
        conflict.unlink()
        self.cli("update", "--local")
        self.assertTrue((self.shared / "added/SKILL.md").exists())
        self.assertFalse((self.claude / "research").exists())

    def test_explicit_selection_migrates_git_without_other_additions(self):
        (self.repo / "skills/git-master").rename(self.repo / "skills/git")
        self.cli("install", "--skills", "git", "research")
        (self.repo / "skills/git").rename(self.repo / "skills/git-master")
        shutil.rmtree(self.repo / "skills/research")
        self.cli("update", "--local")
        self.assertEqual([p.name for p in self.shared.iterdir()], ["git-master"])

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

    def test_update_reexecs_updated_installer_script(self):
        # Simulate an older checkout pulling an upstream commit that edits agent-toolkit
        # AND adds a new manual command; the newly pulled script must execute in one pass.
        shutil.rmtree(self.repo / "manual/garden-codebase")
        shutil.rmtree(self.repo / "manual/polish-loop")
        self.git("add", "-A")
        self.git("commit", "-qm", "single manual command baseline")
        self.git("clone", "-q", ".", "../client")
        client = self.root / "client"

        # Install from client at baseline (with --with-deep-init, legacy manifest without follow_manual)
        upstream = self.repo
        self.repo = client
        self.cli("install", "--with-deep-init", "--skills", "research")
        manifest = self.home / ".local/share/agent-toolkit/install.json"
        data = json.loads(manifest.read_text())
        data.pop("follow_manual", None)
        manifest.write_text(json.dumps(data))

        # Upstream updates agent-toolkit itself (adding a distinct marker line) AND adds manual commands.
        self.repo = upstream
        for name in ("garden-codebase", "polish-loop"):
            shutil.copytree(ROOT / "manual" / name, self.repo / "manual" / name)
        script = self.repo / "agent-toolkit"
        text = script.read_text(encoding="utf-8")
        marker = 'print("REEXEC_MARKER_VERIFIED")'
        script.write_text(
            text.replace('print("Verified", revision, "in", STATE)', f'{marker}\n        print("Verified", revision, "in", STATE)'),
            encoding="utf-8",
        )
        self.git("add", "-A")
        self.git("commit", "-qm", "self-update script and add manual commands")

        # 1. Plain `update` must re-exec the newly pulled script AND auto-upgrade legacy
        #    full-manual installs without passing --with-manual.
        self.repo = client
        out = self.cli("update")
        self.assertIn("REEXEC_MARKER_VERIFIED", out)
        for base in (
            self.codex / "skills",
            self.claude,
            self.home / ".gemini/config/skills",
            self.home / ".cursor/skills",
        ):
            self.assertTrue((base / "deep-init/SKILL.md").is_file())
            self.assertTrue((base / "garden-codebase/SKILL.md").is_file())
            self.assertTrue((base / "polish-loop/SKILL.md").is_file())
        updated = json.loads(manifest.read_text())
        self.assertTrue(updated["follow_manual"])

        # 2. A second self-update must also forward explicit update flags (--no-manual) across re-exec.
        self.repo = upstream
        script.write_text(
            script.read_text(encoding="utf-8").replace("REEXEC_MARKER_VERIFIED", "REEXEC_FLAGS_VERIFIED"),
            encoding="utf-8",
        )
        self.git("commit", "-qam", "second self-update script change")
        self.repo = client
        out2 = self.cli("update", "--no-manual")
        self.assertIn("REEXEC_FLAGS_VERIFIED", out2)
        for base in (
            self.codex / "skills",
            self.claude,
            self.home / ".gemini/config/skills",
            self.home / ".cursor/skills",
        ):
            self.assertFalse(os.path.lexists(base / "deep-init"))
            self.assertFalse(os.path.lexists(base / "garden-codebase"))
            self.assertFalse(os.path.lexists(base / "polish-loop"))
        self.cli("uninstall")

    def test_aliased_private_skills_root_rejected(self):
        def make_dir_link(link_path: Path, target_path: Path):
            link_path.parent.mkdir(parents=True, exist_ok=True)
            if os.name == "nt":
                subprocess.run(
                    ["cmd", "/c", "mklink", "/J", str(link_path), str(target_path)],
                    check=True,
                    capture_output=True,
                )
            else:
                link_path.symlink_to(target_path)

        def remove_dir_link(link_path: Path):
            if os.name == "nt":
                os.rmdir(link_path)
            else:
                link_path.unlink()

        # 0. Dangling links BEFORE ~/.agents/skills even exists must fail cleanly with zero leaks!
        gemini_skills = self.home / ".gemini/config/skills"
        make_dir_link(gemini_skills, self.shared)
        self.cli("install", "--agents", "antigravity", "--with-manual", "--skills", "research", fails=True)
        self.assertFalse(self.shared.exists())
        remove_dir_link(gemini_skills)

        make_dir_link(self.codex / "skills", self.shared)
        self.cli("install", "--agents", "codex", "--with-deep-init", "--skills", "research", fails=True)
        self.assertFalse(self.shared.exists())
        remove_dir_link(self.codex / "skills")

        # 1. Existing ~/.agents/skills + ~/.gemini/config/skills -> ~/.agents/skills must fail cleanly.
        self.shared.mkdir(parents=True)
        make_dir_link(gemini_skills, self.shared)
        self.cli("install", "--agents", "antigravity", "--with-manual", "--skills", "research", fails=True)
        self.assertFalse((self.shared / "deep-init").exists())
        self.assertFalse((self.shared / "research").exists())
        remove_dir_link(gemini_skills)

        # 2. Symlinked ancestor (~/.claude -> ~/.agents) must fail cleanly on single-host claude install.
        make_dir_link(self.home / ".claude", self.home / ".agents")
        self.cli("install", "--agents", "claude", "--with-manual", "--skills", "research", fails=True)
        self.assertFalse((self.shared / "deep-init").exists())
        remove_dir_link(self.home / ".claude")

        # 3. Caught during update when a host root is aliased later.
        self.cli("install", "--agents", "codex", "--skills", "research")
        make_dir_link(self.codex / "skills", self.shared)
        self.cli("update", "--local", "--with-manual", fails=True)
        self.assertFalse((self.shared / "deep-init").exists())
        remove_dir_link(self.codex / "skills")
        self.cli("uninstall")

        # 4. Circular symlink loop fails cleanly (no unhandled Python traceback).
        if os.name != "nt":
            loop_a = self.home / ".gemini/config/skills"
            loop_b = self.home / ".gemini/config/loop_target"
            loop_a.parent.mkdir(parents=True, exist_ok=True)
            loop_a.symlink_to(loop_b)
            loop_b.symlink_to(loop_a)
            res = subprocess.run(
                [sys.executable, "agent-toolkit", "install", "--agents", "antigravity", "--skills", "research"],
                cwd=self.repo,
                env=self.env,
                encoding="utf-8",
                capture_output=True,
            )
            self.assertNotEqual(res.returncode, 0)
            self.assertNotIn("Traceback", res.stderr)
            loop_a.unlink()
            loop_b.unlink()

    def test_update_adopts_matching_antigravity_policy_and_preserves_custom(self):
        for mode in ([], ["--copy"]):
            if not mode and os.name == "nt":
                continue
            with self.subTest(mode=mode):
                self.cli("install", *mode, "--agents", "antigravity", "--instructions", "--skills", "research")
                profile_copy = self.home / ".t3/userdata/providers/antigravity/prof-copy"
                profile_link = self.home / ".t3/userdata/providers/antigravity/prof-link"
                profile_custom = self.home / ".t3/userdata/providers/antigravity/prof-custom"
                for prof in (profile_copy, profile_link, profile_custom):
                    (prof / "antigravity-acp").mkdir(parents=True)
                    (prof / "config").mkdir(parents=True)

                copy_path = profile_copy / "config/AGENTS.md"
                link_path = profile_link / "config/AGENTS.md"
                custom_path = profile_custom / "config/AGENTS.md"
                custom_path.write_bytes(b"custom user instructions")
                current_policy = self.home / ".local/share/agent-toolkit/current/AGENTS.md"
                # Test BOTH a byte-identical regular file AND (on POSIX) a matching symlink in BOTH modes.
                copy_path.write_bytes(current_policy.read_bytes())
                if os.name != "nt":
                    link_path.symlink_to(current_policy)
                else:
                    link_path.write_bytes(current_policy.read_bytes())

                out = self.cli("update", "--local")
                self.assertIn("Preserved unmanaged instructions", out)
                manifest = json.loads((self.home / ".local/share/agent-toolkit/install.json").read_text())
                self.assertIn(str(copy_path), manifest["links"])
                self.assertIn(str(link_path), manifest["links"])
                self.assertNotIn(str(custom_path), manifest["links"])

                # Subsequent AGENTS.md edit must update BOTH adopted profiles while preserving custom.
                source_policy = self.repo / "instructions/AGENTS.md"
                orig_bytes = source_policy.read_bytes()
                source_policy.write_bytes(orig_bytes + b"\nUpdated policy line.\n")
                self.cli("update", "--local")
                self.assertEqual(copy_path.read_bytes(), source_policy.read_bytes())
                self.assertEqual(link_path.read_bytes(), source_policy.read_bytes())
                self.assertEqual(custom_path.read_bytes(), b"custom user instructions")

                self.cli("uninstall")
                self.assertFalse(os.path.lexists(copy_path))
                self.assertFalse(os.path.lexists(link_path))
                self.assertEqual(custom_path.read_bytes(), b"custom user instructions")
                for prof in (profile_copy, profile_link, profile_custom):
                    shutil.rmtree(prof)
                source_policy.write_bytes(orig_bytes)

    @unittest.skipIf(os.name == "nt", "POSIX symlink test")
    def test_update_adopts_equivalent_per_skill_symlink(self):
        self.cli("install", "--agents", "codex", "--skills", "research")
        gemini_skills = self.home / ".gemini/config/skills"
        gemini_skills.mkdir(parents=True)
        # Equivalent per-skill symlink pointing via ~/.agents/skills/research -> CURRENT/skills/research
        (gemini_skills / "research").symlink_to(self.shared / "research")
        self.cli("update", "--local", "--agents", "codex", "antigravity")
        current = self.home / ".local/share/agent-toolkit/current"
        self.assertEqual((gemini_skills / "research").readlink(), current / "skills/research")
        self.cli("uninstall")
        self.assertFalse(os.path.lexists(gemini_skills / "research"))

    def test_update_in_place_reconfiguration_and_status_hint(self):
        self.codex.mkdir(parents=True)
        orig_policy = self.codex / "AGENTS.md"
        orig_policy.write_bytes(b"original codex policy")
        self.cli(
            "install",
            "--copy",
            "--replace",
            "--agents",
            "codex",
            "--with-deep-init",
            "--skills",
            "research",
            "--instructions",
        )
        status_out = self.cli("status")
        self.assertIn("Additional manual commands available:", status_out)
        self.assertIn("garden-codebase", status_out)
        self.assertIn("polish-loop", status_out)

        # Mutual-exclusion flag checks
        self.cli("update", "--local", "--skills", "research", "--all-skills", fails=True)
        self.cli("update", "--local", "--with-manual", "--no-manual", fails=True)
        self.cli("update", "--local", "--instructions", "--no-instructions", fails=True)

        # Expand in place: add antigravity, all manual commands, all everyday skills, and instructions.
        self.cli(
            "update",
            "--local",
            "--agents",
            "codex",
            "antigravity",
            "--all-skills",
            "--with-manual",
            "--instructions",
        )
        self.assertTrue((self.home / ".gemini/config/skills/visual-review/SKILL.md").is_file())
        self.assertTrue((self.home / ".gemini/config/skills/visual-review/references/craft-checklist.md").is_file())
        self.assertTrue((self.home / ".gemini/config/skills/polish-loop/SKILL.md").is_file())
        self.assertTrue((self.codex / "AGENTS.md").is_file())
        self.assertTrue((self.home / ".gemini/config/AGENTS.md").is_file())
        self.assertNotIn("Additional manual commands available:", self.cli("status"))

        # Shrink in place: --no-instructions must restore original backed-up codex AGENTS.md!
        self.cli(
            "update",
            "--local",
            "--agents",
            "codex",
            "--skills",
            "research",
            "--no-manual",
            "--no-instructions",
        )
        self.assertFalse(os.path.lexists(self.codex / "skills/deep-init"))
        self.assertEqual(orig_policy.read_bytes(), b"original codex policy")
        self.assertFalse(os.path.lexists(self.home / ".gemini/config/skills/research"))
        self.assertTrue((self.shared / "research/SKILL.md").is_file())
        self.cli("uninstall")
        self.assertEqual(orig_policy.read_bytes(), b"original codex policy")

    def test_adopt_rollback_on_partial_apply_failure(self):
        self.cli("install", "--copy", "--agents", "antigravity", "--instructions", "--skills", "research")
        profile = self.home / ".t3/userdata/providers/antigravity/prof-rb"
        (profile / "antigravity-acp").mkdir(parents=True)
        (profile / "config").mkdir(parents=True)
        adopted = profile / "config/AGENTS.md"
        current_policy = self.home / ".local/share/agent-toolkit/current/AGENTS.md"
        adopted_bytes = current_policy.read_bytes()
        adopted.write_bytes(adopted_bytes)
        # Block claude skills parent with a regular file so adding claude fails mid-apply AFTER adopting!
        (self.home / ".claude").write_bytes(b"blocker")
        self.cli("update", "--local", "--agents", "antigravity", "claude", fails=True)
        # Adopted profile file and previous install must both survive intact.
        self.assertEqual(adopted.read_bytes(), adopted_bytes)
        self.cli("status")
        (self.home / ".claude").unlink()
        self.cli("uninstall")
        shutil.rmtree(profile)


if __name__ == "__main__":
    unittest.main()
