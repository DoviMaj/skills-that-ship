# /xray

A [Claude Code](https://docs.claude.com/en/docs/claude-code) skill that reviews the architecture of a whole codebase and tells you what to fix first.

## What it does

- **Maps the system.** Diagrams of the running parts, the main flows and the trust boundaries, checked against the code.
- **Looks at security, maintainability and scale,** plus frontend, CSS and the design system when there is a UI.
- **Measures before judging.** A small script finds files that are large and change often, and files that always change together.
- **Tries to disprove each finding.** What's left has evidence, a consequence, a fix, an effort, and a label: confirmed, likely or still to measure.
- **Keeps the list short.** About 10 issues in priority order, a roadmap, and what to leave alone.

It only reads: it doesn't change your code, commit, or open issues or PRs unless you ask. It is a design and code review, not a penetration or load test.

## Install

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/xray ~/.claude/skills/
```

Claude uses it when you ask for an architecture review, or you can call it:

```
/xray
/xray apps/web frontend
/xray security
```

## Requirements

- Claude Code, in a git repo.
- Python 3, for the script that finds hotspots. It has no other dependencies.

A full review reads a lot of code, so big repos use more tokens. Name a folder or a focus to keep it smaller.

## Credits

The checklists draw on OWASP's threat modeling guide, ASVS and Top 10, Google's SRE book and code review guide, and the hotspot idea from *Your Code as a Crime Scene*. Links are in the reference files.

## License

[MIT](../../LICENSE)
