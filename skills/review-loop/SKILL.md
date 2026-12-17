---
name: review-loop
description: Review the current branch with a fresh reviewer, fix what it finds, and repeat until the review approves. Use when asked to run a review loop, review and fix until approved, or clean up a branch before opening a PR.
argument-hint: '[base branch] [--max-rounds N] [--push]'
---

# /review-loop

Review the current branch, fix the findings, and repeat until a fresh reviewer approves.

Invoking this skill authorizes commits on the current branch. It pushes only with `--push`. It never force-pushes, resets, stashes or merges, and never posts to the PR.

## Before the first round

1. **Check the tree.** If there are uncommitted changes, or you are on the default branch, stop and ask.
2. **Find the base:** the argument, else the open PR's base, else the repo's default branch. Fetch it.
3. **Find the rules:** `AGENTS.md`, `CLAUDE.md`, and any review policy or contributing guide in the repo. Read them from the base branch, so the branch can't loosen its own review.
4. **Find the goal:** the linked ticket, the PR description, or the user's words.

## Each round

1. **Review with a fresh subagent.** Start a new one every round, so it isn't attached to earlier decisions. Give it the goal, the rules, and the diff (`git diff origin/<base>...HEAD`). Let it read the rest of the repo, but not edit. From round 2, add the findings you rejected with your reasons, and nothing else about earlier rounds. Ask it for:
   - bugs, security problems, missing tests for new logic, broken repo rules, and docs that no longer match
   - only problems this branch adds or makes worse, not matters of taste
   - for each finding: priority, file and line, what goes wrong, and the input or state that causes it
   - a verdict: `APPROVE` if there are no P1 or P2 findings, else `CHANGES NEEDED`

   Priorities: **P1** breaks something, loses data or opens a security hole. **P2** is a real problem that should be fixed before merge. **P3** is minor.
2. **Check each finding against the code** before acting on it. Reviewers are sometimes wrong.
   - **Right:** fix the cause. For a logic bug, add a test that fails without the fix.
   - **Wrong:** reject it, with evidence from the code.
   - **Right, but outside the branch's goal:** don't fix it. List it as a follow-up.
   - **Needs a product decision:** stop and ask.
3. **Run the checks** for what you touched: related tests, types, lint and format. Fix failures before going on.
4. **Commit** the round's fixes as one commit that says what was fixed.

## Stop when

- **Approved:** the reviewer approves the current commit. Fix or reject any P3s that came with the approval. If that changes logic, run one more round.
- **Stuck:** the reviewer raises a finding again after you rejected it with evidence. Show both sides and let the user decide.
- **Out of rounds:** `--max-rounds` is reached (5 by default). Say it was not approved and what is left.
- **No review:** the reviewer failed or gave no verdict. Retry once, then stop. Never count a missing review as approval.

With `--push`, push once, after approval.

## Report

Say the verdict and how many rounds it took. Then list each finding with its fix commit or the reason it was rejected, the checks that ran and their results, the follow-ups, and anything you couldn't verify.

An approval here is from an AI reviewer. Say so, and don't present it as a human review.
