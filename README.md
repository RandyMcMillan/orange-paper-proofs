# orange-paper-proofs

Automated extraction of every formal mathematical statement (Theorems, Lemmas, Corollaries, Propositions), every discrete-math formula (`F_*` registry), and a machine-verified Lean model of the spec-lock obligations from [The Orange Paper](https://thebitcoincommons.org/protocol.html) — the Bitcoin protocol consensus spec maintained at [`BTCDecoded/blvm-spec`](https://github.com/BTCDecoded/blvm-spec) (`PROTOCOL.md`, `VERIFIED_FORMULAS.md`).

## What it does

A scheduled [GitHub Actions workflow](.github/workflows/extract.yml) runs daily (06:00 UTC), on manual dispatch, and on pushes to `master`:

1. Fetches the latest `PROTOCOL.md` and `VERIFIED_FORMULAS.md` from `BTCDecoded/blvm-spec@main`.
2. `extract_proofs.py` regenerates [`bitcoin-consensus-mathematical-proofs.md`](bitcoin-consensus-mathematical-proofs.md) — all formal statements with their proofs, verbatim.
3. `extract_formulas.py` regenerates [`FORMULAS.md`](FORMULAS.md) — the `F_*` formula registry (125 behavioral formulas grouped by spec section, index, plus the type-level tautology sidecar appendix).
4. If either output changed, the workflow commits and pushes the refresh.
5. A `lean` job builds the [`lean/`](lean/) spec-lock model (`lake build`, toolchain `leanprover/lean4:v4.22.0`) and gates it: any `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, or `noncomputable` fails the build.

The `lean/` model is hand-curated (spec sentences locked via `@[spec_lock "<file>#<anchor>"]` attributes); it cannot be machine-extracted, but CI verifies it builds cleanly on every relevant change.

## Usage

```sh
# fetch the spec from GitHub and extract everything
python3 extract_proofs.py
python3 extract_formulas.py

# or from local copies
python3 extract_proofs.py --source PROTOCOL.md --output out.md
python3 extract_formulas.py --source PROTOCOL.md --sidecar VERIFIED_FORMULAS.md --output FORMULAS.md
```

No dependencies beyond the Python 3 standard library.

## Output

- `bitcoin-consensus-mathematical-proofs.md` — all extracted statements verbatim, grouped by spec section, with an index noting which statements carry explicit proofs in the source.
- `FORMULAS.md` — the discrete-math obligations (`F_*` registry) that `blvm-spec-lock` verifies against the Rust implementation (Z3) and that the `lean/` model proves as theorems. GitHub renders the full equations as display math. Index previews longer than 70 characters are shown as truncated source; the full equations appear in the corresponding sections below.
- `lean/SpecLock/` — Lean 4 theorems locking spec sentences (e.g. Theorems 6.2.1–6.2.3, 7.1) with no sorry/axioms.
