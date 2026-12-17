# /implement

A [Claude Code](https://docs.claude.com/en/docs/claude-code) skill that takes a ticket from scope to a prod-ready **draft** pull request: implement, verify on a real stack, pass a review loop and an independent review, rebase, and open the PR with evidence.

The agent does the work. A human keeps the decisions: unclear scope, secrets, production access, and the merge.

## What it does

```
ticket → branch → read the code → implement + tests → local checks
       → live verification (screenshots / logs) → review loop → fresh-eyes review
       → rebase → risk score (split if too big) → draft PR → ticket to In Review → report
```

- **Scoped to the ticket.** Anything else it notices becomes a suggested follow-up, not part of the diff.
- **Evidence, not claims.** It never writes "works" or "verified" without proof from the run: screenshots for UI, trimmed logs or responses for backend changes.
- **Screenshot gate.** A change a person can see doesn't get pushed without a screenshot of the real result.
- **Two reviews before anyone else looks.** A strict review loop until nothing blocking is left, then a second review from a fresh subagent that only sees the ticket and the diff.
- **Small PRs.** A risk score (your own command, or a built-in rubric) splits oversized changes into stacked PRs.
- **Honest PR body.** Why, what, verification, what was only mocked, what wasn't verified, and follow-ups.

## Install

Copy the `implement` folder into your skills directory:

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/implement ~/.claude/skills/
```

Then, in any repo:

```
/implement ABC-123
/implement https://linear.app/acme/issue/ABC-123 keep the old endpoint working
/implement                     # no ticket: it finds or creates one from the conversation
```

## Requirements

- Claude Code with the `gh` CLI signed in.
- A connected tracker (Linear, Jira or GitHub Issues), for example through its MCP server.
- A browser tool for UI verification, if the repo has a UI.

## Per-repo configuration (optional)

The skill works out base branch, check commands and run commands from the repo. To pin them, add `.claude/implement.md` to the repo. See [`examples/implement.md`](examples/implement.md).

## License

[MIT](../../LICENSE)
