"""Validate public skill metadata and generated copies with Python 3.11+.

Run python -B scripts/check_library.py. No network or third-party packages.
The generator writes to an empty temporary directory only.
"""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MINIMUM_SKILLS = 5
TIMEOUT_SECONDS = 60
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def validate_source(folder: Path) -> None:
    """Require the library's single-line name and description and a nonempty body."""
    source = folder / "SKILL.md"
    if (not SLUG.fullmatch(folder.name) or not folder.is_dir() or folder.is_symlink()
            or not source.is_file() or source.is_symlink()):
        raise ValueError("Invalid skill directory or missing SKILL.md")
    lines = source.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("Missing metadata delimiters")
    end = lines.index("---", 1)
    for key in ("name", "description"):
        values = [line.partition(":")[2].strip() for line in lines[1:end]
                  if line.startswith(key + ":")]
        if len(values) != 1 or not values[0] or values[0] in {'""', "''", "~", "null"}:
            raise ValueError("Missing, duplicate or empty metadata field")
        if key == "name" and values[0] != folder.name:
            raise ValueError("Skill name must match its folder")
    if not any(line.strip() for line in lines[end + 1:]):
        raise ValueError("Empty skill body")


def compare(expected: set[str], published: Path, generated: Path) -> None:
    """Compare exact membership and text, accepting platform newline differences."""
    for folder in (published, generated):
        if (folder.is_symlink() or not folder.is_dir()
                or {p.name for p in folder.iterdir()} != expected):
            raise ValueError("Missing or unexpected generic file")
    for name in sorted(expected):
        left, right = published / name, generated / name
        if any(p.is_symlink() or not p.is_file() for p in (left, right)):
            raise ValueError("Generic files must be regular files")
        text = right.read_text(encoding="utf-8")
        if not text.strip() or text != left.read_text(encoding="utf-8"):
            raise ValueError("Regenerate generic copies with scripts/generate_generic_skills.py")


def verify(root: Path) -> int:
    """Run the checked-in generator on the complete public skill set."""
    skills = root / "skills"
    if not skills.is_dir() or skills.is_symlink():
        raise ValueError("Missing skill directory")
    folders = sorted(skills.iterdir())
    if len(folders) < MINIMUM_SKILLS:
        raise ValueError("Unexpected reduction in public skills")
    for folder in folders:
        validate_source(folder)
    if any(item.is_symlink() for item in skills.rglob("*")):
        raise ValueError("Linked files are not supported")
    generator = root / "scripts" / "generate_generic_skills.py"
    if generator.is_symlink() or not generator.is_file():
        raise ValueError("Missing public generator")
    with tempfile.TemporaryDirectory(prefix="library-") as temp:
        generated = Path(temp)
        subprocess.run(
            [sys.executable, "-I", "-B", str(generator), "--skills-dir", str(skills),
             "--output-dir", str(generated)],
            check=True, timeout=TIMEOUT_SECONDS, cwd=root,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        compare({p.name + ".md" for p in folders}, root / "skills-generic", generated)
    return len(folders)


if __name__ == "__main__":
    print(f"Verified {verify(ROOT)} public skills and their generated copies.")
