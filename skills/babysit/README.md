# /babysit

A [Claude Code](https://docs.claude.com/en/docs/claude-code) skill that takes one open pull request to merge.

## What it does

- **Fixes failing checks** at the cause. It never weakens a test to make it pass.
- **Answers review comments.** It fixes the valid ones, and explains when it disagrees.
- **Merges when everything passes,** using the repo's usual merge method.
- **Updates the stack.** PRs based on the merged one are retargeted and brought up to date.

> **This skill pushes commits and merges the PR without asking again.** It only runs when you type `/babysit`.

It never approves a PR, force-pushes, bypasses branch protection, or merges any other PR. If a human approval is missing, it tells you who needs to approve and stops.

## Install

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/babysit ~/.claude/skills/
```

```
/babysit 123
/babysit https://github.com/acme/shop/pull/123
```

## Requirements

- Claude Code with the `gh` CLI signed in, and permission to merge in the repo.
- Branch protection on your main branch is a good idea, so required checks and approvals are enforced by GitHub too.

## License

[MIT](../../LICENSE)
