# Public library checks

From the repository root, use Python 3.11 or later. These checks use only
the standard library.

1. Edit the source under `skills/<name>/SKILL.md`. Keep the name equal to
   the folder name and provide a single-line description and a nonempty body.
2. Run `python -B scripts/generate_generic_skills.py` to refresh
   `skills-generic`. This writes the generic copies. Review the diff.
3. Run `python -B scripts/test_check_library.py` for the synthetic tests and
   `python -B scripts/check_library.py` to check the actual collection.

The validator checks the minimum library size, metadata, file membership
and correspondence with a fresh generation in temporary storage. Keep all
source and generated files in sync. Review any intentional removal alongside
the expected minimum. The read-only **Validate public skills** job checks pull
requests to main and pushes to main. It does not publish content elsewhere.
