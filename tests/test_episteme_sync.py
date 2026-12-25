"""Offline guards for the branch handoff. No credentials or real network calls."""
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "sync", Path(__file__).resolve().parents[1] / "tools" / "episteme_sync.py"
)
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class SyncTests(unittest.TestCase):
    def test_release_is_never_an_output(self):
        self.assertNotIn("main", sync.BRANCH.values())
        self.assertEqual([k for k, v in sync.BRANCH.items() if v == "develop"], ["12"])
        with self.assertRaises(RuntimeError):
            sync.publish("12", {"develop": "stable"})

    def test_integration_branches(self):
        self.assertEqual({sync.BRANCH[key] for key in sync.INPUTS}, {
            "integration/j1", "integration/j2", "integration/j3", "integration/candidate"
        })
        for step, inputs in sync.INPUTS.items():
            self.assertTrue(all(sync.BRANCH[i].startswith("feature/") for i in inputs))

    def test_wrong_remote(self):
        with patch.object(sync, "git", return_value="https://github.com/other/example.git"):
            with self.assertRaisesRegex(RuntimeError, "origin"):
                sync.verify_origin()

    def test_unrelated_push_url(self):
        with patch.object(sync, "git", side_effect=[
            "https://github.com/fopearcano/solaris-ai.git", "git@github.com:other/repo.git"
        ]):
            with self.assertRaisesRegex(RuntimeError, "origin"):
                sync.verify_origin()

    def test_dirty_checkout(self):
        url = "https://github.com/fopearcano/solaris-ai.git"
        with patch.object(sync, "git", side_effect=[url, url, " M my-file"]):
            with self.assertRaisesRegex(RuntimeError, "clean worktree"):
                sync.verify_origin()

    def test_wrong_branch(self):
        with patch.object(sync, "git", return_value="main") as git:
            with self.assertRaisesRegex(RuntimeError, "Wrong branch"):
                sync.publish("02", {})
            git.assert_called_once_with("branch", "--show-current")

    def test_missing_parallel_work(self):
        heads = {"develop": "b", "feature/runtime": "b", "feature/engine": "e"}
        with patch.object(sync, "ancestor", return_value=True):
            with self.assertRaisesRegex(RuntimeError, "feature/runtime"):
                list(sync.input_tips("J1", heads))

    def test_combination_rejects_workflow_edits(self):
        heads = {"develop": "b", "feature/runtime": "r", "feature/engine": "e"}
        with patch.object(sync, "ancestor", return_value=True), patch.object(
            sync, "git", return_value=".github/workflows/episteme.yml"
        ):
            with self.assertRaisesRegex(RuntimeError, "automation"):
                list(sync.input_tips("J1", heads))


if __name__ == "__main__":
    unittest.main()
