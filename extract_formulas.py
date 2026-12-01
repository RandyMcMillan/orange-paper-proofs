#!/usr/bin/env python3
"""Extract all F_* formula blocks from the Orange Paper spec (PROTOCOL.md)
plus the VERIFIED_FORMULAS.md sidecar into FORMULAS.md.

Captures the source blocks, then renders their math as local PNG images.
The index comes first, with blocks grouped by spec section. Usage:

    python3 extract_formulas.py --source PROTOCOL.md --sidecar VERIFIED_FORMULAS.md --output FORMULAS.md
"""

import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess
import sys
import urllib.request

SPEC_RAW = "https://raw.githubusercontent.com/BTCDecoded/blvm-spec/main/PROTOCOL.md"
SPEC_API = "https://api.github.com/repos/BTCDecoded/blvm-spec/contents/PROTOCOL.md"
SIDECAR_RAW = "https://raw.githubusercontent.com/BTCDecoded/blvm-spec/main/VERIFIED_FORMULAS.md"
SIDECAR_API = "https://api.github.com/repos/BTCDecoded/blvm-spec/contents/VERIFIED_FORMULAS.md"
IMAGE_BASE = "https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images"

FORMULA_START = re.compile(r"^\*\*Formula\*\*\s*\(\*\*([^*]+)\*\*\)")
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
DISPLAY_MATH = re.compile(r"^\$\$(.+)\$\$[ \t]*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_TOKEN = re.compile(
    r"(?P<ticks>`+).*?(?P=ticks)"                       # literal code span
    r"|\$`(?P<protected>[^`]+)`\$"                       # protected math
    r"|(?<![\\$])\$(?![\s$])(?P<tex>(?:\\.|[^\\$`])+?)(?<!\s)\$(?!\$)"
)

TITLE = "# Discrete Math Formulas (F_* Registry) — The Orange Paper"

FOOTER = """---

## About this registry

All `F_*` formula blocks extracted from [`BTCDecoded/blvm-spec`](https://github.com/BTCDecoded/blvm-spec): `PROTOCOL.md` (**{count} behavioral formulas**, grouped by spec section) plus the [`VERIFIED_FORMULAS.md`](https://github.com/BTCDecoded/blvm-spec/blob/main/VERIFIED_FORMULAS.md) sidecar (type-level tautologies kept out of the paper proper).

These are the discrete-math obligations that `blvm-spec-lock` verifies against the Rust implementation (Z3) and that the [`lean/`](lean/) model proves as theorems.

Equations are generated images so they also display in Markdown viewers without math support, including GitHub Mobile. Their TeX source is retained in each image's alternative text."""


class FormulaImages:
    def __init__(self, image_base_url="formula-images"):
        self.equations = {}
        self.image_base_url = image_base_url.rstrip("/")

    def __call__(self, tex, display):
        typeset = typeset_tex(tex)
        key = [tex, display]
        if typeset != tex:
            key.append(typeset)
        identifier = hashlib.sha256(
            json.dumps(key).encode("utf-8")).hexdigest()
        self.equations[identifier] = {
            "id": identifier, "tex": typeset, "alt": tex, "display": display,
        }
        return f"@@FORMULA:{identifier}@@"

    def write(self, markdown, output):
        directory = Path(output).parent / "formula-images"
        result = subprocess.run(
            ["node", str(Path(__file__).with_name("render_formula_images.mjs")),
             str(directory)],
            input=json.dumps(list(self.equations.values())),
            text=True, stdout=subprocess.PIPE, check=True,
        )
        sizes = json.loads(result.stdout)
        assets = set()
        for identifier, equation in self.equations.items():
            width, height = sizes[identifier]["width"], sizes[identifier]["height"]
            base = html.escape(f"{self.image_base_url}/{identifier}", quote=True)
            image = (f'<picture><source media="(prefers-color-scheme: dark)" '
                     f'srcset="{base}-dark.png"><img src="{base}-light.png" '
                     f'alt="{html.escape(equation["alt"], quote=True)}" '
                     f'width="{width}" height="{height}" align="middle"></picture>')
            markdown = markdown.replace(f"@@FORMULA:{identifier}@@", image)
            assets.update((f"{identifier}-light.png", f"{identifier}-dark.png"))
        # Also prune legacy single-image assets, but leave unrelated PNGs alone.
        for file in directory.glob("*.png"):
            if re.fullmatch(r"[0-9a-f]{64}(?:-light|-dark)?\.png", file.name) and file.name not in assets:
                file.unlink()
        return markdown


def fetch(urls):
    for url in urls:
        try:
            req = urllib.request.Request(url, headers={
                "Accept": "application/vnd.github.raw",
                "User-Agent": "orange-paper-proofs-extractor",
            })
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8")
        except Exception:
            continue
    sys.exit(f"error: could not fetch any of {urls}")


def terminates(line):
    if HEADING.match(line):
        return True
    if FORMULA_START.match(line):
        return True
    if line.startswith("> "):
        return True
    if line.startswith("```"):
        return True
    if re.match(r"^\*\*([^*]{1,60})\*\*", line):
        return True
    return False


def first_display_math(block_lines):
    for line in block_lines:
        m = DISPLAY_MATH.fullmatch(line)
        if m:
            return m.group(1)
    return ""


def extract(text):
    lines = text.split("\n")
    headings = {}  # level -> title
    entries = []   # (name, index_path, italic_path, group, block_text)
    current = None

    def close():
        nonlocal current
        if current is not None:
            block = "\n".join(current["lines"]).rstrip()
            entries.append((current["name"], current["index_path"],
                            current["italic_path"], current["group"], block))
            current = None

    for line in lines:
        h = HEADING.match(line)
        if h:
            close()
            level = len(h.group(1))
            headings[level] = h.group(2)
            for lv in list(headings):
                if lv > level:
                    del headings[lv]
            continue
        m = FORMULA_START.match(line)
        if m:
            close()
            levels = sorted(headings)
            index_path = " › ".join(headings[lv] for lv in levels[-2:])
            deep = [headings[lv] for lv in levels if lv >= 3]
            italic_path = " › ".join(deep) if deep else index_path
            group = headings.get(2) or (headings[levels[0]] if levels else "")
            current = {"name": m.group(1), "index_path": index_path,
                       "italic_path": italic_path, "group": group,
                       "lines": [line]}
            continue
        if current is not None:
            if terminates(line):
                close()
            else:
                current["lines"].append(line)
    close()
    return entries


def display_tex(tex):
    # The spec also uses Rust-style predicates: && is not TeX alignment,
    # and bare snake_case words are identifiers, not one-letter subscripts.
    tex = re.sub(r"(?<!\\)&&", r"\\&\\&", tex)
    return re.sub(r"(?<![\\\w])[a-zA-Z][a-zA-Z0-9]+(?:_[a-zA-Z][a-zA-Z0-9]+)+\b",
                  lambda m: m[0].replace("_", r"\_"), tex)


def typeset_tex(tex):
    # Keep compound code predicates literal, but let MathJax wrap at spaces.
    code = tex.replace(r"\&", "&").replace(r"\_", "_")
    if (re.search(r"[\w)] *(?:&&|\|\|) *[!(\w]", code)
            and re.fullmatch(r"(?:\\[&_]|[a-zA-Z0-9(), <>=!&|+*/-])+", tex)):
        code = re.sub(r" *(&&|\|\||[!=<>]=|[<>]) *", r" \1 ", code)
        # A short comparison such as "last != 128" belongs on one line.
        code = re.sub(r" ([!=<>]=|[<>]) (?=\d+\b)", r"~\1~", code)
        return r"\texttt{" + code.replace("&", r"\&").replace("_", r"\_") + "}"

    # An infix remainder on its own or on the RHS is not a percentage suffix.
    lhs, equals, rhs = tex.rpartition("=")
    if re.fullmatch(r"\s*\w+\s+\\%\s+\w+\s*", rhs):
        return lhs + equals + rhs.replace(r"\%", r"\mathbin{\texttt{\%}}")
    return tex


def format_math(markdown, image):
    out = []
    fence = None
    lines = markdown.split("\n")
    for i, line in enumerate(lines):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
        elif m := DISPLAY_MATH.fullmatch(line):
            if out and out[-1].strip():
                out.append("")
            out.append(image(display_tex(m[1]), True))
            if i + 1 < len(lines) and lines[i + 1].strip():
                out.append("")
            continue
        else:
            line = INLINE_TOKEN.sub(
                lambda m: image(m["tex"] or m["protected"], False)
                if m["tex"] or m["protected"] else m[0], line)
        out.append(line)
    return "\n".join(out)


def index_line(name, path, block, image):
    # Section, name and equation each get their own line. Italicising the
    # section also stops paths such as "5. State ..." from parsing as a list.
    lines = [f"- *{path}*", f"  **{name}**"]
    math = first_display_math(block.split("\n"))
    if math:
        lines.append("  " + image(display_tex(math), False))
    return "<br>\n".join(lines)


def render(entries, sidecar_text, image):
    out = [TITLE]
    out.append("## Index of Formulas\n\n" + "\n".join(
        index_line(name, path, block, image) for name, path, _, _, block in entries))

    blocks = []
    prev_group = None
    for name, path, italic, group, block in entries:
        body = f"*{italic}*\n\n{format_math(block, image)}"
        if group != prev_group:
            blocks.append(f"## {group}")
        blocks.append(body)
        prev_group = group
    joined = []
    for i, part in enumerate(blocks):
        if i == 0:
            joined.append(part)
        elif part.startswith("## ") or blocks[i - 1].startswith("## "):
            joined.append("\n\n" + part)
        else:
            joined.append("\n\n---\n\n" + part)
    out.append("".join(joined))

    sidecar_lines = sidecar_text.split("\n")
    if sidecar_lines and sidecar_lines[0].startswith("#"):
        sidecar_body = "\n".join(sidecar_lines[1:]).lstrip("\n")
    else:
        sidecar_body = sidecar_text.strip("\n")
    out.append("---\n\n## Appendix: VERIFIED_FORMULAS.md (type-level tautology sidecar)\n\n" + format_math(sidecar_body.rstrip("\n"), image))
    out.append(FOOTER.format(count=len(entries)))

    return "\n\n".join(part.rstrip("\n") for part in out) + "\n\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", help="path to PROTOCOL.md (fetches upstream if omitted)")
    ap.add_argument("--sidecar", help="path to VERIFIED_FORMULAS.md (fetches upstream if omitted)")
    ap.add_argument("--output", default="FORMULAS.md")
    ap.add_argument("--image-base-url", default=IMAGE_BASE,
                    help="image URL prefix (default: GitHub raw CDN; use formula-images for offline copies)")
    args = ap.parse_args()

    source = open(args.source).read() if args.source else fetch([SPEC_RAW, SPEC_API])
    sidecar = open(args.sidecar).read() if args.sidecar else fetch([SIDECAR_RAW, SIDECAR_API])

    entries = extract(source)
    images = FormulaImages(args.image_base_url)
    doc = images.write(render(entries, sidecar, images), args.output)
    with open(args.output, "w") as f:
        f.write(doc)
    print(f"extracted {len(entries)} formulas -> {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
