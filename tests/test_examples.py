import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
PLATFORM_WORKFLOW = re.compile(
    r"uses:\s+clavicarius/ci-platform/\.github/workflows/[^@\s]+@v1"
)
PLATFORM_WORKFLOW_REFERENCE = re.compile(
    r"uses:\s+clavicarius/ci-platform/\.github/workflows/[^@\s]+@[^\s]+"
)


class ConsumerExampleTests(unittest.TestCase):
    def test_each_example_has_setup_documentation_and_workflow(self):
        for example in ("node-service", "java-service", "docker-service", "monorepo"):
            with self.subTest(example=example):
                directory = EXAMPLES / example
                self.assertTrue((directory / "README.md").is_file())
                workflows = list((directory / ".github/workflows").glob("*.yml"))
                self.assertTrue(workflows)
                self.assertTrue(
                    any(PLATFORM_WORKFLOW.search(path.read_text()) for path in workflows)
                )
                for path in workflows:
                    references = PLATFORM_WORKFLOW_REFERENCE.findall(path.read_text())
                    self.assertTrue(
                        all(PLATFORM_WORKFLOW.fullmatch(reference) for reference in references),
                        path,
                    )

    def test_node_example_calls_a_single_reusable_workflow(self):
        workflow = (EXAMPLES / "node-service/.github/workflows/quality.yml").read_text()
        calls = PLATFORM_WORKFLOW.findall(workflow)
        self.assertEqual(len(calls), 1)
        self.assertIn("quality-test.yml@v1", calls[0])
        self.assertTrue(
            (EXAMPLES / "node-service/.github/workflows/security.yml").is_file()
        )

    def test_monorepo_composes_quality_and_security_workflows(self):
        workflow = (EXAMPLES / "monorepo/.github/workflows/ci.yml").read_text()
        calls = PLATFORM_WORKFLOW.findall(workflow)
        self.assertGreaterEqual(len(calls), 5)
        self.assertTrue(any("quality-" in call for call in calls))
        self.assertTrue(any("security-" in call for call in calls))
        self.assertNotIn("quality-base-set.yml", workflow)


if __name__ == "__main__":
    unittest.main()
