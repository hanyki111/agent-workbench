import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/project-setup/scripts"))
import workbench


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_inventory(self):
        modules = self.root / "modules"
        self.assertEqual(workbench.module_count(self.root), 0)
        for name in ["archive/old.md", "x/Archive/old.md", "_index.md", "x/empty.md"]:
            path = modules / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("" if name.endswith("empty.md") else "old")
        self.assertEqual(workbench.module_count(self.root), 0)
        (modules / "x/current.md").write_text("flow")
        self.assertEqual(workbench.module_count(self.root), 1)

    def test_custom_base_and_rule(self):
        for base in ("notes", "."):
            (self.root / ".memory-tool.yml").write_text(f'base: "{base}"')
            folder = self.root / base / "modules"
            folder.mkdir(parents=True)
            (folder / "overview.md").write_text("flow")
            (self.root / "AGENTS.md").write_text("Use project-knowledge")
            with patch.object(workbench, "run", return_value=(1, "")), patch.object(workbench, "goal_loop_pairs", return_value=None):
                rows = [r for r in workbench.diagnose(self.root, {}) if r["group"] == "knowledge"]
            self.assertIn(f"1 in {base}/modules", rows[0]["detail"])
            self.assertTrue(rows[1]["ok"])

    def test_old_plugin(self):
        folder = self.root / ".claude/plugins"
        folder.mkdir(parents=True)
        entry = {"scope": "user", "installPath": str(self.root)}
        (folder / "installed_plugins.json").write_text(json.dumps({"plugins": {"agent-workbench@test": [entry]}}))
        skill = self.root / "skills/grilling"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").touch()
        with patch.object(Path, "home", return_value=self.root):
            self.assertEqual(workbench.plugin_skills(), {"grilling"})
