# mixo-app-style

House UI style for Mixo apps and tools (mixomesh, mixosupports, …): unbleached paper, warm grey
ink, hairlines, one red, flat, dense. Packaged as an agent skill for Claude Code and Codex.

| File | What |
|---|---|
| `SKILL.md` | The skill: rules, colour roles, how to apply to a new app or add a style switch |
| `tokens.css` | Palette, type, density tokens |
| `base.css` | Components at Dense density (buttons, segmented, fields, lists, header, footer) |
| `preview.html` | Open in a browser to see everything together |

## Quick start for humans (no AI needed)

- **Prerequisites:** none to use it. PowerShell 7 (for `install.ps1`) or bash (for `install.sh`) to link it into agents.
- **Install on this machine:** the one real folder is `S:\ai\skills\mixo-app-style`, linked into the agent folders by
  `pwsh -File S:\ai\skills\skills-hub\hub.ps1 doctor -Fix`. Use `install.ps1` only on another machine.
- **Build / test:** nothing to build, no automated tests. The check is visual: open `preview.html` in a browser.
- **Use in an app:** copy `tokens.css` and `base.css` into the app and import them; never re-type the values.
  `SKILL.md` section "New app" and "Adding to an existing app (style switch)" give the steps.
- **Where to look first:**
  - `tokens.css`: the palette, type and density values. The single source of truth.
  - `base.css`: the components built from those tokens.
  - `SKILL.md`: colour roles ("most common mistake"), 3D viewport tool rules, common mistakes.
  - `preview.html`: every component on one page.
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

## Font

Zen Kaku Gothic New (SIL Open Font License 1.1). Apps bundle the woff2 files (400, 500) with the
licence; `preview.html` loads it from Google Fonts for convenience only.

## Licence

MIT, see `LICENSE`.
