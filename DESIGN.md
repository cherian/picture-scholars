---
name: School comic lessons
description: The Illuminated Storybook. Warm paper, a reading serif, ink-and-gold accents, and comic panels that carry the fun.
colors:
  parchment: "#f8f3e8"
  vellum: "#fffdf8"
  ink: "#2a2520"
  faded-ink: "#6b6358"
  rule-line: "#e3d9c6"
  oxblood: "#8c2f1f"
  gilt: "#a97c1f"
  gilt-text: "#835f15"
  ink-blue: "#2f4f6f"
  soft-linen: "#f1e8d4"
  ok-green: "#2f6b3a"
  bad-red: "#a3321f"
  night-parchment: "#1c1915"
  night-vellum: "#26221c"
  night-ink: "#efe8da"
  night-faded-ink: "#b4aa97"
  night-rule-line: "#3b352b"
  night-oxblood: "#e08a76"
  night-gilt: "#d9a846"
  night-gilt-text: "#d9a846"
  night-ink-blue: "#8fb2d6"
  night-soft-linen: "#2f2a21"
  night-ok-green: "#7cc48a"
  night-bad-red: "#f09a86"
  on-accent: "#ffffff"
  night-on-accent: "#1c1915"
  bubble-white: "#ffffff"
  comic-ink: "#1d1a16"
  narration-yellow: "#fff3c4"
  art-mat: "#201c16"
  map-capital: "#f2c94c"
typography:
  display:
    fontFamily: "Iowan Old Style, Palatino Linotype, Palatino, Georgia, serif"
    fontSize: "clamp(32px, 6vw, 54px)"
    lineHeight: 1.08
  body:
    fontFamily: "Iowan Old Style, Palatino Linotype, Palatino, Georgia, serif"
    fontSize: "19px"
    lineHeight: 1.65
  label:
    fontFamily: "system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0.14em"
  section-head:
    fontFamily: "system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.16em"
  control:
    fontFamily: "system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 600
    lineHeight: 1
  bubble:
    fontFamily: "Comic Sans MS, Chalkboard SE, Marker Felt, Trebuchet MS, sans-serif"
    fontSize: "max(12.5px, 1.62cqw)"
    fontWeight: 700
    lineHeight: 1.28
  narration:
    fontFamily: "Iowan Old Style, Palatino Linotype, Palatino, Georgia, serif"
    fontSize: "18.5px"
    lineHeight: 1.5
  code:
    fontFamily: "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: "0.82em"
rounded:
  tag: "7px"
  control: "9px"
  field: "10px"
  card: "12px"
  frame: "14px"
  panel: "16px"
  pill: "999px"
spacing:
  gutter: "16px"
  panel-gap: "34px"
  body-inset: "18px 22px 22px"
  section-top: "44px"
  page-max: "980px"
  index-max: "900px"
components:
  button:
    backgroundColor: "{colors.vellum}"
    textColor: "{colors.ink}"
    typography: "{typography.control}"
    rounded: "{rounded.control}"
    padding: "9px 14px"
  button-on:
    backgroundColor: "{colors.oxblood}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.control}"
    padding: "9px 14px"
  chip:
    backgroundColor: "{colors.soft-linen}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "6px 14px"
  panel:
    backgroundColor: "{colors.vellum}"
    rounded: "{rounded.panel}"
  panel-number:
    backgroundColor: "{colors.oxblood}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.tag}"
    padding: "6px 10px"
  speech-bubble:
    backgroundColor: "{colors.bubble-white}"
    textColor: "{colors.comic-ink}"
    typography: "{typography.bubble}"
    rounded: "{rounded.panel}"
  narration-box:
    backgroundColor: "{colors.narration-yellow}"
    textColor: "{colors.ink}"
    typography: "{typography.narration}"
    padding: "14px 20px"
  flip-card:
    backgroundColor: "{colors.soft-linen}"
    rounded: "{rounded.card}"
    padding: "12px"
  qa-card:
    backgroundColor: "{colors.vellum}"
    rounded: "{rounded.card}"
    padding: "14px 18px"
  search-field:
    backgroundColor: "{colors.vellum}"
    textColor: "{colors.ink}"
    rounded: "{rounded.field}"
    padding: "10px 14px"
---

# Design System: School comic lessons

## Overview

**Creative North Star: "The Illuminated Storybook"**

Each chapter is an old book that has come to life as a comic. The page itself is warm and calm: parchment ground, a reading serif at a generous size, oxblood and gilt used the way a scribe uses red and gold ink, for headings, numbers and the occasional flourish. The energy lives inside the panels: full-bleed AI illustration, hand-lettered speech bubbles with real tails, a yellow narration strip. The games and quizzes stay on the same paper and speak in the same voice. They never switch into an app look.

The mood is warm, calm and bookish, made for one Grade 4 reader working on her own. The design must never look babyish. No toddler-cartoon shapes, no candy colours, no bouncing mascots. She is reading real history and literature, and the page treats her that way. Density is moderate: one centred column, long-form scrolling, and every section clearly marked so she always knows where she is.

**Key Characteristics:**
- Parchment and vellum surfaces with a soft, warm shadow. Nothing is glossy.
- A serif for everything she reads, and small-caps system sans for everything that labels or controls.
- Two ink accents, oxblood and gilt. Ink-blue is reserved for the book's own words.
- Comic bubbles use fixed black-on-white "comic ink" in both themes, because they sit on illustrations, not on the page.
- Full light and dark themes from one token set, switched by `prefers-color-scheme` or `data-theme`.

## Colors

A warm, low-saturation manuscript palette. Each light token has a dark ("night") twin with the same role.

### Primary
- **Oxblood** (light `oxblood`, dark `night-oxblood`): the scribe's red. Section heads, panel numbers, chip keywords, link text on the index, a selected or on button, and speaker names in bubbles.

### Secondary
- **Gilt** (light `gilt`, dark `night-gilt`): the gold-leaf accent. Borders on chips, flip cards and the Big Question box, the reading-progress rule, earned badge outlines and the focus ring. Use it as a line or a fill. Gilt text (the Big Question tag, earned badges, Unit-test tags, star labels, progress lines) uses `gilt-text` (`night-gilt-text` in dark), which keeps 4.5:1 on every light surface.

### Tertiary
- **Ink Blue** (light `ink-blue`, dark `night-ink-blue`): the colour of the source. The "From the book" label, breadcrumbs, and links to unit and teacher pages.

### Neutral
- **Parchment** (`parchment`): the page ground.
- **Vellum** (`vellum`): raised surfaces (panels, Q&A cards, buttons, the search field).
- **Soft Linen** (`soft-linen`): recessed or tinted surfaces (chips, flip cards, the script view).
- **Ink** (`ink`): body text. **Faded Ink** (`faded-ink`): secondary text and panel headers. **Rule Line** (`rule-line`): borders and dividers.
- **Comic set** (fixed in both themes): `bubble-white` on `comic-ink` for bubbles, `narration-yellow` for the narration strip, `art-mat` behind loading art, `map-capital` for capital-city pins.
- **Feedback**: `ok-green` and `bad-red` (with night twins), only for right and wrong answers.
- **On-accent** (`on-accent`, dark `night-on-accent`): text on a solid oxblood fill (panel numbers, selected buttons). White in light mode, near-black in dark mode, where oxblood lightens.

### Named Rules
**The Two Inks Rule.** Oxblood and gilt are the only decorative accents. Any new accent colour must earn a semantic job (like ink-blue for "the book's words") or it doesn't ship.

**The Comic Ink Rule.** Speech bubbles, narration and map pins always use the fixed comic colours, never theme tokens, so they read the same over any illustration in either theme.

## Typography

**Display and body font:** Iowan Old Style (with Palatino Linotype, Palatino, Georgia, serif)
**Label and control font:** system-ui sans-serif
**Bubble font:** Comic Sans MS (with Chalkboard SE, Marker Felt, Trebuchet MS)
**Code font:** ui-monospace, SFMono-Regular, Menlo, Consolas, monospace

**Character:** A book serif carries every sentence she reads. A quiet system sans in tracked capitals does the signposting. The comic hand appears only inside bubbles, where it belongs to the characters.

### Hierarchy
- **Display** (regular, `clamp(32px, 6vw, 54px)`, 1.08): the chapter or unit title in the centred hero. Nothing sits between it and the breadcrumb above it.
- **Section head** (700, 13px, 0.16em, uppercase, oxblood, 2px rule below): every section on a chapter page (panels, vocabulary, Boss quiz, and so on).
- **Body** (regular, 19px, 1.65; 18px under 720px): all reading text. Prose is capped at 62ch (about 75 characters) inside the 980px column; the narration strip and text-only boxes cap their text with right padding so the strip still spans the panel.
- **Narration** (regular, 18.5px, 1.5): the yellow narration strip under each panel.
- **Label** (600, 13px, 0.14em, uppercase): the "From the book" label, panel headers, the Big Question tag. Never as a kicker above a page title.
- **Control** (600, 15px): buttons and blanks.
- **Bubble** (700, `max(12.5px, 1.62cqw)`, 1.28): scales with the panel width, with a legibility floor. The speaker name above the line is 0.7em but never below 11px. Keep the 1.28 line height: every bubble position was laid out against it.
- **Code** (regular, 0.82em inline, 14px in blocks): the monospace stack for commands, paths and other `<code>` text.

### Named Rules
**The No Kicker Rule.** No tracked-caps label above a page title. Where the page sits ("Chapter 19") is the last step of the breadcrumb; the curriculum line on a unit page sits under the title.

**The Serif Reads, Sans Signposts Rule.** If a child reads it as content, it's set in the serif. If it names, numbers or operates something, it's set in the system sans.

## Layout

A single centred column: 980px max on chapter pages, 900px on index pages, 16px side gutters. Chapter pages scroll top to bottom: hero, the sticky "here" bar (the current section and a gilt progress rule, blurred parchment behind it), then the panel sequence and the activity sections. Panels sit 34px apart. Bodies inside them are inset 18px top and 22px on the sides. Art is fixed at 16:9 with bubbles absolutely positioned in percentages, so a panel scales as a unit. Card grids use `auto-fill` with a 250px minimum. Under 720px the body steps down to 18px and the table of contents becomes a full-width drawer. Under 560px, long labels in the here-bar hide. Every page must hold up at 200% zoom.

## Elevation & Depth

Mostly flat paper with one soft, warm lift. Panels, unit cards and the index cards use the single shadow token so they float slightly off the parchment. Everything else is separated by 1px rule lines and tonal surfaces (vellum over parchment, linen as the recessed tone). Bubbles have a small hard offset shadow, like printed comic art.

### Shadow Vocabulary
- **Page lift** (`box-shadow: 0 6px 24px rgba(60,40,10,.12)`; dark `0 6px 24px rgba(0,0,0,.4)`): panels and index cards only.
- **Comic offset** (`box-shadow: 2px 3px 0 rgba(0,0,0,.35)`): speech bubbles.

### Named Rules
**The One Lift Rule.** There is one ambient shadow. Never stack it, and never put it on controls.

## Shapes

Gently rounded throughout, with the radius growing with the container: 7px panel-number tags, 9px buttons, 10px fields, 12px chips, cards and Q&A boxes, 14px index cards and the Big Question box, 16px panels and bubbles. Badges are full pills. Thought bubbles are ellipses (`50% / 42%`) with two trailing circles. Speech-bubble tails are CSS border triangles in four corners (bl, br, tl, tr), drawn as a dark outer triangle with a white inner one.

## Components

### Buttons
- **Character:** plain paper keys. They should look clickable without shouting.
- **Shape:** gently rounded (9px), with a 1.5px rule-line border.
- **Default:** vellum fill, ink text, control type, 9px 14px padding.
- **Hover:** the border turns oxblood.
- **Focus:** every button, link, input, summary and focusable card shows a 3px gilt ring with a 2px offset when reached by keyboard (`:focus-visible`). Components may override it (the here bar uses an inset 2px ring).- **On / selected:** a solid oxblood fill with white text. In dark mode the text flips to night parchment.
- **Fill-in blank:** a dashed border, min 96px (64px on narrow screens). It goes solid oxblood when selected and solid ok-green with a green tint when correct.

### Chips
- **Style:** a soft-linen fill, a 1px gilt border, 12px radius, 16px text. The keyword is bold oxblood.
- **Game chips** (`chips2`): button chips in 15.5px sans. When used, they drop to 35% opacity.

### Cards / Containers
- **Panel:** a vellum fill, a rule-line border, 16px radius, page lift. A header strip carries an oxblood number tag and a faded-ink label above the 16:9 art.
- **Flip card** (vocabulary, Fact or Fib): a soft-linen face with a 1.5px gilt border and 12px radius. It flips with a 0.5s 3D rotation (none with reduced motion). The front word is 26px oxblood.
- **Q&A card:** vellum, rule-line border, 12px radius, 14px 18px padding. Checklist rows are at least 44px tall.
- **Activity boxes** (checkpoint, try-it, traps, lab, aside, quick path): the standard box with a full 1.5px border in the activity colour (gilt, ok-green, bad-red, ink-blue). Never a bar down one side.
- **Remember for the test:** not a box. A 1.5px gilt rule across the panel body, then the gilt-text label and the sentence.
- **Think deep:** questions separated by rule lines, not boxed inside the box.
- **Big Question:** vellum, a 2px gilt border, 14px radius, 20px text, with a gilt small-caps tag.

### Inputs / Fields
- **Search** (home index): vellum, a 1.5px rule-line border, 10px radius, 17px text.
- **Checkboxes:** native, at 22px.

### Navigation
- **Here bar:** sticky at the top, parchment at 94% opacity with an 8px backdrop blur, a rule-line border below and a 2px gilt progress rule. The current section label opens the table-of-contents dialog. Focus shows a 2px gilt outline.
- **Breadcrumbs:** 13px sans, ink-blue links, faded-ink separators, with tap targets padded to about 44px. On a chapter page the last step is the chapter itself, in ink, marked `aria-current="page"`.

### Speech Bubble (signature)
White on comic ink, a 2px outline, 16px radius, the comic offset shadow, and bold comic-hand type that scales with the panel. A small oxblood caps line names the speaker. Tails come in four corner variants plus `notail`. Thought bubbles are ellipses, italic and centred. A narration strip (yellow, 2px comic-ink top border) under the art carries the narrator's voice in the serif.

## Do's and Don'ts

### Do:
- **Do** take every colour from the token set and its night twin, so light and dark themes both work.
- **Do** keep reading text in the serif at 19px (18px under 720px) and labels in 13px tracked system-sans capitals.
- **Do** use gilt for borders, rules and badges, and oxblood for headings, numbers and selected states.
- **Do** keep bubbles, narration and map pins on the fixed comic colours.
- **Do** put text on a solid oxblood fill in `on-accent`, never hard-coded white.
- **Do** keep the 3px gilt focus ring on everything focusable. Never remove an outline without replacing it.
- **Do** keep every tap target at least 44px tall and every page usable at 200% zoom.

### Don't:
- **Don't** make it babyish: no toddler-cartoon shapes, candy colours, bouncing mascots or rounded-everything bubble fonts outside speech bubbles. The readers are in Grade 4.
- **Don't** set text in plain `gilt` (`#a97c1f`, 3.7:1 on vellum). Text that should read as gold uses `gilt-text`.
- **Don't** add a second shadow style or put the page lift on buttons.
- **Don't** draw a coloured bar down one side of a rounded box, or put a card inside a card.
- **Don't** introduce a new accent colour without a semantic job.
- **Don't** hand-edit generated chapter pages. Style changes go in the lesson-comic template, then the chapters are rebuilt.
