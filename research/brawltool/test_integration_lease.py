"""Integration must fail before any Git action without its exclusive lease."""
import unittest
from unittest.mock import patch
from . import common, ops


class IntegrationLeaseTests(unittest.TestCase):
    def test_integrate_refuses_before_git_when_gate_fails(self):
        runner = common.Runner(lambda _: None)
        with patch.object(ops, "require_main"), patch.object(runner, "run", return_value=(2, "parallel lease active")) as run, patch.object(ops, "git") as git:
            with self.assertRaisesRegex(common.ToolError, "exclusive main integration lease"):
                ops.integrate(runner, "codex/parallel")
            git.assert_not_called()
            self.assertIn("--require-integration", [str(x) for x in run.call_args.args[0]])


if __name__ == "__main__":
    unittest.main()
