# Maintaining mixo-app-style

Five design files, a language module (`locale.ts`), a wordmark generator and a skill. There is no build and no test runner. `tokens.css` is the
single source of truth for type, geometry and density, and it names the colour ROLES; it holds no colour value
(owner, 2026-12-05: "do not fix the color, should not be set only dark or light"). Every Mixo app copies it, so a
change here is a decision about every app.

## Where to look first

- `tokens.css`: type faces, the three text styles, geometry, density, and the role list in its header comment.
- `palette.example.css`: one palette, light and dark. An example; apps write their own.
- `base.css`: components. Role tokens only: a colour literal here is a bug (it is right in one scheme only).
- `locale.ts`: the language rule, framework-free TypeScript. Apps copy it; `SKILL.md` "Language" states the same rule in words, so change both together.
- `preview.html`: all components together, with a System / Light / Dark switch. The only visual check there is.
- `wordmark/make_wordmark.py`: the wordmark rule as code. `emblem.svg` is its input; `mixodental.svg` an example.
- `SKILL.md`: the rules an agent follows; keep it in step with the CSS files and the generator.
- `install.ps1`, `install.sh`: link the repo into `~/.claude/skills`, `~/.agents/skills`, `~/.codex/skills` for a
  machine that does not use skills-hub. On this machine use `hub.ps1` instead.

## Run the gate

There are no automated checks. Before a push:

1. Open `preview.html` in a browser and look at every section in **Light and in Dark** (about 2 minutes): every
   key's word readable on its fill, the panel title bars, the note, the dense row height (22px).
2. No colour literal crept into the components: `grep -nE "#[0-9a-fA-F]{3,6}|white[^-]|black" base.css tokens.css`
   must print nothing but comments.
3. Every role is set in every block of `palette.example.css` (three blocks: light, dark by system, dark by switch).
4. `pwsh -File S:\ai\skills\skills-hub\hub.ps1 doctor` (a few seconds): this skill must not be flagged.
5. If you changed a size or a face, make `SKILL.md` ("Fonts", "Text styles", "Quick reference") say the same in the
   same commit. If you changed the wordmark rule, change `make_wordmark.py` in the same commit.

## Large-file debt

Regenerate with:
`git ls-files | ForEach-Object { $n = (Get-Content $_).Count; if ($n -gt 600) { "$n $_" } }`

None: the largest file is `SKILL.md` at 215 lines.

## Known rough edges

- The "Quick reference" and "Text styles" values in `SKILL.md` are typed twice (there and in `tokens.css`); nothing
  checks they match. Not fixed: a check would be code, and the tables are short. Next step if they drift: a small
  script that diffs them.
- The dark set in `palette.example.css` is written twice (the system-setting block and the `data-scheme` block):
  a media query cannot share a body with an attribute selector without a build step. Edit both or neither.
- `preview.html` loads Atkinson Hyperlegible Next and Roboto Mono from Google Fonts for convenience only; offline it
  falls back to system faces. Apps must bundle the woff2 files with their licences (see README, "Fonts").
- Apps styled before 2026-12-05 (Zen Kaku Gothic New, the paper palette, red as the one accent, light only) are not
  migrated by this change: they copied the old files. Each moves when it is next restyled.
- Mixo marketing sites do not use this style; they use `Mixo-web`. Do not borrow palette, fonts or the theme toggle
  across the two.

## Decisions

> 2026-12-05, owner: the wordmark is the emblem, `mixo` upright, then the product name in italic with no space
> ("only Dental should be italic, and mixo should have no space between it and Dental ... we will change whatever
> after mixo with same rule same font and same logo"). Outlined from Atkinson Hyperlegible Next Bold / Bold Italic
> by `wordmark/make_wordmark.py`. Same day: the skill describes how Mixo apps are designed without naming one app,
> lists the fonts and the key styles, and does not fix colours or a scheme. The design written down is mixoDental's
> instrument theme (its keys, text styles and faces), with its colours turned into roles; its light colours are
> the example palette's light set, and the dark set is new.

> Doc scope decided 2026-12-02 (owner: "easy for human coding without reliant on ai"). Fable (decider) and
> Codex (second opinion) voted. Data/fixture/asset folders: one provenance README at the parent, no per-file
> map — Fable (b), Codex (a: per-file map); Fable's call taken. Third-party code: one parent entry with upstream
> and version — Fable (b), Codex (a). vendor/ copies: documented in the consumer, maps stay at the source —
> both (b). Large-file debt: every file listed, written next cuts for the top files, the rest grouped by
> reason — Fable (b), Codex (a: a cut per file). Docs added only as new files where someone else's
> uncommitted work is in the tree — both (a).
