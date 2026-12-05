# mixo-app-style

How Mixo apps and tools are designed (any mixo<Name> app): flat plates and hairlines, instrument-like keys,
Atkinson Hyperlegible Next for words and Roboto Mono for numbers, dense. Colour is a set of roles, never fixed
values: each app fills them with its own palette, light, dark or both. Packaged as an agent skill for Claude Code
and Codex.

| File | What |
|---|---|
| `SKILL.md` | The skill: the wordmark rule, fonts, text styles, colour roles, keys, 3D tool rules, how to apply it |
| `tokens.css` | Type, text styles, geometry, density, and the list of colour roles. No colour values |
| `palette.example.css` | One palette, light and dark, to start from. An example, not the rule |
| `base.css` | Components (keys, segmented, panels, fields, lists, header, footer), role tokens only |
| `locale.ts` | The app language rule: detect from the browser's languages in order, any zh -> zh-Hant, English fallback, save only a pick |
| `preview.html` | Every component on one page, with a System / Light / Dark switch |
| `wordmark/make_wordmark.py` | Makes an app's wordmark: emblem + `mixo` upright + the name in italic, outlined |
| `wordmark/emblem.svg` | The Mixo emblem the generator puts first |
| `wordmark/mixodental.svg` | Example output |

## Quick start for humans (no AI needed)

- **Prerequisites:** none to use the CSS. Python 3 with `fonttools` (`pip install fonttools`) and the two Atkinson
  Hyperlegible Next variable fonts to make a wordmark. PowerShell 7 or bash to link the skill into agents.
- **Install on this machine:** the one real folder is `S:\ai\skills\mixo-app-style`, linked into the agent folders by
  `pwsh -File S:\ai\skills\skills-hub\hub.ps1 doctor -Fix`. Use `install.ps1` only on another machine.
- **Build / test:** nothing to build, no automated tests. The check is visual: open `preview.html` and look at it in
  Light and in Dark.
- **Use in an app:** copy `tokens.css`, write the app's palette (from `palette.example.css`), copy `base.css`; load
  them in that order. `SKILL.md` "New app" gives the steps.
- **Make a wordmark:** `python wordmark/make_wordmark.py Dental mixodental.svg`.
- **Changing it:** see [`MAINTAINING.md`](MAINTAINING.md).

## Install

```powershell
git clone https://github.com/mixocreative/mixo-app-style
cd mixo-app-style
./install.ps1        # Windows: junctions into ~/.claude/skills, ~/.agents/skills, ~/.codex/skills
```

```bash
./install.sh         # macOS / Linux: symlinks, same three folders
```

Update everywhere with `git pull`.

## Fonts

Atkinson Hyperlegible Next (SIL Open Font License 1.1) and Roboto Mono (Apache 2.0). Apps bundle the woff2 files
with the licences; `preview.html` loads them from Google Fonts for convenience only. Japanese and Chinese come from
the reader's machine.

## Licence

MIT, see `LICENSE`.
