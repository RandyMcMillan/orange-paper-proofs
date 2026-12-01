# orange-paper-proofs

Automated extraction of every formal mathematical statement (Theorems, Lemmas, Corollaries, Propositions), every discrete-math formula (`F_*` registry), and a machine-verified Lean model of the spec-lock obligations from [The Orange Paper](https://thebitcoincommons.org/protocol.html) — the Bitcoin protocol consensus spec maintained at [`BTCDecoded/blvm-spec`](https://github.com/BTCDecoded/blvm-spec) (`PROTOCOL.md`, `VERIFIED_FORMULAS.md`).

## What it does

A scheduled [GitHub Actions workflow](.github/workflows/extract.yml) runs daily (06:00 UTC), on manual dispatch, and on pushes to `master`:

1. Fetches the latest `PROTOCOL.md` and `VERIFIED_FORMULAS.md` from `BTCDecoded/blvm-spec@main`.
2. `extract_proofs.py` regenerates [`bitcoin-consensus-mathematical-proofs.md`](bitcoin-consensus-mathematical-proofs.md) — all formal statements with their proofs, verbatim.
3. `extract_formulas.py` regenerates [`FORMULAS.md`](FORMULAS.md) and its `formula-images/` assets — the `F_*` formula registry (125 behavioral formulas grouped by spec section, index, plus the type-level tautology sidecar appendix).
4. If either document or its generated images changed, the workflow commits and pushes the refresh.
5. A `lean` job builds the [`lean/`](lean/) spec-lock model (`lake build`, toolchain `leanprover/lean4:v4.22.0`) and gates it: any `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, or `noncomputable` fails the build.

The `lean/` model is hand-curated (spec sentences locked via `@[spec_lock "<file>#<anchor>"]` attributes); it cannot be machine-extracted, but CI verifies it builds cleanly on every relevant change.

## Usage

```sh
# install the local equation renderer (Node.js 22+)
npm ci

# fetch the spec from GitHub and extract everything
python3 extract_proofs.py
python3 extract_formulas.py

# or from local copies
python3 extract_proofs.py --source PROTOCOL.md --output out.md
python3 extract_formulas.py --source PROTOCOL.md --sidecar VERIFIED_FORMULAS.md --output FORMULAS.md

# use relative image links for an offline copy
python3 extract_formulas.py --image-base-url formula-images --output offline/FORMULAS.md
```

The proof extractor needs only Python 3. Formula extraction additionally needs
Node.js 22+ and the pinned npm dependencies. MathJax and Sharp render equations
locally as PNG images; no external equation-rendering service is used.

Run the formatting regressions with `python3 -m unittest -v test_extract_formulas`.

## GitHub Pages

The [Pages workflow](.github/workflows/pages.yml) publishes `FORMULAS.md` as the
[site home page](https://randymcmillan.github.io/orange-paper-proofs/), with bundled
formula images and light/dark styling. `pages/` holds only the Jekyll configuration
and layout; edit the extractor, not a second copy of the formulas.

Pull requests build and verify the site without deploying. Changes on `master`,
manual dispatches on `master`, and successful extraction runs on `master` deploy
through the `github-pages` environment. In repository **Settings > Pages**, set
the source to **GitHub Actions**.

## Output

- `bitcoin-consensus-mathematical-proofs.md` — all extracted statements verbatim, grouped by spec section, with an index noting which statements carry explicit proofs in the source.
- `FORMULAS.md` — the discrete-math obligations (`F_*` registry) that `blvm-spec-lock` verifies against the Rust implementation (Z3) and that the `lean/` model proves as theorems. Equations use transparent, high-resolution images, including in prose and the appendix. A `<picture>` selects light gray lettering for dark mode; its ordinary `<img>` uses dark gray for light mode and viewers without theme support. Long equations wrap to a phone-friendly width. Compound code predicates use a monospace font with spaced operators such as `&&`, `||`, and `!=`. The remainder in `byte % 32` uses a literal, spaced `%`; surrounding notation keeps its math font. TeX remains available in image alternative text. Each index entry lists its section, formula name, and complete first equation on separate lines, without truncated source previews.
- `formula-images/` — generated, deduplicated equation PNGs. `--output` writes images next to the requested document. Published links use GitHub's raw CDN directly to avoid hundreds of `/raw` redirects; use `--image-base-url formula-images` for relative links and keep the directory beside the document when copying it offline. Forks can supply their own CDN URL. Do not edit the images by hand.
- `lean/SpecLock/` — Lean 4 theorems locking spec sentences (e.g. Theorems 6.2.1–6.2.3, 7.1) with no sorry/axioms.
