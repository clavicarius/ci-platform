import os
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/quality-test.yml"


def step(name):
    return WORKFLOW.read_text().split(f"      - name: {name}\n", 1)[1].split(
        "\n      - name:", 1
    )[0]


def run_step(name, cwd, env):
    body = step(name).split("        run: ", 1)[1]
    if body.startswith("|\n"):
        command = textwrap.dedent(body[2:])
    elif body.startswith(">-\n"):
        command = " ".join(line.strip() for line in body[3:].splitlines())
    else:
        command = body.splitlines()[0]
    return subprocess.run(
        ["bash", "-e", "-o", "pipefail", "-c", command],
        cwd=cwd,
        env={**os.environ, **env},
        capture_output=True,
        text=True,
        check=False,
    )


class QualityTestWorkflowTests(unittest.TestCase):
    def test_framework_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            for framework in ("php", "python", "javascript", "dotnet"):
                with self.subTest(framework=framework):
                    result = run_step(
                        "Validate framework", directory, {"FRAMEWORK": framework}
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
            result = run_step(
                "Validate framework", directory, {"FRAMEWORK": "$(touch injected)"}
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((Path(directory) / "injected").exists())

    def test_test_commands_and_failure_propagation(self):
        cases = (
            ("Run PHPUnit", "vendor/bin/phpunit", "--coverage-clover"),
            ("Run pytest", "python", "--cov-report=xml:test-results/coverage.xml"),
            ("Run npm test", "npm", "test"),
            ("Run dotnet test", "dotnet", "XPlat Code Coverage"),
        )
        for name, executable, expected in cases:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                executable_path = root / executable
                executable_path.parent.mkdir(parents=True, exist_ok=True)
                executable_path.write_text(
                    '#!/bin/sh\nprintf "%s\\n" "$@" > "$ARGS_FILE"\nexit "$EXIT_CODE"\n'
                )
                executable_path.chmod(0o755)
                env = {
                    "PATH": f"{root}{os.pathsep}{os.environ['PATH']}",
                    "ARGS_FILE": str(root / "args"),
                    "EXIT_CODE": "0",
                }
                result = run_step(name, root, env)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(expected, (root / "args").read_text())
                result = run_step(name, root, {**env, "EXIT_CODE": "1"})
                self.assertNotEqual(result.returncode, 0)

    def test_artifacts_are_uploaded_after_failure(self):
        upload = step("Upload test results and coverage")
        self.assertIn("if: ${{ !cancelled() }}", upload)
        self.assertIn("path: ${{ inputs.working-directory }}/test-results/", upload)
        self.assertIn("name: ${{ inputs.artifact-name }}", upload)
        self.assertIn("workflow_call:", WORKFLOW.read_text())


if __name__ == "__main__":
    unittest.main()
