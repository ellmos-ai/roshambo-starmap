"""Metadata, CI matrix, PEP 621/639, and repository hygiene contract tests."""

from __future__ import annotations

import unittest
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python 3.10 fallback
    import tomli as tomllib  # type: ignore[no-redef]

ROOT = Path(__file__).resolve().parent.parent


class TestPackagingAndPytestContracts(unittest.TestCase):
    """Validate PEP 621/639 metadata and pytest/ruff configuration."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))

    def test_pep621_and_pep639_metadata(self) -> None:
        project = self.pyproject["project"]
        self.assertEqual(project["name"], "roshambo-starmap")
        self.assertEqual(project["version"], "0.1.0")
        self.assertEqual(project["license"], "MIT")
        self.assertEqual(project["license-files"], ["LICENSE"])
        self.assertEqual(project["requires-python"], ">=3.10")

        # PEP 639 forbids pairing SPDX license strings with OSI license classifiers.
        classifiers = project.get("classifiers", [])
        self.assertFalse(
            any(c.startswith("License :: OSI Approved ::") for c in classifiers),
            "Redundant OSI license classifier alongside PEP 639 license string",
        )

        urls = project.get("urls", {})
        required_urls = (
            "Repository",
            "Changelog",
            "Contributing",
            "Code of Conduct",
            "Security",
        )
        for required_key in required_urls:
            self.assertIn(required_key, urls)

    def test_pytest_options_have_no_relative_basetemp(self) -> None:
        pytest_cfg = self.pyproject["tool"]["pytest"]["ini_options"]
        addopts = pytest_cfg.get("addopts", "")
        self.assertNotIn("--basetemp", addopts)
        self.assertIn("--strict-markers", addopts)
        self.assertTrue(pytest_cfg.get("xfail_strict"))
        norecursedirs = pytest_cfg.get("norecursedirs", [])
        self.assertIn(".pytest_temp", norecursedirs)
        self.assertIn(".pytest_tmp*", norecursedirs)

    def test_ruff_excludes_verbatim_field_run_modules(self) -> None:
        ruff_cfg = self.pyproject["tool"]["ruff"]
        excluded = ruff_cfg.get("extend-exclude", [])
        for target in ("render.py", "starmap", "_scripts", "tests/test_projection.py"):
            self.assertIn(target, excluded)


class TestGitignoreAndCiContracts(unittest.TestCase):
    """Verify .gitignore guards, CI matrix, and governance/P-022 entrypoints."""

    def test_gitignore_blocks_caches_locks_and_internal_logs(self) -> None:
        gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
        for pattern in (
            ".pytest_cache/",
            ".pytest_temp/",
            ".pytest_tmp*/",
            ".ruff_cache/",
            "LOCK*.txt",
            "MARKETING-LOG.txt",
            "TO-DECIDE-USER*",
            "TASKPLAN_*.md",
        ):
            self.assertIn(pattern, gitignore)

    def test_ci_workflow_covers_three_os_and_python_310_to_313(self) -> None:
        ci_text = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        for expected in (
            "ubuntu-latest",
            "windows-latest",
            "macos-latest",
            '"3.10"',
            '"3.11"',
            '"3.12"',
            '"3.13"',
            "workflow_dispatch:",
            "contents: read",
            '"setuptools>=77.0.3" wheel',
            "pip check",
            "pip install --no-build-isolation --dry-run .",
            "ruff check",
            "pytest",
            "unittest discover",
        ):
            self.assertIn(expected, ci_text)

    def test_dependabot_and_issue_templates_exist(self) -> None:
        self.assertTrue((ROOT / ".github" / "dependabot.yml").is_file())
        self.assertTrue((ROOT / ".github" / "ISSUE_TEMPLATE" / "config.yml").is_file())
        self.assertTrue((ROOT / ".github" / "ISSUE_TEMPLATE" / "bug_report.md").is_file())
        self.assertTrue((ROOT / ".github" / "ISSUE_TEMPLATE" / "feature_request.md").is_file())

    def test_governance_and_p022_files_exist_and_align(self) -> None:
        for rel in (
            "LICENSE",
            "MANIFEST.in",
            "CHANGELOG.md",
            "CONTRIBUTING.md",
            "CODE_OF_CONDUCT.md",
            "SECURITY.md",
            "SKILL.md",
            "llm.txt",
            "llms.txt",
        ):
            self.assertTrue((ROOT / rel).is_file(), f"Missing expected file: {rel}")

        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("## [Unreleased]", changelog)

        code_of_conduct = (ROOT / "CODE_OF_CONDUCT.md").read_text(encoding="utf-8")
        self.assertNotIn("lukas@", code_of_conduct.lower())

        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("assets/banner-starmap.png", readme)
        self.assertIn("Verification & governance", readme)


if __name__ == "__main__":
    unittest.main()
