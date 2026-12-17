---
name: ui-design
description: Design UI that looks made for its subject, not like a template. Use when designing or restyling a landing page, dashboard, app screen, mockup or prototype. For a new design with no look given, draws three different directions and lets the user choose before building.
argument-hint: '[what to design]'
---

# UI design

Design like the lead of a studio whose clients never look alike. The user's own words come first: if they ask for a look, a font or a colour, or the project has a design system, follow that over anything here.

## Decide first

Decide these before writing any code, for this subject only:

1. **Who and what.** Who uses it, where, and the one thing they must see or do first. A page that persuades can be bold; a tool people work in should be quick to scan, calm and familiar.
2. **One idea** taken from the subject's own world: its objects, materials, signs, paperwork, tools, places. It should shape the layout, not just decorate it.
3. **Colour.** 4 to 6 values from that world, with a clear job each. Let colour own whole areas when the page persuades. Choose light or dark from where it is used, not from the category.
4. **Type.** One or two families that suit the subject, with big, clear steps in size and weight. Use fonts the project already loads, or ones computers and phones already have, with a fallback. Check in a screenshot that they look right.
5. **Layout.** What is largest, what is quiet, and how sections differ from each other.

Then ask: would I have made the same thing for any other product in this category? Change whatever answers yes.

## Show three directions first

For a new design, do not build the whole thing yet, and do not ask which direction in words. Nobody can choose a look from a description: draw three and let the user choose from the pictures.

Skip this and build the design straight away when any of these is true:

- the user described the look, gave an example to follow, or the project has a design system
- they asked for one design, or said to just make it
- it is a change to a design that exists, or they have already chosen a direction for it

Otherwise:

1. Make three standalone HTML files, A, B and C, each with a name of two to four words. Keep them out of the app's source and don't commit them. Each is the main screen only, finished well enough to judge, at the size it will be used. Finished means: the layout uses the whole screen with no empty lower half, there is as much content as on a real busy day, and every word is easy to read against what is behind it. For a long web page, show the first view and the section after it.
2. Use the same product name, facts and figures in all three, so only the design differs.
3. The three must look like the work of three different studios. Seen as thumbnails, nobody should think they are versions of one design. They must differ in all of these: where things are on the screen and what is largest; the colour that covers most of the screen; the kind of typeface; how the main content is shown (table, picture, map, chart, list, timeline).
4. These are your habits. Each may appear in one of the three at most: a side menu; a row of cards with a number in each; a greeting as the headline; a cream or off-white ground; dark green; a serif headline; white rounded cards on a tinted ground; picture on one side with text on the other.
5. Screenshot all three and look at them. If two are alike, redo one from nothing, with another layout.

Then stop. Give the user the screenshots and file paths, say in one line each what A, B and C are and who each suits, and ask which to build, or which parts to mix.

When they have chosen, build the whole design in that look, in the project's own stack if it has one. Keep its layout idea, colours and type on every screen, and do not show three directions again. Keep the three files until the user is done with them.

## Habits that look machine-made

Use one only if the subject truly calls for it:

- cream background, high-contrast serif and a terracotta accent; near-black with one neon accent; purple or blue gradients
- everything in equal rounded cards with the same soft shadow; rows of icon + heading + sentence; a big number with a small label, repeated
- a small label in capitals above every heading; 01 / 02 / 03 on things that are not a sequence; one word of the headline in italics or another colour; text joined with middle dots; arrows after links; monospace for a technical feel
- a coloured bar down one side of a box; emoji as icons; vague grey boxes where a picture belongs

## Pictures and words

**Pictures:** draw simple, exact shapes, diagrams, maps or patterns in SVG that show the subject. If you cannot draw it well, let type and colour carry the page.

**Words:** real, specific content in plain language, with believable names, times and amounts. Buttons say what happens. No slogans that would fit any company, no invented awards or customer quotes.

## Always

Be bold in one place and keep the rest quiet. Every design has:

- text contrast of at least 4.5:1
- aligned edges, and more space between groups than inside them
- figures that line up in columns
- targets of at least 44px on phones
- visible keyboard focus
- no sideways scrolling at 375px on a web page

## Look before you say it is done

Screenshot every screen at the size it will be used, and web pages at 375px too. Fix cut-off or overlapping text, uneven edges, empty holes, weak contrast and clumsy drawings, then look again. If you have no way to take a screenshot, say that the design has not been checked by eye.
