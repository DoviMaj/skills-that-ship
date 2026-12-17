# /review-loop

A [Claude Code](https://docs.claude.com/en/docs/claude-code) skill that reviews your branch, fixes what it finds, and repeats until the review approves.

## What it does

- **A fresh reviewer each round.** It sees the goal, the repo's rules and the diff, not the reasoning behind earlier fixes.
- **Checks findings before fixing them.** Wrong ones are rejected with evidence from the code.
- **Adds a test for each logic bug,** one that fails without the fix.
- **Knows when to stop.** After 5 rounds, or when it and the reviewer can't agree, it hands the decision to you.

It commits to your current branch, one commit per round. It only pushes if you pass `--push`, and it never merges.

## Install

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/review-loop ~/.claude/skills/
```

```
/review-loop
/review-loop develop --max-rounds 3
/review-loop --push
```

## Requirements

- Claude Code, in a git repo with your work committed to a branch.
- Optional: the `gh` CLI, to read the PR's base and description.

Each round starts a new reviewer, so long loops on big branches use more tokens.

## License

[MIT](../../LICENSE)
