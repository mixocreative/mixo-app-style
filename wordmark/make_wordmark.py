"""Make a Mixo app wordmark: the emblem, then "mixo" upright, then the product name in italic, as one word.

    python make_wordmark.py Dental mixodental.svg
    python make_wordmark.py Mesh mixomesh.svg --fonts path/to/font/folder

The rule this draws (SKILL.md, "The wordmark"):
  - emblem.svg first, 186 units square; the letters start 48 units after it.
  - "mixo" in Atkinson Hyperlegible Next Bold, UPRIGHT, lower case.
  - the product name straight after it, NO SPACE, in Atkinson Hyperlegible Next Bold ITALIC, written as the owner
    writes it (Dental, not DENTAL). The italic is what marks where "mixo" ends; a space would split the name in two.
  - both words outlined to paths at one x-height (96.84 units on a 186 baseline box), so the mark looks the same on a
    machine without the font. Live <text> is the trap this replaces: it fell back to Segoe UI on machines without
    Atkinson and the name changed shape from one computer to the next.
  - fill is currentColor: the app's CSS gives the colour (a brand role), so one file serves light and dark themes.

Needs fontTools (pip install fonttools). The two variable fonts are Atkinson Hyperlegible Next (SIL OFL 1.1):
AtkinsonHyperlegibleNext-VariableFont_wght.ttf and AtkinsonHyperlegibleNext-Italic-VariableFont_wght.ttf.
"""
import argparse
import os
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROMAN = "AtkinsonHyperlegibleNext-VariableFont_wght.ttf"
ITALIC = "AtkinsonHyperlegibleNext-Italic-VariableFont_wght.ttf"
BASELINE = 163.87   # the emblem's own baseline; the letters stand on it
X_HEIGHT = 96.84    # the x-height of "mixo" in the first Mixo marks; every product name inherits it
LETTERS_AT = 234.18  # 186 (emblem) + 48 (the gap between emblem and m)
WEIGHT = 700


def font_dirs(extra):
    home = os.path.expanduser("~")
    dirs = [extra] if extra else []
    dirs += [
        "C:/Windows/Fonts",
        os.path.join(home, "AppData/Local/Microsoft/Windows/Fonts"),
        os.path.join(home, "Library/Fonts"), "/Library/Fonts",
        os.path.join(home, ".local/share/fonts"), "/usr/share/fonts",
    ]
    return dirs


def load(name, extra):
    for d in font_dirs(extra):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return instantiateVariableFont(TTFont(p), {"wght": WEIGHT})
    sys.exit("font not found: %s (pass --fonts DIR)" % name)


def ntos(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


def glyph(f, ch):
    return f.getGlyphSet()[f.getBestCmap()[ord(ch)]]


def draw(f, text, x, scale, paths):
    """Append one SVG path per glyph of `text`, starting at `x`; return the x after the last advance."""
    for ch in text:
        g = glyph(f, ch)
        pen = SVGPathPen(f.getGlyphSet(), ntos)
        g.draw(TransformPen(pen, (scale, 0, 0, -scale, x, BASELINE)))
        paths.append(pen.getCommands())
        x += g.width * scale
    return x


def main():
    ap = argparse.ArgumentParser(description="Make a Mixo app wordmark SVG.")
    ap.add_argument("product", help="the word after mixo, written as it should read, e.g. Dental")
    ap.add_argument("out", help="the SVG file to write")
    ap.add_argument("--fonts", help="folder holding the two Atkinson Hyperlegible Next variable fonts")
    a = ap.parse_args()

    roman, italic = load(ROMAN, a.fonts), load(ITALIC, a.fonts)
    scale = X_HEIGHT / roman["OS/2"].sxHeight
    bounds = BoundsPen(roman.getGlyphSet())
    glyph(roman, "m").draw(bounds)
    paths = []
    x = draw(roman, "mixo", LETTERS_AT - bounds.bounds[0] * scale, scale, paths)
    x = draw(italic, a.product, x, scale, paths)
    # An italic's last letter can lean past its own advance; the box must hold the ink, not just the advance.
    last = glyph(italic, a.product[-1])
    ink = BoundsPen(italic.getGlyphSet())
    last.draw(ink)
    width = int(max(x, x - last.width * scale + ink.bounds[2] * scale) + 2)

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "emblem.svg"), encoding="utf-8") as e:
        emblem = [ln.strip() for ln in e if ln.strip().startswith("<path")]
    body = emblem + ['<path d="%s" />' % d for d in paths]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d 186" fill="currentColor" role="img">' % width,
           "  <title>mixo%s</title>" % a.product] + ["  " + p for p in body] + ["</svg>", ""]
    with open(a.out, "w", encoding="utf-8", newline="\n") as out:
        out.write("\n".join(svg))
    print("%s: viewBox 0 0 %d 186, %d letters" % (a.out, width, len(paths)))


if __name__ == "__main__":
    main()
