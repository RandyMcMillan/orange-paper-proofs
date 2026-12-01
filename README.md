# orange-paper-proofs

Automated extraction of every formal mathematical statement (Theorems, Lemmas, Corollaries, Propositions) and its proof from [The Orange Paper](https://thebitcoincommons.org/protocol.html) — the Bitcoin protocol consensus spec maintained at [`BTCDecoded/blvm-spec`](https://github.com/BTCDecoded/blvm-spec) (`PROTOCOL.md`).

## What it does

A scheduled [GitHub Actions workflow](.github/workflows/extract.yml) runs `extract_proofs.py` daily (06:00 UTC) and on manual dispatch:

1. Fetches the latest `PROTOCOL.md` from `BTCDecoded/blvm-spec@main`.
2. Parses out all formal statements with their proofs (multi-paragraph and induction proofs included).
3. Regenerates [`bitcoin-consensus-mathematical-proofs.md`](bitcoin-consensus-mathematical-proofs.md) and commits it if the spec changed.

## Usage

```sh
# fetch the spec from GitHub and extract
python3 extract_proofs.py

# or from a local copy
python3 extract_proofs.py --source PROTOCOL.md --output out.md
```

No dependencies beyond the Python 3 standard library.

## Output

`bitcoin-consensus-mathematical-proofs.md` contains all extracted statements verbatim, grouped by spec section, with an index noting which statements carry explicit proofs in the source.
