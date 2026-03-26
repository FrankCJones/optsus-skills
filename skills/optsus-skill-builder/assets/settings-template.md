# Skill Builder Settings

Copy this file to your private directory and fill in your preferences.
This file stays private -- it is never published or shared.

Built by [OptSus](https://OptSus.com) -- Optimum Sustainable Marketing

---

## Private Directory Path

The folder where your private skill-building files live (this file, your error log, any
client-specific configuration). Use an absolute path or a path relative to your skill library root.

```
private_dir: [your/private/directory/path]
```

---

## Error Log

The file name for your error log, relative to your private directory.
The error log records mistakes made during skill building so they are not repeated.
Start with the default -- you can rename it later if needed.

```
error_log: error-log.md
```

---

## Test Mode

How to test skills during the build process.

- `lightweight` -- Write 2-3 test prompts and evaluate outputs yourself. Fast and works anywhere.
- `robust` -- Run test prompts with subagents, compare with-skill vs without-skill outputs side by side. More thorough but requires Claude Code or Cowork.

Start with `lightweight`. Switch to `robust` for skills that will run frequently or produce
content that goes directly to clients.

```
test_mode: lightweight
```

---

## Quality Notes

Describe your quality standards here. This context helps the skill builder apply
the right bar when evaluating outputs during the test phase.

Examples:
- "Skills must work without companion files -- no external dependencies"
- "Every skill must include a complete fictional example"
- "Skills are used by non-technical clients -- keep instructions plain"
- "All outputs go through human review before use with clients"

```
quality_notes: [describe your standards]
```

---

## Notes

Any other configuration or reminders you want to keep with your settings.

```
notes:
```
