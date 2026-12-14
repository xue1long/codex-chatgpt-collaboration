from __future__ import annotations

import hashlib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills" / "codex-chatgpt-collaboration"
RUNTIME = ROOT / ".codex" / "skills" / "codex-chatgpt-collaboration"


def package_files(package: Path) -> dict[str, bytes]:
    return {
        path.relative_to(package).as_posix(): path.read_bytes()
        for path in package.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }


class ProjectLayoutTests(unittest.TestCase):
    def test_project_runtime_mirror_matches_canonical_skill_package(self) -> None:
        source = package_files(SOURCE)
        runtime = package_files(RUNTIME)
        self.assertTrue(source, "canonical Skill package must contain files")
        self.assertEqual(set(source), set(runtime), "source and runtime file lists must match")
        for relative, content in source.items():
            with self.subTest(path=relative):
                self.assertEqual(
                    hashlib.sha256(content).digest(),
                    hashlib.sha256(runtime[relative]).digest(),
                )


if __name__ == "__main__":
    unittest.main()
