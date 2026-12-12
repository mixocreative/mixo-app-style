---
name: mixo-app-style
description: Use when building, restyling, or reviewing the UI of a Mixo app or tool (any mixo<Name> app - 3D-print prep, editors, desktop-style web tools from mixocreative), when making or changing a Mixo app's logo or wordmark, when asked for "Mixo app style", "our UI style", "our app design", "dense/compact UI", "light or dark theme" for an app, choosing between the Flat and the Industrial (Teenage Engineering / FUI instrument) look, hover or pressed colours, or when adding a style switch between an app's old look and the Mixo style. Not for Mixo marketing pages or sites (that is Mixo-web).
---

# Mixo App Style

## Overview

How Mixo **apps** are designed, whatever the app does: flat plates and hairlines on a strict grid, keys like a
small studio instrument, one face for words and one for numbers, **dense**. Colour is a set of **roles**, never
fixed values: each app picks its own palette, and a palette may be light, dark, or both.

Source of truth: `tokens.css` (type, text styles, geometry, density, the role list) + `base.css` (components,
roles only) in this folder: copy them, never re-derive values. `palette.example.css` is one palette (light and
dark) to start from; it is an example, not the rule. The wordmark comes from `wordmark/make_wordmark.py`.

**Not Mixo-web.** Mixo-web is the marketing-site shell. Do not borrow its palette, fonts or theme toggle for an app.

## Pick a look first

Two looks share the roles, fonts, text styles, one-primary rule and hover rule below. **Ask the owner which one** for a
new app (an existing app keeps the look it ships unless told otherwise), and say which one a review checked against.

| Look | Feels like | Edges and keys | Where it is written |
|---|---|---|---|
| **Flat** (the default) | a quiet studio tool: flat plates, hairlines, dense | 1px hairlines, square plates, 3px keys, no shadow | everything below this section, `tokens.css` + `base.css` |
| **Industrial** | Teenage Engineering hardware, FUI instrument | 1.5px ink edges, 6/10px corners, keys with a bottom lip and an icon each, red main action, readouts | "The Industrial look" below, on top of Flat |

An app may ship both behind a style switch ("Adding to an existing app"); one is the default, the other a choice the
person makes and the device keeps.

## Hover, pressed and chosen states (every look)

Owner's rule, 2026-12-13, after a hero key went ink-on-ink on hover and every check passed it.

- **A rule that changes a key's fill also sets its words and its icon colour, in the same rule.** A hover rule written for
  one look (an ink fill under white words) is inherited by a look whose words are ink: the words vanish.
- On any state, words keep **4.5:1** against the fill and icons **3:1**. A state must never take the words' own role as
  its fill (`--ink` fill under `--ink` words, `--primary` fill under `--primary` words).
- Hover is a small move: one surface step (`--surface` -> `--sunken`), an underline, or the primary's `--primary-hover`.
  Never invert a large tile or hero on hover; inversion is the **pressed / chosen** state of a toggle or segment only.
- A hero on a pattern (dot grid, marks) keeps the pattern on hover and changes only the plate under it.
- **Check it with the real mouse:** hover every key, tile and tab on every screen and measure the words and icon on what
  is drawn then. A resting-page contrast check cannot see hover, and most skip text on a gradient - which is exactly
  where a hero sits. (3DGEN: `scripts/industrial_audit.py` `hover_findings`, run on every screen of the inventory walk.)

## The wordmark

Owner's rule, 2026-12-05. Every Mixo app's mark is built the same way; only the word after `mixo` changes.

- **The emblem first** (`wordmark/emblem.svg`), then the letters 48 units after it, on the emblem's baseline.
- **`mixo` upright**, lower case, Atkinson Hyperlegible Next **Bold**.
- **The product name in italic**, Atkinson Hyperlegible Next **Bold Italic**, written as it reads (`Dental`, not
  `DENTAL`), **straight after `mixo` with no space**. The italic is what shows where `mixo` ends; a space would
  split one name into two words. So: **mixo***Dental*, **mixo***Mesh*, **mixo***Supports*.
- Both words are **outlined to paths** at one x-height, never live `<text>`: live text falls back to the system
  face on a machine without the font, and the name changes shape from one computer to the next.
- `fill: currentColor`; the CSS gives it `--brand`, the one role that belongs to the mark alone.
- The accessible name is the whole word (`aria-label="mixoDental"`).

Make one: `python wordmark/make_wordmark.py Dental mixodental.svg` (needs `fonttools` and the two Atkinson
Hyperlegible Next variable fonts; `--fonts DIR` if they are not installed). Paste its paths into the app. Never
hand-edit a letter: the generator is what keeps every app's mark the same. `wordmark/mixodental.svg` is an example.

## Fonts

| Use | Face | Weights | Licence | How it ships |
|---|---|---|---|---|
| Every Latin word: UI, keys, body, headers, the wordmark | **Atkinson Hyperlegible Next** | 400, 500, 600, 700; 700 italic for the wordmark | SIL OFL 1.1 | bundled woff2 |
| Every number, measurement and ID; the screen title | **Roboto Mono** (tabular figures) | 400, 700 | Apache 2.0 | bundled woff2 |
| Japanese words | the reader's machine: Hiragino Sans, Yu Gothic UI, Yu Gothic, Meiryo, Noto Sans JP | as installed | - | platform |
| Traditional Chinese words | the reader's machine: PingFang TC, Microsoft JhengHei, Noto Sans TC | as installed | - | platform |
| A title in Japanese / Chinese | Noto Serif JP / TC, Hiragino Mincho ProN, Shippori Mincho B1, MS PMincho / Songti TC, PMingLiU | as installed | - | platform (or a subset bundled) |

- Why Atkinson: it keeps apart the letters and digits a reader can mix up (0/O, 1/l/I, 6/8) - what a person reading a
  measurement needs. It has no kana or kanji, so CJK falls through to the face behind it, glyph by glyph.
- **Chinese never falls back to a Japanese face**: the kanji forms differ. `--font-ui-zh` names Chinese faces first.
- **A family with one weight early in a stack makes every heading in that language light**: the browser picks the
  family first and the weight second. Keep faces that carry a real bold ahead (measured: MS PMincho before Yu Mincho).
- Bundle the Latin faces (apps run offline and in Electron); never load web fonts at runtime; never inline fonts as
  `data:` (strict CSP blocks them). Ship each licence file.

## Text styles

Three, and only three. Size and weight tell them apart, never shouting.

1. **Title** - the one large line that names a screen. `--font-title`, 30px (`.title`) or the window-following
   `.screen-heading`, sentence case, never uppercased, never tracked, one per screen.
2. **Header**, four levels - the app (h1 13px), a screen (h2 12px), a group (h3 11px), a field label (10.5px). Sans,
   weight 700, written as the words are written. **The one tracked-caps text in an app is a panel's title bar.**
3. **Content** - sentence case, 12.5px on a 1.65 line; small print 11.5px. Keys: 11.5px, weight 600, `.02em`.

Numbers and IDs are always `--font-number` with `tabular-nums` (`.num`), so a column of them lines up.

## Colour roles

No values here: the palette fills them. Each role has one meaning; a colour used outside its role stops meaning it.

| Role | Means | Appears on |
|---|---|---|
| `--paper` `--surface` `--sunken` | body, raised, hover/selected | three surface steps only, never five |
| `--line` `--line-strong` | hairlines | borders, rules, the header's bottom edge |
| `--ink` `--muted` | text; captions, units, disabled | also the **pressed/checked fill** (ink fill, surface text) |
| `--primary` `--primary-hover` `--primary-ink` | the one main action of a step | Next, OK, Done: **one per view** |
| `--accent` | engaged, active, in range | meters, progress, focus ring, the current-item badge, a hover underline |
| `--accent-strong` | the accent as a word | rare accent text; the way-back key's fill |
| `--accent-soft` | a quiet range | range bands; the engaged segment's underline |
| `--selected` | chosen, a zone, the second action | a chosen row, a zone on a model, Regenerate beside Generate |
| `--note` | why something is held | the background of a held-panel note, not an alarm |
| `--signal` | alert: a problem, or cannot be undone | problem marks; the `.danger` outline. **Nothing else** |
| `--brand` | who the app is | **the wordmark only**; no control, status or 3D mark |
| `--warning` `--success` `--info` | status | a dot or icon beside the word; the word carries the meaning |

**Light or dark, never only one by assumption:**

- Every colour in a component is a role. **No literal colour in component CSS** - no `#fff`, `white`, `black`: white
  text on a primary is right in light and invisible on the pale primary a dark palette chooses. Use `--primary-ink`,
  `--surface`, `--paper`.
- A palette fills **every** role in **every** scheme it ships. `palette.example.css` shows the shape: the system
  setting by default, `<html data-scheme="light|dark">` to override, and `color-scheme` saying which schemes exist.
- A hover that moves a fill away from the text on it mixes toward the role on the other side of that text
  (`color-mix(in srgb, var(--accent-strong) 82%, var(--ink))`): darker in light, lighter in dark.
- Tints are `color-mix` of a role with a surface, never a second hand-picked colour.
- A 3D scene's neutral room (background, light, grid, the model's plastic) is themed by roles. Colours the **domain**
  fixes (e.g. a support area that must be red) are the app's own decision, recorded in the app, not palette roles.

## Keys

| Key | Class | Looks like | Use |
|---|---|---|---|
| Base key | `button` | hairline box on `--surface`, 3px round, 11.5px / 600 | any command |
| Main action | `.primary` | filled `--primary`, `--primary-ink` word | the one way on of a step |
| Way back | `.back-key` | **square**, filled `--accent-strong`, word and arrow in `--surface` | Back / ←; told apart from the primary by colour |
| Cannot undo | `.danger` | `--signal` outline and word, transparent | delete, discard. Never filled, never hover-to-fill |
| Pressed toggle, chosen tab | `[aria-pressed=true]` | ink fill, surface word | a view toggle that is on |
| Segmented | `.segmented` | one hairline bar; chosen = ink; engaged tool adds a 3px `--accent-soft` underline | modes, presets, languages |
| Choice | `.choice-key` | all alike; hover = 4px accent underline, word in `--accent-strong`; chosen = surface + 2px accent ring | picking a kind or type from cards |
| Picture only | `.icon-key` | square, `--row` wide | a row of tool keys; the word stays for a screen reader and the hint |
| Joined | `.step-nav` | keys in one bar, square inner edges | Back + Next |
| Press next | `.attention` | a ring outside the key, accent | the key the reader should press next, without filling it |
| Disabled | `:disabled` | muted, 55% | never removed silently: say why nearby |
| Focus | `:focus-visible` | 2px `--accent` outline, 1px offset | every key and input |

Never leave a CSS selector list ending in a comma: the list carries on into the next rule's body (an app once drew
every focused key as a 30px title that way).

## Quick reference (geometry and density)

| Thing | Value |
|---|---|
| Radius | plates, panels, bands, the way-back key: **0**; keys and chips: **3px** |
| Shadows | none; only inset underlines, focus and attention rings |
| Rows | 22px (`--row`); header 32px; footer 22px; panel padding 8px; panels ~220/240px |
| Motion | `.12s`; none under `prefers-reduced-motion` |

## Panels, group headings and collapsibles

- A **panel title** is a solid bar: open = ink with surface text, closed = sunken with ink, so open and closed read
  across the room. Tracked caps at 10.5px - the one place in the app.
- A **group heading** inside a panel is a muted label over a hairline (`.panel h3`), not a band.
- A **collapsible** group has its chevron on the **left** (right = closed, down = open, turns in `--dur`), on a
  sunken band; hover → `--line`. No faint `+ / -` at the far right: users miss it.
- Counts in a heading (`.count`) are weight 400, muted, number face.

## 3D viewport tools and modes

Lay users first.

- **View controls** (e.g. Tips only, Bottom view, Fit view): a small group of plain word keys floating at the
  viewport's top right, under the mode's own toggle. A toggle that is on = ink fill. Move the group rather than let
  a mode bar cover it.
- **A tool mode** gets a hairline frame round the viewport, a badge top-left naming the mode and the current tool in
  words ("Click supports to select"), and one bar: tool segmented control → that tool's options → contextual
  actions → **Done** (the mode's one primary).
- **Contextual actions** appear only when they apply: "{n} selected" (muted count) + actions. Delete there is still
  a `.danger` outline, never a filled key; Clear is a plain key.
- **Input:** never need a key held while dragging, and no right-drag. Every shortcut (Shift/Ctrl+click, Delete, Esc)
  also has a visible key. For brush-like tools, where the drag starts decides: on the object = the tool, on empty
  space = orbit. Show it with the cursor: tool ring/icon only over the object.
- **Names:** two tools with similar gestures get different words. "Paint / Erase / Brush" only for marking a surface;
  "Select / Drag over / Size" for picking objects. Never reuse one for the other.
- **3D marks are content:** selected = `--accent` (solid = selected, see-through = preview under the pointer),
  about to be removed = `--signal`, a zone = `--selected`. One colour, one meaning. Mark the whole object (the whole
  support body), not a dot near it.

## Language

Every Mixo app ships en, zh-Hant and ja, and picks the language the same way. Copy `locale.ts`; do not re-derive it.

- **Detect** from the browser's preferred languages, **in order** (`navigator.languages`, not only
  `navigator.language`): the first one the app has wins. A French-first browser that also lists zh-TW gets zh-Hant.
- **Any Chinese is Traditional Chinese** (`zh`, `zh-CN`, `zh-TW`, `zh-HK` -> `zh-Hant`). Japanese -> `ja`.
- **English is the fallback** when none of the preferred languages is one the app has.
- **Save only a pick.** The language is stored (`<app>-locale-v1` in localStorage, try/catch guarded) only in the
  language menu's change handler. A detected language is never saved, so it is detected again on every load and
  follows the browser. Trap: a state subscriber that writes the language saves the detected one on the first visit,
  and the browser language is never read again.
- **Apply** to `document.documentElement.lang` too (screen readers and the zh/ja font choice in `--font-ui-zh` read it).
- The language picker sits in the header; its option labels are each language's own name (English, 繁體中文, 日本語).

## The Industrial look (instrument / FUI variant)

Owner's direction, 2026-12-12, first shipped as 3DGEN's default look. A **variant** an app may choose, not a replacement for
the rules above: it keeps the roles, the fonts and the one-primary rule, and changes surfaces, edges and ornament. References:
Teenage Engineering hardware (OP-1, Field) and **FUI** ("fictional user interface", sci-fi HUDs; also called cassette
futurism, graphic realism, technical-instrument UI) - readouts, registration marks, tick dials, segmented bars.

| Thing | Industrial |
|---|---|
| Page (`--paper`) | very light beige (3DGEN: `#fbfaf8`, made lighter on the owner's word 2026-12-13); never a dark putty |
| Plate (`--surface`) | white (`#ffffff`): the 1.5px ink edge, not the shade, separates it from the page; recessed slots and inputs one shade darker (`#f3f2ee`) |
| Scheme | light only by default: the owner rejected a dark Industrial (3DGEN, 2026-12-13). Ship dark only when asked |
| Edges | **1.5px** in `--ink` (charcoal `#1a1a1a`) on every module and key; `--line` 1px only for dividers inside a module |
| Corners | modules 10px, keys and inputs 6px; pills only for LED dots |
| Keys | one treatment for every key: 1.5px ink edge, a **bottom lip** `0 2px 0 var(--ink)`, pressed = `translateY(1px)` + 1px lip. **Every key carries an icon** with its word (icon-only keys keep the word for the screen reader) |
| Main action | `--primary` = signal red (`#d92b2b`), still **one per view**; red also = the wordmark and live indicators. Gold is not used in this look |
| Hero module | the one work area of a screen: dot grid `radial-gradient(<dot> 1px, transparent 1px) 0 0 / 16px 16px` and a short red bar on its left edge |
| Readouts | small number-face lines `LABEL  value` (engine, photos 2 / 8, jobs 3), **in the screen's language** (no English decoration on a zh/ja screen), muted label, ink value |
| Ornament | `+` registration crosshairs at module corners, segmented block bars for progress `[■■■□□]`, tick marks on any dial; sparingly, never on dense lists |
| Status | LED dots: ready green, pending amber, off stone grey; the word beside it carries the meaning |
| Dialogs | a detachable module: 1.5px edge, a header bar with the title, a 3px lip under it |

The lip is this look's one exception to "no shadows": it is a hard edge, not a blur. Ship it as its own stylesheet loaded
last and scoped `:root[data-ui-style="industrial"]`, re-valuing the roles; the app's other looks stay pixel-identical.

## New app

1. Copy `tokens.css`, then write the app's palette (start from `palette.example.css`; fill every role in every scheme
   it ships), then `base.css`. Load in that order.
2. Bundle Atkinson Hyperlegible Next and Roboto Mono (woff2, the weights in "Fonts") with their licences; add them to
   the service-worker cache if any.
3. Make the wordmark with `wordmark/make_wordmark.py <Name>`; put it in the header in `.app-logo`.
4. Use `base.css` classes: the keys table above, `.segmented`, `.panel-title`, `.field-row` + `.number`, `.check`,
   `details/summary`, `.list li.selected/.current`, `.note`, `.progress-*`, `.title`, `.num`, `header`, `footer`.
5. Copy `locale.ts` for the language rule ("Language"). Labels must fit in en / ja / zh-Hant; long labels wrap the value to its own line, never clip.
6. **Unit labels (`.number small`) size to their text, never to a fixed width.** `.number` is a flex row, so a
   `width` there is a basis `flex-shrink` can squeeze further - which is how a 16px unit box clipped `mm` (20.4px) and
   cut `mm/s` down to `mm/` in every app that copied this file. The rule is `flex: none` + `white-space: nowrap`,
   with `min-width: 2em` as the floor that keeps the input column aligned. Measure a new unit before adding it.
7. Check it in **both** schemes before calling it done (or say which one the app ships, and why).

## Adding to an existing app (style switch)

Keep the old look as **Original**; add **New** = this style.
- One extra stylesheet, linked last. Scope every rule under `:root:not([data-ui-style="original"])` so New is the
  default even before JS runs; remap the app's existing tokens onto the roles first, then override only what tokens
  miss. Add a test that fails on any unscoped selector. Original stays pixel-identical.
- Map the app's generic accent token to the right **role** by meaning (main action → `--primary`, engaged →
  `--accent`, alert → `--signal`); one accent token for all three leaks one colour into every icon and outline.
- Apply the stored choice from a versioned localStorage key, e.g. `<app>-ui-style-v1` → `{ v: 1, style }`,
  try/catch guarded, in the earliest script the CSP allows (often a `<head>` module, not inline).
- Panel widths set by JS ignore CSS variables: give the JS per-style defaults and remember widths per style.
- Breakpoint-specific grids: scope density overrides to the same media queries the app uses.
- The switch lives next to the language picker; labels translated.
- A 3D-viewport glass HUD keeps its glass material but takes the fonts, density and role states.

## Common mistakes

| Mistake | Fix |
|---|---|
| A colour literal (`#fff`, `white`) in a component | the role: `--primary-ink`, `--surface`, `--paper` |
| A palette with a role missing in one scheme | fill every role in every scheme shipped |
| "Light only" or "dark only" assumed in a component | roles only; the palette decides the scheme |
| `--brand` on a key, status or 3D mark | `--brand` is the wordmark's alone |
| Two filled keys of the same colour side by side | primary = `--primary`; the way back = `--accent-strong`, square |
| Delete as a filled key | `.danger` outline; Done stays the one primary |
| Accent colour as a segment's fill | ink fill; the engaged tool adds the accent-soft underline |
| `MIXO DENTAL`, `mixo Dental`, a whole-italic mark, live `<text>` | the generator: **mixo***Dental*, outlined |
| system-ui / Segoe UI as the face | Atkinson Hyperlegible Next, bundled |
| Numbers in the word face | `--font-number` + `tabular-nums` |
| Chinese falling through to a Japanese face | `--font-ui-zh` names Chinese faces first |
| Uppercase-tracked headers everywhere | sentence case; tracked caps only on the panel title bar |
| Shadows, 4-8px radius on panels | flat, square plates, 3px only on keys |
| Five background shades | paper / surface / sunken |
| Loading web fonts at runtime | local woff2 |
| Faint `+`/`-` at the right of a collapsible | left chevron on the band |
| Shift/Alt+drag as the only way to select | a visible tool key; drag from the object |
| "Brush" for both painting and selecting | Paint/Erase for surfaces, Select/Drag over for picking |
| A fixed `width` on a unit label | `flex: none` + `nowrap`, `min-width: 2em` |
| Saving the detected language on first load | save only in the language menu's change handler (`locale.ts`) |
| Reading only `navigator.language` | walk `navigator.languages` in order (`pickLocale`) |
| A selector list ending in a comma | it swallows the next rule; delete the comma |
| A hover that sets `background` and not `color` | set both in the same rule; check with the mouse on every look |
| An ink or primary fill on hover under words of the same role | one surface step on hover; inversion only for chosen / pressed |
| A contrast check of the page at rest called "done" | hover every key with the real mouse and measure again |
| Building without saying which look | ask: Flat or Industrial ("Pick a look first") |

Preview of the components in both schemes: open `preview.html` and use its System / Light / Dark switch.
