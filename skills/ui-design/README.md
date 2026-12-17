# /ui-design

A [Claude Code](https://docs.claude.com/en/docs/claude-code) skill for UI that looks made for its subject, not like a template.

## What it does

- **Decides before drawing.** Who it's for, one idea from the subject's own world, then colour, type and layout.
- **Shows three directions first.** For a new design it draws three different versions of the main screen, then stops so you can pick one or mix parts.
- **Follows you when you know what you want.** If you describe a look, have a design system, or say "just make it", it skips the three and builds.
- **Avoids machine-made habits.** It carries a list of the usual ones, such as equal rounded cards and purple gradients.
- **Looks at its own work.** It checks screenshots before calling a design done.

## Install

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/ui-design ~/.claude/skills/
```

Claude uses it when you ask for a design, or you can call it:

```
/ui-design a dashboard for the front desk of a vet clinic
/ui-design a landing page for a bike repair shop, just make it
```

## Requirements

- Claude Code.
- A browser tool that can take screenshots, so it can check its work.

## Credits

Some of the ideas overlap with Anthropic's [`frontend-design`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) skill.

## License

[MIT](../../LICENSE)
