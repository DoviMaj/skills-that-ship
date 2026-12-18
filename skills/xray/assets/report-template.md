# Architecture review: <project>

## TL;DR

**<Verdict in one or two sentences.>**

- **<Area or theme>:** <main point, one line each, about 3 to 6 in total>

| When | Action | Issue | Effort |
|---|---|---|---|
| **Now** | <concrete action, starting with a verb> | 1 | Small |
| **Next** | | | |
| **Later** | | | |

## About this review

<One paragraph: what was reviewed, the commit and date, the focus, and what kind of review it is (reading and measuring, not a penetration or load test).>

## 1. Summary

<Verdict in two or three sentences.>

| # | Issue | Area | Priority | Effort | Certainty |
|---|---|---|---|---|---|
| 1 | <plain statement of the problem> | Security | High | Small | Confirmed |

**Start with <n>.** <Why it comes first.>

## 2. What matters for this system

| Scenario | Importance | Difficulty | Result |
|---|---|---|---|
| <When X happens, the system should Y, measured by Z> | H | M | Met / At risk / Unknown |

## 3. How it works

<Context diagram, running parts with trust boundaries, one component view, and the main flows. A short explanation after each.>

## 4. How the code is organised

<Folders, layers, conventions and why they are like this.>

## 5. Issues in detail

### 1. <Issue> · High

**What happens:** <the problem, with `path:line`>
**Why it matters:** <who is affected and what goes wrong>
**Fix:** <the smallest change that solves it, and how to check it worked>
**Trade-off:** <cost or risk of the fix; leave out if there is none>

## 6. Security

<Threat model summary: assets, likely attackers, boundaries. Link to the issues above. List accepted risks and what is well protected.>

## 7. Scale and reliability

| What grows | Today | Expected | What breaks first | How it fails |
|---|---|---|---|---|

## 8. Frontend and design system

<Scorecard. Leave out if there is no UI.>

## 9. What to keep

<Good decisions, and why they work.>

## 10. Roadmap

<Steps in order, each able to ship alone. Say what each one makes possible.>

| Measure | Today | Target |
|---|---|---|

## 11. How this was checked

<Commands and methods behind the numbers, which are approximate, what was skipped and what wasn't verified.>
