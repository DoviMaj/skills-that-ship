---
name: perf-profile
description: "Profile the CPU and memory of a running app and find what causes it, with checks for the usual React and Electron problems. Use it whenever the user says an app or their computer is slow, hot, laggy, using too much CPU, memory or battery, or asks to profile an app, find a memory leak, find needless re-renders, or explain why an app is busy while idle. Measures first, proves the cause with a small experiment, then suggests fixes in order of effect. The profiler script needs macOS; the React and Electron checks work anywhere. Not for reviewing code without running it (use xray or code-review)."
argument-hint: "[app name, process id or URL] [symptom]"
---

# Performance profile

Find out why `$ARGUMENTS` is slow or heavy, and prove it. With no app named, start with the whole machine.

Profiles go wrong in two ways: fixing something that looks slow but costs little, and naming a cause nobody tested. So measure the size of the problem first, and test the cause before you report it.

## Ground rules

- **Only watch.** Don't stop programs, change settings or edit code unless the user asks. Stopping a process can lose someone's work.
- **Don't add to the load.** On a busy machine, take short samples, one at a time. Heap snapshots pause the app and need spare memory.
- **Keep it private.** Command lines, heap snapshots and traces can hold passwords and personal data. Don't print, upload or commit them.
- **Say what each number means.** 100% is one core. Always give the share of the whole machine as well.
- **Label certainty.** *Proven* (an experiment changed the number), *likely* (it fits, but is untested) or *unknown*.

## Steps

### 1. Write down the symptom

What is slow, when, since when, and is it slow while idle or while doing something? Ask only if you can't tell and the answer changes what you measure.

### 2. Is it this app at all?

```
python3 <skill-dir>/scripts/profile_app.py                              # whole machine
python3 <skill-dir>/scripts/profile_app.py --match "My App.app"         # one app, each process
python3 <skill-dir>/scripts/profile_app.py --pid 1234 --children        # a process and all it started
```

It averages over 30 seconds (`--seconds`), because a single reading catches spikes. Look at more than the top row:

- **Swap nearly full** with a busy `kernel_task`: the problem is memory, and it looks like a CPU problem. Look at the memory column first.
- **Many new processes a second:** something starts small programs in a loop. Each costs little, together they cost a lot, and they end too quickly to show up as a row.
- **Total far below the machine's load:** the app isn't the cause. Say so, even if it could use a fix.

If another program is the cause, report that and stop here.

### 3. Which part of the app?

| Busy part | Usual cause | Next |
| --- | --- | --- |
| Window (renderer) and graphics together, while idle | An endless animation or a drawing loop | Step 4 |
| Window alone | JavaScript: re-renders, parsing, timers | DevTools Performance recording |
| Main process or server | Synchronous work, polling, starting programs | CPU profile with `--inspect` or `--cpu-prof` |
| Memory that keeps growing | Leak | Heap snapshots before and after |
| Memory that is high but steady | Too much kept loaded | Heap snapshot, largest objects |

Take one reading idle and one during the slow action. One reading can't show a leak: measure again after repeating the action several times.

For a React or Electron app, read [references/react-electron.md](references/react-electron.md) now. It has the checks, how to spot each problem, and the usual fix.

### 4. Prove the cause

Search the code for the suspect, then **switch it off and measure again**. If the number doesn't drop, it isn't the cause. Change one thing at a time and keep everything else the same.

For animations in Electron, this measures a page with them running and paused, shown and minimised:

```
npx electron <skill-dir>/scripts/animation-cost.js <page.html or http://localhost:...>
```

Use the project's own Electron so the version matches, and tell the user a test window will open for about 40 seconds. If it fails to start inside another Electron app, unset `ELECTRON_RUN_AS_NODE`.

Test in a separate copy or a small page, not in the copy the user is working in. Then say how the test differs from the real app.

### 5. Report

Lead with the cause in one sentence, and whether it explains the symptom. Then:

1. **Profile:** a table of each part's CPU and memory, with totals and the share of the machine.
2. **Cause:** the evidence, with `file:line`, and its label (proven, likely, unknown).
3. **Fixes:** in order of effect, each with the expected gain, the effort and what could break.
4. **Not checked:** what you couldn't measure, and why.

Don't list general advice that this profile doesn't support.

### 6. After a fix

If the user asks for the fix, run the same measurement the same way before and after, and report both. Check that what the slow code was there for still works: a timer or animation often has a reason, given in a comment or the commit that added it.
