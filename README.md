# skills-that-ship

[Claude Code](https://docs.claude.com/en/docs/claude-code) skills for getting real work shipped.

## Skills

| Skill | What it does |
| --- | --- |
| [`/implement`](skills/implement/README.md) | Takes a ticket from scope to a verified draft pull request, with evidence |
| [`/ui-design`](skills/ui-design/README.md) | Designs UI that fits its subject, with three directions to choose from first |

## Install

Copy the skills you want into your skills directory:

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/implement ~/.claude/skills/
cp -r skills-that-ship/skills/ui-design ~/.claude/skills/
```

Each skill's README covers its requirements and settings.

## License

[MIT](LICENSE)
