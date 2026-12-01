# Discrete Math Formulas (F_* Registry) — The Orange Paper

All `F_*` formula blocks extracted verbatim from [`BTCDecoded/blvm-spec`](https://github.com/BTCDecoded/blvm-spec): `PROTOCOL.md` (**125 behavioral formulas**, grouped by spec section) plus the [`VERIFIED_FORMULAS.md`](https://github.com/BTCDecoded/blvm-spec/blob/main/VERIFIED_FORMULAS.md) sidecar (type-level tautologies kept out of the paper proper).

These are the discrete-math obligations that `blvm-spec-lock` verifies against the Rust implementation (Z3) and that the [`lean/`](lean/) model proves as theorems.

## Index of Formulas

- **F_NoDuplicateInputs** (5. State Transition Functions › 5.1 Transaction Validation) — `result == 0`
- **F_InputSumWithinMaxMoney** (5. State Transition Functions › 5.1 Transaction Validation) — `result == 0`
- **F_FindAndDelete** (5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation) — `\text{FindAndDelete}(script, \text{SerializePush}(sig)) == \text{RemoveSignatureOccurrences}(script, sig)`
- **F_SighashBase** (5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation) — `\forall byte: \text{SighashBase}(byte) = byte \% 32`
- **F_CheckMultisigCountsPubkeys** (5. State Transition Functions › 5.2 Script Execution) — `result == 0`
- **F_FalseResultEmpty** (5. State Transition Functions › 5.2 Script Execution) — `result == 0`
- **F_SigopCountPushOpcode** (5.2 Script Execution › 5.2.2 Signature Operation Counting) — `(op \leq 96) == result`
- **F_MinimalIfEmptyTrue** (5.2 Script Execution › 5.2.4 Conditional Opcode Execution) — `result == true`
- **F_MinimalIfLongFalse** (5.2 Script Execution › 5.2.4 Conditional Opcode Execution) — `result == false`
- **F_HeaderTimestampAfterMtp** (5.3 Block Validation › 5.3.1 Header Validation) — `(timestamp > mtp) == result`
- **F_HeaderVersionFloor** (5.3 Block Validation › 5.3.1 Header Validation) — `result = 1`
- **F_HeaderBitsFloor** (5.3 Block Validation › 5.3.1 Header Validation) — `result = 0`
- **F_BIP30DuplicateRejected** (5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate Coinbase Prevention) — `result == 0`
- **F_Bip30RepeatRetiresPriorOutputs** (5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate Coinbase Prevention) — `result == 0`

See the full registry in the document body below.
