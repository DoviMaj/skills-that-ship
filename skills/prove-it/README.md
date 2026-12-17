# /prove-it

A [Claude Code](https://docs.claude.com/en/docs/claude-code) skill that checks every claim in a pull request description against real evidence.

## What it does

- **Lists the claims.** "Fixes the timeout", "all tests pass" and "no breaking changes" each have to be proven.
- **Gets the proof.** It runs the tests, compares before and after, reads the code or takes a screenshot.
- **Gives each claim a result:** proven, too strong, false or unproven.
- **Finds what's missing.** Behaviour changes the description leaves out, and tests that would pass without the change.
- **Rewrites the description,** with evidence beside each claim and a "Not verified" section for the rest.

It doesn't change your code, and it asks before it updates the PR.

## Install

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/prove-it ~/.claude/skills/
```

```
/prove-it                  # the current branch's PR
/prove-it 123
/prove-it draft-pr.md      # a description you haven't posted yet
```

## Requirements

- Claude Code, with the `gh` CLI signed in to read and update PRs.
- A browser tool for claims about the UI.

## License

[MIT](../../LICENSE)
