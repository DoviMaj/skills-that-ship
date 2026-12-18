# Maintainability

The question is: **how much does a typical change cost, and how likely is it to break something else?** Style preferences don't count unless they affect that.

## A quick test

Take two or three recent, ordinary features from git history. For each: how many files and folders changed, how many were unrelated to the feature, and could a new developer have found them all? This often says more than any metric.

## What to check

| Area | Questions |
|---|---|
| Safety net | Does CI run types, lint and tests on every PR, and does a release depend on it? Are tests reliable, and do they cover behaviour? |
| Boundaries | Does each module have a clear job and a small public surface? Do lower layers import higher ones? Are there cycles? Do apps reach into each other's internals? |
| Folder structure | Is there one scheme (by feature or by layer), or several at once? Can you guess where new code goes? Are half-finished migrations left over? |
| Wiring | Are dependencies visible, or set through globals, late setters, import side effects and load order? What fails if one is missing, and when? |
| Contracts | Are messages, API shapes and saved data typed and checked at the edge? Are they defined once or copied? What happens when old and new versions meet? |
| Types | Is strict mode on? Count escape hatches (`any`, casts, ignores) and see whether they cluster. |
| Complexity | Which hotspots hold several responsibilities? Is anything more general than today's needs require? |
| Duplication | Is the same rule written in several places? Files that always change together without importing each other are a clue. |
| Errors | Are failures handled in one consistent way, or swallowed? |
| Knowledge | Do docs match the code? Are decisions recorded? Does only one person change a critical area? |
| Dependencies | Are any abandoned, duplicated or several major versions behind? |
| Daily work | How long do set-up, a build and a test run take? |

## Reading the numbers

- Size alone isn't a problem. Report a file because it changes often, mixes jobs or causes bugs.
- Files changing together is a problem when it crosses a boundary that should hold. A component and its test should change together.
- Compare stated rules with enforced ones. A rule with a test or lint check is usually followed; one that is only written down drifts. That makes "enforce it" a strong fix.
- A convention you dislike but that is used consistently is not an issue.

## Fixes that work

- **Ratchet:** record today's count of a problem and fail CI if it rises. It stops the growth without a big clean-up.
- **Move when touched:** pick the target structure, then migrate an area when it is being changed anyway. Name the owner and the end point, or it becomes another half-finished scheme.
- **Enforce boundaries** with import rules, not only a document.
- **Turn on strictness in steps,** and give the real error count for each step.

Sources: [Google's code review guide](https://google.github.io/eng-practices/review/reviewer/looking-for.html), [Code as a Crime Scene summary](https://www.infoq.com/news/2015/03/code-as-a-crime-scene) (hotspots and files that change together)
