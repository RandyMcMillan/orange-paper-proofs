#!/usr/bin/env python3
"""Extract all formal mathematical statements (Theorems, Lemmas, Corollaries,
Propositions) and their proofs from the Orange Paper Bitcoin protocol spec
(BTCDecoded/blvm-spec, PROTOCOL.md) into a single markdown document.

Usage:
    python3 extract_proofs.py [--source PROTOCOL.md] [--output out.md]

With no --source, the spec is fetched from GitHub (raw first, API fallback).
"""

import argparse
import re
import sys
import urllib.request

SPEC_RAW = "https://raw.githubusercontent.com/BTCDecoded/blvm-spec/main/PROTOCOL.md"
SPEC_API = "https://api.github.com/repos/BTCDecoded/blvm-spec/contents/PROTOCOL.md"
SOURCE_PAGE = "https://thebitcoincommons.org/protocol.html"
SOURCE_REPO = "https://github.com/BTCDecoded/blvm-spec/blob/main/PROTOCOL.md"

START = re.compile(r"^\*\*(Theorem|Lemma|Corollary|Proposition)\s")
FORMULA = re.compile(r"^\*\*Formula\*\*")
PROOF_LINE = re.compile(r"^\*?\*?Proof\*?\*?:")
ALLOWED_BOLD = re.compile(r"^\*\*(Formula|Base case|Inductive step|Inductive hypothesis|Case\b)")


def fetch_spec():
    for url, headers in (
        (SPEC_RAW, {}),
        (SPEC_API, {"Accept": "application/vnd.github.raw"}),
    ):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read().decode("utf-8")
            if data.strip():
                return data
        except Exception as e:
            print(f"fetch failed ({url}): {e}", file=sys.stderr)
    sys.exit("error: could not fetch PROTOCOL.md from any source")


def heading_level(line):
    m = re.match(r"^(#{1,6})\s+(.*)", line)
    return (len(m.group(1)), m.group(2).strip()) if m else None


def terminates(line):
    """True if `line` ends a theorem/proof block."""
    if heading_level(line) or START.match(line):
        return True
    if re.match(r"^>\s", line):
        return True
    if line.startswith("**Remark"):
        return True
    m = re.match(r"^\*\*([^*]{1,60})\*\*", line)
    if m and not (ALLOWED_BOLD.match(line) or PROOF_LINE.match(line)):
        after = line[m.end():].strip()
        # A bold line terminates the block only when it is a label:
        # standalone ("**Properties**") or a definition ("**X**: ...",
        # "**X** (note): ..."). Bold followed by prose ("**F_A**, **F_B** ...")
        # is a sentence continuation inside the proof.
        if after == "" or re.match(r"^(\(.*\))?\s*:", after):
            return True
    return False


def extract(lines):
    blocks = []
    section_stack = {}
    cur = None

    def close():
        nonlocal cur
        if cur is not None:
            while cur["content"] and cur["content"][-1].strip() == "":
                cur["content"].pop()
            blocks.append(cur)
            cur = None

    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        h = heading_level(line)
        if h:
            close()
            lvl, title = h
            for k in list(section_stack):
                if k >= lvl:
                    del section_stack[k]
            section_stack[lvl] = title
            i += 1
            continue
        if START.match(line):
            close()
            cur = {
                "sections": [section_stack[k] for k in sorted(section_stack) if k >= 2],
                "content": [line],
            }
            i += 1
            while i < n and not terminates(lines[i]):
                cur["content"].append(lines[i])
                i += 1
            # Interleaved layout: a definition may sit between the statement
            # and its proof (e.g. Theorem 8.1). If we stopped at a bold label
            # and a *Proof* follows before the next statement, resume capture.
            if not any(PROOF_LINE.match(l) for l in cur["content"]):
                j = i
                while j < n and not (START.match(lines[j]) or heading_level(lines[j])):
                    if PROOF_LINE.match(lines[j]):
                        while i < j:
                            cur["content"].append(lines[i])
                            i += 1
                        while i < n and not terminates(lines[i]):
                            cur["content"].append(lines[i])
                            i += 1
                        break
                    j += 1
            close()
            continue
        i += 1
    return blocks


def render(blocks):
    out = [
        "# Mathematical Proofs — The Orange Paper (Bitcoin Protocol Specification)",
        "",
        f"Extracted from [thebitcoincommons.org/protocol.html]({SOURCE_PAGE}), "
        f"rendered live from [`BTCDecoded/blvm-spec` · `PROTOCOL.md`]({SOURCE_REPO}).",
        "",
        f"**{len(blocks)} formal statements** extracted "
        f"({sum(any(PROOF_LINE.match(l) for l in b['content']) for b in blocks)} with explicit proofs, "
        f"{sum(any('$$' in l for l in b['content']) for b in blocks)} with display math). "
        "Statements and proofs are reproduced verbatim, grouped by spec section.",
        "",
        "## Index of Statements",
        "",
    ]
    for b in blocks:
        head = b["content"][0].replace("\n", " ")
        m = re.match(r"^\*\*((?:Theorem|Lemma|Corollary|Proposition)[^*]*)\*\*\s*:?\s*(.*)", head)
        label = m.group(1) if m else head[:40]
        rest = (m.group(2) if m else "").strip()
        if len(rest) > 80:
            rest = rest[: rest.rfind(" ", 0, 80)].rstrip(" ,;:") + " …"
        secs = b["sections"]
        sec = " › ".join(secs[-2:]) if len(secs) >= 2 else secs[0]
        flag = "" if any(PROOF_LINE.match(l) for l in b["content"]) else " — *(no explicit proof in source)*"
        out.append(f"- **{label}** ({sec}){flag} — {rest}")
    out += ["", "---", ""]
    cur_group = None
    for b in blocks:
        g = b["sections"][0]
        if g != cur_group:
            cur_group = g
            out += [f"## {g}", ""]
        if len(b["sections"]) > 1:
            out += [f"*{' › '.join(b['sections'][1:])}*", ""]
        out += b["content"] + ["", "---", ""]
    text = "\n".join(out)
    return re.sub(r"\n---\n\n(?=## )", "\n", text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", help="local PROTOCOL.md (default: fetch from GitHub)")
    ap.add_argument("--output", default="bitcoin-consensus-mathematical-proofs.md")
    args = ap.parse_args()

    text = open(args.source, encoding="utf-8").read() if args.source else fetch_spec()
    blocks = extract(text.split("\n"))
    result = render(blocks)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(result)
    print(f"wrote {args.output}: {len(blocks)} statements, {len(result)} chars")


if __name__ == "__main__":
    main()
