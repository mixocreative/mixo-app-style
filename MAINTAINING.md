# Maintaining mixo-app-style

Four design files and a skill. There is no build and no test runner. `tokens.css` is the single source of truth;
every Mixo app copies it, so a change here is a decision about every app.

## Where to look first

- `tokens.css` (62 lines): palette, type, density. Change a value here and nowhere else.
- `base.css` (122 lines): components at Dense density. Uses only tokens, never raw values.
- `preview.html` (71 lines): all components together. The only visual check there is.
- `SKILL.md` (127 lines): the rules an agent follows; keep it in step with the two CSS files.
- `install.ps1`, `install.sh`: link the repo into `~/.claude/skills`, `~/.agents/skills`, `~/.codex/skills` for a
  machine that does not use skills-hub. On this machine use `hub.ps1` instead.

## Run the gate

There are no automated checks. Before a push:

1. Open `preview.html` in a browser and look at every section (about 1 minute). Check both colour roles and the
   dense row height (22px). Not run in this docs pass: it needs eyes.
2. `pwsh -File S:\ai\skills\skills-hub\hub.ps1 doctor` (a few seconds): this skill must not be flagged.
3. If you changed a token value, make `SKILL.md` "Quick reference" say the same value in the same commit.

## Large-file debt

Regenerate with:
`git ls-files | ForEach-Object { $n = (Get-Content $_).Count; if ($n -gt 600) { "$n $_" } }`

None: the largest file is `SKILL.md` at 127 lines.

## Known rough edges

- The "Quick reference" values in `SKILL.md` are typed twice (there and in `tokens.css`); nothing checks they match.
  Not fixed: a check would be code, and the table is short. Next step if they drift: a small script that diffs
  them.
- `preview.html` loads Zen Kaku Gothic New from Google Fonts for convenience only. Apps must bundle the woff2
  files (weights 400 and 500) with the SIL OFL 1.1 licence (see README, "Font").
- Mixo marketing sites do not use this style; they use `Mixo-web`. Do not borrow palette, fonts or the theme toggle
  across the two.

## Decisions

> Doc scope decided 2026-12-02 (owner: "easy for human coding without reliant on ai"). Fable (decider) and
> Codex (second opinion) voted. Data/fixture/asset folders: one provenance README at the parent, no per-file
> map — Fable (b), Codex (a: per-file map); Fable's call taken. Third-party code: one parent entry with upstream
> and version — Fable (b), Codex (a). vendor/ copies: documented in the consumer, maps stay at the source —
> both (b). Large-file debt: every file listed, written next cuts for the top files, the rest grouped by
> reason — Fable (b), Codex (a: a cut per file). Docs added only as new files where someone else's
> uncommitted work is in the tree — both (a).
