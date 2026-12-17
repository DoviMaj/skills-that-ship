---
name: implement
description: Take a ticket from scope to a prod-ready draft PR in any repo — implement, verify live, pass a local review loop and a fresh-eyes review, rebase, open the draft PR with a Verification section, move the ticket to In Review.
argument-hint: '[TICKET-ID or ticket URL] [extra instructions]'
disable-model-invocation: true
---

# /implement

Ship `$ARGUMENTS` as a prod-ready **draft** PR. Every step runs; none is skipped silently. If a step can't run, say so and list it under "Not verified" in the PR body and the final report.

The agent never merges. A human reviews the draft, marks it ready and merges.

## Rules

- **Scope = the ticket.** Change only what its description and acceptance criteria name. Anything else you notice becomes a suggested follow-up, not part of the diff.
- **Main checkout, no worktrees.** Never stash, reset or discard. If the tree is dirty, stop and ask.
- **Verify before stating.** Never write "fixed", "verified" or "works" without evidence from this run. Mark guesses as guesses.
- **Approval only for writes outside the PR flow.** Read-only lookups need no approval. Pushing this branch and opening the draft PR are in scope; chat posts, other tickets (except one step 0 creates) and merges are not.
- **Plain language** in the PR body and the report.

## Configuration

Read `.claude/implement.md` in the repo if it exists. Any key it sets overrides what you would otherwise work out. Every key is optional:

| Key | What it sets | If missing |
| --- | --- | --- |
| `tracker` | `linear`, `jira` or `github` | Whichever tracker MCP/CLI is connected; ask once if several |
| `default_team` | Team or project for new tickets | Ask once |
| `base_branch` | Branch to work from | `develop` if it exists, else the default branch |
| `check_commands` | Install, build, test, type-check, lint, format | From `package.json` scripts, `Makefile` and CI workflows |
| `run_command` | How to run the app for live checks | From `AGENTS.md` / `CLAUDE.md` / README |
| `ui_url` | Local URL of the UI | From the dev server output |
| `review_policy` | Path to the rules the review loop applies | `AGENTS.md` / `CLAUDE.md` coding rules |
| `risk_score_command` | Command that prints a PR's risk score | Use the built-in rubric in step 11b |
| `risk_limit` | Highest score a single PR may have | 15 |
| `screenshot_gate` | `true` / `false` | `true` |
| `static_analysis_check` | Name of a CI check to read after each push (e.g. SonarCloud) | Skip step 11c |

Call the resolved base branch `<base>` below. Steps that depend on a missing key run with the fallback, or are listed under "Not verified".

## Steps

0. **No ticket given?** Take the scope from the conversation. Search the tracker for an open ticket that matches it, most recent first. One clear match: use it and say which. None: create one in `default_team` with a plain title, the problem, scope bullets and acceptance criteria, assigned to me, then continue with it. Several plausible matches: ask once which.
1. **Read the ticket**, its comments, and linked PRs and docs. Restate the scope in 3–5 bullets and list the acceptance criteria. If the ticket is ambiguous, ask once, then proceed.
2. **Branch.** `git fetch origin <base>`, then create the branch from `origin/<base>`, named after the tracker's suggested branch name if it has one, else `<type>/<TICKET-ID>-<short-slug>`. Move the ticket to In Progress and assign it to me.
3. **Read before writing.** Read the repo's `AGENTS.md` / `CLAUDE.md` and trace the real flow end to end. Reuse existing helpers; don't add speculative abstractions.
4. **Implement** the smallest diff that meets the criteria. Add or adjust tests for the changed logic.
5. **Local checks** with `check_commands`. Rebuild or reinstall first if the lockfile or shared packages changed. Then:
   - Tests for the changed packages and files only, not the whole suite.
   - Type-check, lint and format.
   - Any extra checks CI runs on this path (dead-code, bundle size, etc.).
   Fix everything before moving on.
6. **Live verification** on the real path:
   - Backend or agent changes: start the app with `run_command` (one instance; stop any old one first) and exercise the change through its real entry point.
   - UI changes: open `ui_url` in a browser tool. Click to navigate, never reload. Screenshot each changed state.
   - Exercise every acceptance criterion and record the result. Check each claim twice before writing it down.
   - **Proof for every live check.** UI: a screenshot of the changed state, attached to the PR. Backend/API where the evidence is text (curl output, log lines, DB rows): paste the trimmed text into the PR body inside a collapsible `<details><summary>…</summary>` block. Never include secrets or PII.
   - **Screenshot gate** (when `screenshot_gate` is true). Any change a person sees (UI, a rendered email, generated reply text) needs a screenshot of the real result before step 11. No screenshot = no push and no draft PR: stop and say what's blocking (missing account, login wall, data not available). "Not verified" is only for checks that are not user-visible.
   - Leave the app and browser running when done.
7. **Local review loop. Mandatory, never skip.** Review the branch's diff against `review_policy` the way a strict CI reviewer would: correctness, tests for new logic, security, naming, dead code, docs that no longer match the code. Fix what it finds, one commit per round, and repeat until a round finds nothing blocking. Do this for every branch the ticket touches. Don't push or open the draft PR until every branch passes. If the loop truly can't run, say so and list it under "Not verified". "CI will review it" is not a reason to skip.
7b. **Fresh-eyes review. Mandatory.** Start a fresh subagent with no access to your reasoning, give it only the ticket and the diff (against each PR's own base, for stacked PRs), and ask it for correctness issues the loop missed: wrong filters or attributes in queries, docs or runbooks that don't match the code, missing tests for new logic. Verify each finding against the code before acting on it.
   - **Clearly right and in scope:** fix it, add a test where it's logic, commit, and re-run step 5.
   - **Wrong or not worth it:** drop it, with a one-line reason.
   - **Unsure, or outside the ticket:** don't implement. Raise it in the report under "Needs your call".
   - Give a recommendation for every finding: implement or not, and why.
8. **Rebase.** `git fetch origin <base>`, then rebase onto it. Resolve conflicts keeping both sides' intent, then re-run step 5.
9. **Generated files.** If the repo has generated files that depend on what you changed (CI workflows, schemas, clients, baselines), regenerate them with the repo's documented command.
10. **Env vars or secrets changed?** Stop and show the secrets / env checklist from the repo's `AGENTS.md` (or list every new or changed variable). Don't continue without my confirmation.
11. **Draft PR.** Only once step 6's screenshot gate is met. Push, then `gh pr create --draft --base <base>`.
    - Title: `<type>(<TICKET-ID>): <what changed>`.
    - Body sections:
      - **Why:** the problem, linked to the ticket.
      - **What:** the main changes and the architecture (a short flow, e.g. `cron → api → queue`) in a few bullets. No file-by-file lists.
      - **Verification:** a short summary of what ran on a real stack. Raw text evidence in collapsed `<details>` blocks; screenshots only for UI.
      - **Mocked or unit-only:** what was not checked on a real stack.
      - **Not verified:** what wasn't checked at all, and why.
      - **Follow-ups:** suggestions only; don't create the tickets.
    - Keep each section to a few lines outside the `<details>` blocks.
11b. **Risk score.** Every PR should be small enough to review safely: score at most `risk_limit`.
    - If `risk_score_command` is set, run it on the branch and use its score.
    - Otherwise use this rubric and show the breakdown: +1 per 50 changed lines of non-test code, +2 per file touched outside the main package, +5 for a database migration, +5 for auth, payments or permissions code, +3 for CI or infra config, +3 for a new dependency, −3 if every changed logic file has tests in the diff.
    - Over the limit: split into stacked PRs (each based on the one below) that each stay under the limit and each build and pass tests on their own. Split by layer, e.g. (1) migrations and settings; (2) the main feature; (3) a second feature or trigger. Keep tests with the code they cover.
    - Report each PR's score.
11c. **Static analysis** (only when `static_analysis_check` is set). After the PR is open and after every push, wait for that check, then read both its gate result and its per-line annotations (`gh api repos/<owner>/<repo>/commits/<sha>/check-runs` and `.../check-runs/<id>/annotations`). A passing gate doesn't mean there are no new issues.
    - Fix every failed gate condition (add tests for coverage), every error-level annotation and every security issue.
    - Fix warnings too, unless the fix changes behaviour; then explain why in the report.
    - Never suppress a finding without a one-line, code-backed reason.
    - Push, re-check, and list what's left in the report.
12. **Tracker.** Move the ticket to In Review and attach the PR link.
13. **Report.** Return:
    - the PR URL(s) and each one's risk score
    - each acceptance criterion with pass, fail or not checked, plus the evidence
    - what's still running (app, dev server, browser)
    - the follow-ups
    - step 7b's findings: each one fixed (commit SHA) or dropped (reason), and a "Needs your call" list with a recommendation for each
    - static analysis results, if step 11c ran

## Stop and ask when

- The tree is dirty, or the branch already exists with someone else's commits.
- The fix needs changes outside the ticket's scope.
- A step needs production access, a new secret, or an infrastructure apply.
- Live verification can't reach the data it needs (for example, no suitable test record). Say what's missing; don't fake it.
