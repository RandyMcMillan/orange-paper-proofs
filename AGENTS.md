# AGENTS.md — orange-paper-proofs

Guidance for agents and contributors working in this repo.

## Repository layout

- `extract_proofs.py` — extracts every formal statement (Theorem/Lemma/Corollary/Proposition) + proof from `BTCDecoded/blvm-spec` `PROTOCOL.md` into `bitcoin-consensus-mathematical-proofs.md`.
- `extract_formulas.py` — extracts the `F_*` formula registry (125 behavioral formulas, grouped by spec section, with index) plus the `VERIFIED_FORMULAS.md` sidecar appendix into `FORMULAS.md`.
- `render_formula_images.mjs` — renders extracted TeX locally with MathJax and Sharp into generated `formula-images/` PNGs.
- `lean/SpecLock/` — hand-curated Lean 4 spec-lock model. Not machine-extractable; CI verifies it builds.
- `.github/workflows/extract.yml` — the CI workflow.
- `.github/workflows/pages.yml` — builds `FORMULAS.md` as the Pages home page; `pages/` contains only its layout and configuration. PRs build without deploying.

## Regenerating outputs (automation rules)

- Both markdown outputs and `formula-images/` are **generated files**. Never hand-edit them; change the extractors or renderer instead.
- Regenerate with:
  ```sh
  npm ci
  python3 extract_proofs.py --source PROTOCOL.md --output bitcoin-consensus-mathematical-proofs.md
  python3 extract_formulas.py --source PROTOCOL.md --sidecar VERIFIED_FORMULAS.md --output FORMULAS.md
  ```
  Omit `--source`/`--sidecar` to fetch upstream `BTCDecoded/blvm-spec@main` automatically.
- **Byte-parity rule:** before committing, diff regenerated output against the committed file — it must be byte-identical for an unchanged upstream spec. If a diff appears, either upstream changed (commit the refresh) or you changed the extractor (fix the extractor until output matches the established format).
- Extraction conventions you must preserve when editing the extractors:
  - Formula blocks start at `**Formula** (**F_*...**)` and terminate on: any heading, the next Formula block, blockquote (`> `), code fences, or any anchored bold line `**...**` (≤60 chars). `---` lines do NOT terminate.
  - Index path = last two levels of the full heading stack (including the level-1 document title). Italic path = heading levels ≥ 3 (falls back to the index path).
  - Blocks are grouped under the spec's level-2 headings; the `## {heading}` line is emitted only when the level-2 heading changes, otherwise blocks are separated by `---`.
  - Each index entry spans three `<br>`-separated lines: the italic index path, the bold `F_*` name, then the equation image. The italics also keep a path such as `5. State …` from parsing as an ordered list.
  - Index math is the complete first `$$...$$` line, rendered as an image. Do not truncate TeX or fall back to source text for long equations; the image renderer wraps them to a phone-friendly width.
  - Render equations in the registry, prose, and appendix as transparent PNG pairs with identical dimensions and glyph masks: `-dark.png` for dark mode and `-light.png` for the `<img>` fallback. Use `<picture>` for theme selection, not GitHub-specific math markup (GitHub Mobile displays that markup literally). Preserve TeX in image alternative text and literal code examples unchanged.
  - Image filenames hash TeX and display mode, including any differing typesetting TeX so restyled images get fresh URLs without changing their alternative text. Regenerate and commit the assets with the document; prune only obsolete generated image filenames. The renderer must reject invalid TeX and equations exceeding its 300px layout, not silently emit errors or clipped images.
  - Published image links use the raw GitHub CDN, avoiding `/raw` redirect failures for hundreds of image loads. Use `--image-base-url formula-images` for relative links in offline copies.

## Curating the lean/ spec-lock model

The `lean/` model is hand-curated: nothing generates it, and CI cannot check semantic drift — only that it builds.

### How to add a new spec-lock theorem

1. Find the sentence in `PROTOCOL.md` and its anchor (heading path, e.g. §6.2).
2. Create or extend the matching `lean/SpecLock/<Topic>.lean`. Name the theorem after the spec statement, e.g. `theorem issuedSupplyBelowCap`.
3. State it as a closed Lean proposition over the model types.
4. Prove it with decision procedures where possible — `by decide`, `by omega`, `by simp` — matching existing style (`Supply.lean` locks Theorems 6.2.1–6.2.3 via `issued_supply_value := by decide`; `Chain.lean` locks Theorem 7.1 via `clampTime`).
5. Tag it with `@[spec_lock "<file>#<anchor>"]` tying the theorem to its spec location.
6. Verify locally: `cd lean && lake build` must pass with zero errors and zero `sorry` warnings.

### Hard rules

- Never commit `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, or `noncomputable` — the CI grep gate fails the build on any of them.
- Toolchain is pinned by `lean/lean-toolchain` (`leanprover/lean4:v4.22.0`). Don't bump it casually; bumping requires the CI `lean` job to still pass.
- If upstream `PROTOCOL.md` changes a locked sentence, update the theorem and its `@[spec_lock]` anchor together. CI catches build breaks, not semantic drift — review locked sentences against the spec when refreshing extractions.

## CI

`extract.yml` runs daily 06:00 UTC, on dispatch, and on pushes to `master` touching the extractors, `lean/`, or the workflow:

1. Fetches `PROTOCOL.md` + `VERIFIED_FORMULAS.md` from upstream.
2. Installs the pinned npm renderer, checks formula formatting, and regenerates both markdown outputs and equation images; commits changed outputs together.
3. `lean` job: installs elan, `lake build`, and gates against `sorry|admit|native_decide|axiom|opaque|noncomputable`.
