# /perf-profile

A [Claude Code](https://docs.claude.com/en/docs/claude-code) skill that finds out why an app is slow or heavy, and proves it.

## What it does

- **Checks the whole machine first.** Sometimes the app you suspect isn't the cause.
- **Profiles each process.** CPU, memory, swap and how many programs are being started.
- **Knows the usual React and Electron problems:** endless animations, needless re-renders, blocked main process, leaks, work that goes on in a hidden window.
- **Tests the cause.** It switches the suspect off and measures again before naming it.
- **Orders fixes by effect,** and says what it couldn't check.

It only watches: it doesn't stop programs or change code unless you ask.

## Install

```bash
git clone https://github.com/DoviMaj/skills-that-ship.git
mkdir -p ~/.claude/skills
cp -r skills-that-ship/skills/perf-profile ~/.claude/skills/
```

Claude uses it when you say something is slow or heavy, or you can call it:

```
/perf-profile
/perf-profile "My App" high CPU while idle
/perf-profile http://localhost:3000 typing is slow
```

## The scripts on their own

```bash
python3 scripts/profile_app.py --match "My App.app" --seconds 30
npx electron scripts/animation-cost.js page.html
```

## Requirements

- Claude Code.
- macOS and Python 3 for `profile_app.py`. It has no other dependencies.
- Electron for `animation-cost.js`. It opens a test window for about 40 seconds.

## License

[MIT](../../LICENSE)
