# Frontend, CSS and design system

## Is the design system followed?

First find what is **defined**: tokens, shared components, a component page, written rules. Then what is **enforced**: tests or lint. Then what is **used**. Keep "a rule is broken" apart from "there is no rule", because the fixes differ.

Give a scorecard of area, followed (yes, partly, no) and evidence:

| Area | Measure |
|---|---|
| Colours, fonts | Literal values outside the token files. Set aside artwork, charts and terminal themes |
| Text sizes, spacing, radius, shadows, layers, motion | Number of *different* values in use against tokens defined |
| Buttons, inputs, menus, dialogs, tabs | Uses of the shared component against raw elements and one-off classes |
| Component page | Does it show the real components and current styles? |
| Platforms | Do web, desktop and mobile share the same source? |

Also check whether token names give the role (`text-muted`) or only the look, and whether themes are complete.

## CSS

- Is it scoped, or global and dependent on load order? Are short class names shared between features?
- Do newer files override older ones? Look at `!important`, repeated classes and long selectors.
- Is there dead CSS? Class names may be built at runtime, so call these *possible*.

## Code

- **State:** who owns it? Does a small change redraw large parts? Is server data copied into several stores?
- **Components:** which mix data loading, logic and layout? Are effects used for things that could be calculated?
- **Working around the framework:** direct element lookups, manual listeners, globals. Some are needed for editors, terminals and canvas.
- **Errors:** does one broken view take down the page?
- **Safety:** how does untrusted text become HTML?
- **Loading:** bundle size, code splitting, long lists.

## Accessibility

Calculate contrast for the main text colours on each surface with the WCAG formula (AA is 4.5:1 for normal text and 3:1 for large text). Check keyboard use, visible focus, labels, dialog focus, reduced motion, and clickable elements that aren't buttons or links. Note whether any automatic check exists.

## Limits

Counts come from text searches, so call them approximate. Code can't show whether screens look right. If the app can be run safely, look at the main ones; otherwise say they weren't seen.

## Fixes

Add missing tokens and enforce them with a ratchet. Build the few shared components that replace the most one-offs, then move views over when they are touched. Rounding sizes changes how screens look, so ask for before and after screenshots. Suggest a new CSS framework only if a specific problem can't be solved with the current approach.
