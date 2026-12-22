# React and Electron checks

Work from the busy part found in step 3. Skip the sections that don't apply.

## Busy while idle

An endless CSS animation can keep the page and the graphics process drawing on every frame. Even a tiny spinner has a cost, and it adds up when each row in a list has one.

List what is running, in the DevTools console:

```js
document.getAnimations()
  .filter((animation) => animation.playState === 'running' && animation.effect?.getComputedTiming().iterations === Infinity)
  .map((animation) => [animation.animationName, animation.effect.target])
```

Then search the code: `infinite` in CSS, and `requestAnimationFrame(` and `setInterval(` in JavaScript.

- DevTools, Rendering tab: "Paint flashing" shows what is redrawn. The Layers tab counts repaints.
- Animating `height`, `width`, `top`, `box-shadow` or `background-position` costs more than `transform` and `opacity`, which can skip layout and paint. An endless `transform` still isn't free.
- Fixes: stop after a few seconds, use `steps()` for fewer frames, pause off screen, and respect `prefers-reduced-motion`.

## Busy while hidden (Electron)

Search for `backgroundThrottling: false`. It keeps timers exact in a hidden window, and keeps animations running too, at the screen's full frame rate (120 a second on some Macs). One such page in a window makes the whole window keep drawing.

It is often there for a good reason, such as notifications. Keep it and pause the animations instead: tell the page when the window hides, and set `animation-play-state: paused`. Or move the timers to the main process. With throttling off, the page can't rely on `document.hidden`; use the window's `hide`, `show`, `minimize` and `restore` events.

## React renders too much

- React DevTools: turn on "Highlight updates when components render", then use the app. Anything that flashes without changing is a suspect.
- React DevTools Profiler: record the slow action, sort by time, and check why each component rendered.
- React Performance tracks, in the browser's Performance panel, show cascading updates and changed props. They need a development or profiling build, so production shows nothing.
- Development builds are slower. Compare them with each other, never with production.

Usual causes: one large store or context that every row reads, a clock at the top of the tree, new objects or functions passed as props on every render, and state set inside an effect. Fixes: let each row read only its own data, move the clock down, then `React.memo` where a measurement shows it helps. If React Compiler is on, most hand-written memoizing isn't needed.

## Long lists and streaming text

- Record while a reply streams. Finished messages should not render again.
- Batch updates, for example every 50 ms, rather than once per token.
- Parse only the block that is changing, not the whole message each time.
- Draw only the rows in view, or load older ones in pages.

## Main process or server

- `node --cpu-prof --heap-prof app.js` writes profiles that DevTools can open. For Electron's main process, use `--inspect`.
- Look for synchronous file, process or IPC calls (`readFileSync`, `execSync`, `sendSync`), and for polling that runs once per item.
- `app.getAppMetrics()` gives CPU and memory per process from inside the app.
- `contentTracing` or Chrome Tracing shows several processes on one timeline.

## Memory

- Compare a heap snapshot from before with one from after repeating the action several times. Collect garbage first.
- Filter for "Detached": elements removed from the page that something still holds on to.
- Usual causes: listeners, timers and subscriptions that are never removed, IPC listeners added on every mount, and caches with no limit.
- Memory grows but the JavaScript heap doesn't: look at buffers, images, canvases and native modules.
- Each window, `<webview>` and worker has its own cost. Close the ones not in use.

## Slow start

- Record startup. Look for large `require` or import trees and synchronous reads.
- Bundle the code, load what the first screen needs, and delay the rest.

## Sources

- [Electron: Performance](https://www.electronjs.org/docs/latest/tutorial/performance)
- [Electron: BrowserWindow](https://www.electronjs.org/docs/latest/api/browser-window)
- [React Performance tracks](https://react.dev/reference/dev-tools/react-performance-tracks)
- [Chrome DevTools: Fix memory problems](https://developer.chrome.com/docs/devtools/memory-problems)
- [web.dev: Why are some animations slow?](https://web.dev/articles/animations-overview)
- [Granola: Don't animate height](https://www.granola.ai/blog/dont-animate-height)
- [MUI X Chat: Performance](https://mui.com/x/react-chat/resources/performance/)
