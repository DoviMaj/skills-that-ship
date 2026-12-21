# skills-that-ship

[Claude Code](https://docs.claude.com/en/docs/claude-code) skills for getting real work shipped.

## Skills

| Skill | What it does |
| --- | --- |
| [`/implement`](skills/implement/README.md) | Takes a ticket from scope to a verified draft pull request, with evidence |
| [`/ui-design`](skills/ui-design/README.md) | Designs UI that fits its subject, with three directions to choose from first |
| [`/review-loop`](skills/review-loop/README.md) | Reviews your branch, fixes what it finds, and repeats until the review approves |
| [`/prove-it`](skills/prove-it/README.md) | Checks every claim in a PR description against real evidence |
| [`/babysit`](skills/babysit/README.md) | Fixes a PR's checks and review comments, merges it, then updates the PRs stacked on it |
| [`/xray`](skills/xray/README.md) | Reviews a whole codebase's architecture: security, maintainability and scale, with what to fix first |
| [`/perf-profile`](skills/perf-profile/README.md) | Profiles an app's CPU and memory and proves what makes it slow, with checks for React and Electron |

## Install

Copy the skills you want into your skills directory:

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/implement ~/.claude/skills/
cp -r skills-that-ship/skills/ui-design ~/.claude/skills/
cp -r skills-that-ship/skills/review-loop ~/.claude/skills/
cp -r skills-that-ship/skills/prove-it ~/.claude/skills/
cp -r skills-that-ship/skills/babysit ~/.claude/skills/
cp -r skills-that-ship/skills/xray ~/.claude/skills/
cp -r skills-that-ship/skills/perf-profile ~/.claude/skills/
```

Each skill's README covers its requirements and settings.

## License

[MIT](LICENSE)
