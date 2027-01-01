"""Offline library validator tests. Run python -B scripts/test_check_library.py."""
from pathlib import Path
import tempfile
import unittest

from check_library import compare, validate_source, verify

SAMPLE = "---\nname: demo\ndescription: Example\n---\nExample body\n"


class LibraryChecks(unittest.TestCase):
    """Use only temporary synthetic files and the standard library."""

    def setUp(self) -> None:
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.root = Path(self.scratch.name)
        self.folder = self.root / "demo"
        self.folder.mkdir()
        self.source = self.folder / "SKILL.md"

    def test_valid_skill(self) -> None:
        self.source.write_text(SAMPLE, encoding="utf-8")
        validate_source(self.folder)

    def test_missing_file_or_metadata(self) -> None:
        with self.assertRaises(ValueError):
            validate_source(self.folder)
        for sample in ("", "text", SAMPLE.replace("demo", "other"),
                       SAMPLE.replace("Example\n", "\n"), SAMPLE.replace("---\n", "", 1),
                       SAMPLE.replace("Example body", ""), SAMPLE.replace("name:", "name: demo\nname:")):
            with self.subTest(sample=sample):
                self.source.write_text(sample, encoding="utf-8")
                with self.assertRaises(ValueError):
                    validate_source(self.folder)

    def test_missing_and_empty_library(self) -> None:
        with self.assertRaises(ValueError):
            verify(self.root)
        (self.root / "skills").mkdir()
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_missing_stale_or_unexpected_copy(self) -> None:
        output = self.root / "output"
        output.mkdir()
        self.source.write_bytes(b"demo\r\n")
        expected = {"SKILL.md"}
        with self.assertRaises(ValueError):
            compare(expected, self.folder, output)
        copy = output / "SKILL.md"
        copy.write_bytes(b"demo\n")
        compare(expected, self.folder, output)
        copy.write_bytes(b"older\n")
        with self.assertRaises(ValueError):
            compare(expected, self.folder, output)
        copy.write_bytes(b"demo\n")
        (output / "extra.md").touch()
        with self.assertRaises(ValueError):
            compare(expected, self.folder, output)


if __name__ == "__main__":
    unittest.main()
