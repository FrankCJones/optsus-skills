#!/usr/bin/env python3
"""
Generate platform-agnostic markdown versions of Claude skills.

Walks the skills/ directory, strips YAML frontmatter and platform-specific
references from each SKILL.md, and writes clean markdown files to skills-generic/.

Run this script whenever a skill is created or updated. It overwrites existing
generic files without prompting.

Usage:
    python3 generate_generic_skills.py
    python3 generate_generic_skills.py --skills-dir /path/to/skills --output-dir /path/to/output

Built by OptSus -- https://OptSus.com
Optimum Sustainable Marketing
"""

import argparse
import os
import re
import sys
from pathlib import Path


def strip_yaml_frontmatter(content: str) -> str:
    """Remove YAML frontmatter block (--- ... ---) from the top of the content.

    The frontmatter is Claude-specific metadata (name, description, compatibility)
    that isn't needed in the platform-agnostic version. The description content is
    already captured in the skill's Purpose and When to Use sections.
    """
    # Match frontmatter: starts with ---, ends with ---, at the top of the file
    # The \A anchor ensures we only match at the very beginning
    pattern = r'\A---\s*\n.*?\n---\s*\n'
    stripped = re.sub(pattern, '', content, count=1, flags=re.DOTALL)
    return stripped.lstrip('\n')


def strip_platform_references(content: str) -> str:
    """Remove or replace Claude-specific references with generic alternatives.

    This handles path references like 'Read the file at scripts/helper.py' that
    assume a Claude skill directory structure. Generic users will have the files
    in whatever structure they choose.
    """
    # Replace "Read the file at [path]" or "See [path] for" patterns
    # with a note that companion files are available
    # (Only if they reference relative skill paths, not external URLs)

    # Remove lines that are purely about skill installation/loading
    lines = content.split('\n')
    filtered_lines = []
    skip_patterns = [
        r'^\s*compatibility:',  # Skill metadata that leaked past frontmatter
        r'^\s*tools_required:',
    ]

    for line in lines:
        if any(re.match(p, line) for p in skip_patterns):
            continue
        filtered_lines.append(line)

    return '\n'.join(filtered_lines)


def add_generic_header(content: str, skill_name: str) -> str:
    """Add a header noting this is a platform-agnostic version.

    This tells the reader where the file came from and where to find the
    full Claude skill version if they want the enhanced experience.
    """
    header = (
        f"> **Platform-agnostic version** of the {skill_name} skill. "
        f"For the full Claude skill version with auto-triggering and companion files, "
        f"see the `skills/` directory.\n"
        f">\n"
        f"> Built by [OptSus](https://OptSus.com) -- Optimum Sustainable Marketing\n\n"
    )
    return header + content


def process_skill(skill_dir: Path, output_dir: Path) -> bool:
    """Process a single skill directory and write the generic version.

    Returns True if a file was written, False if the skill was skipped
    (e.g., no SKILL.md found).
    """
    skill_file = skill_dir / 'SKILL.md'
    if not skill_file.exists():
        return False

    # Read the Claude skill source
    content = skill_file.read_text(encoding='utf-8')

    # Extract the skill name from the directory name
    skill_name = skill_dir.name

    # Transform: strip frontmatter, clean platform references, add header
    content = strip_yaml_frontmatter(content)
    content = strip_platform_references(content)
    content = add_generic_header(content, skill_name)

    # Write the generic version
    output_file = output_dir / f'{skill_name}.md'
    output_file.write_text(content, encoding='utf-8')

    return True


def main():
    """Walk the skills directory and generate generic versions of all skills.

    By default, looks for skills/ and skills-generic/ as siblings of this script's
    parent directory (i.e., the public/ folder). Override with --skills-dir and
    --output-dir for custom paths.
    """
    parser = argparse.ArgumentParser(
        description='Generate platform-agnostic markdown from Claude skills.'
    )

    # Default paths assume this script is in public/scripts/
    # and skills are in public/skills/, output goes to public/skills-generic/
    script_dir = Path(__file__).resolve().parent
    public_dir = script_dir.parent

    parser.add_argument(
        '--skills-dir',
        type=Path,
        default=public_dir / 'skills',
        help='Path to the Claude skills directory (default: ../skills relative to this script)'
    )
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=public_dir / 'skills-generic',
        help='Path to write generic markdown files (default: ../skills-generic relative to this script)'
    )

    args = parser.parse_args()

    # Validate inputs
    if not args.skills_dir.exists():
        print(f'Error: Skills directory not found: {args.skills_dir}', file=sys.stderr)
        sys.exit(1)

    # Create output directory if it doesn't exist
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # Process each skill subdirectory
    processed = 0
    skipped = 0

    for item in sorted(args.skills_dir.iterdir()):
        if not item.is_dir():
            continue

        # Skip hidden directories and __pycache__
        if item.name.startswith('.') or item.name.startswith('__'):
            continue

        if process_skill(item, args.output_dir):
            print(f'  Generated: {item.name}.md')
            processed += 1
        else:
            print(f'  Skipped (no SKILL.md): {item.name}')
            skipped += 1

    # Summary
    print(f'\nDone. {processed} skill(s) generated, {skipped} skipped.')
    print(f'Output directory: {args.output_dir}')


if __name__ == '__main__':
    main()
