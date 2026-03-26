# Compatibility Notes

Built by [OptSus](https://OptSus.com) -- Optimum Sustainable Marketing

---

## How These Skills Work Across Platforms

Every skill in this library is designed to work in three ways:

### 1. Claude Skill Format (Full Experience)

**Files:** `skills/[skill-name]/SKILL.md`

Works with any tool that supports Claude's skill format:
- Claude Code (CLI)
- Claude Cowork (desktop)
- Any future Claude-compatible agent tool

Benefits: auto-triggering based on context, companion file support, structured metadata.

**To install:** Copy the skill folder into your Claude skills directory.

### 2. Platform-Agnostic Markdown (Any AI Assistant)

**Files:** `skills-generic/[skill-name].md`

Works with any AI assistant or LLM:
- Claude (web, API)
- ChatGPT
- Gemini
- Copilot
- Any other AI chat interface

**To use:** Copy the markdown content and paste it as instructions to your AI assistant. You can paste the entire file as a system prompt, or copy individual sections as needed.

### 3. Manual Checklist (No AI Required)

The workflow steps in each skill are written clearly enough to follow manually. If you prefer to do the work yourself without AI assistance, the skills serve as structured checklists.

---

## What Degrades Without Claude

The Claude skill versions include YAML frontmatter that enables auto-triggering -- Claude reads the description and automatically activates the skill when your request matches. Without this:

- You'll need to explicitly tell the AI to follow the skill instructions
- There's no automatic detection of when a skill would be helpful
- Companion scripts (if any) need to be run manually rather than being invoked by the skill

The core instructions -- the actual workflow and quality checks -- work identically regardless of platform.

---

## Generating Generic Versions

If you modify the Claude skill files and want to regenerate the platform-agnostic versions:

```bash
python3 scripts/generate_generic_skills.py
```

Requires Python 3.8+. No external dependencies.
