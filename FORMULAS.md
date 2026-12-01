# Discrete Math Formulas (F_* Registry) — The Orange Paper

All `F_*` formula blocks extracted from [`BTCDecoded/blvm-spec`](https://github.com/BTCDecoded/blvm-spec): `PROTOCOL.md` (**125 behavioral formulas**, grouped by spec section) plus the [`VERIFIED_FORMULAS.md`](https://github.com/BTCDecoded/blvm-spec/blob/main/VERIFIED_FORMULAS.md) sidecar (type-level tautologies kept out of the paper proper).

These are the discrete-math obligations that `blvm-spec-lock` verifies against the Rust implementation (Z3) and that the [`lean/`](lean/) model proves as theorems.

## Index of Formulas

- **F_NoDuplicateInputs** (5. State Transition Functions › 5.1 Transaction Validation) — $`result == 0`$
- **F_InputSumWithinMaxMoney** (5. State Transition Functions › 5.1 Transaction Validation) — $`result == 0`$
- **F_FindAndDelete** (5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation) — `\text{FindAndDelete}(script, \text{SerializePush}(sig)) == \text{Remov …`
- **F_SighashBase** (5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation) — $`\forall byte: \text{SighashBase}(byte) = byte \% 32`$
- **F_CheckMultisigCountsPubkeys** (5. State Transition Functions › 5.2 Script Execution) — $`result == 0`$
- **F_FalseResultEmpty** (5. State Transition Functions › 5.2 Script Execution) — $`result == 0`$
- **F_SigopCountPushOpcode** (5.2 Script Execution › 5.2.2 Signature Operation Counting) — $`(op \leq 96) == result`$
- **F_MinimalIfEmptyTrue** (5.2 Script Execution › 5.2.4 Conditional Opcode Execution) — $`result == true`$
- **F_MinimalIfLongFalse** (5.2 Script Execution › 5.2.4 Conditional Opcode Execution) — $`result == false`$
- **F_HeaderTimestampAfterMtp** (5.3 Block Validation › 5.3.1 Header Validation) — $`(timestamp > mtp) == result`$
- **F_HeaderVersionFloor** (5.3 Block Validation › 5.3.1 Header Validation) — $`result = 1`$
- **F_HeaderBitsFloor** (5.3 Block Validation › 5.3.1 Header Validation) — $`result = 0`$
- **F_BIP30DuplicateRejected** (5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate Coinbase Prevention) — $`result == 0`$
- **F_Bip30RepeatRetiresPriorOutputs** (5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate Coinbase Prevention) — $`result == 0`$
- **F_BIP34PreActivationPass** (5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase) — $`result == 1`$
- **F_BIP34SmallHeightOpcode** (5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase) — $`result == 80 + height`$
- **F_BIP34HeightZero** (5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase) — $`result == 0`$
- **F_BIP34HeightSeventeen** (5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase) — $`result == 1`$
- **F_BIP66ActivationBelow** (5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation) — $`result == 1`$
- **F_BIP66ActivationAt** (5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation) — $`result == strict\_der`$
- **F_StrictDERSoundness** (5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation) — $`result == 0`$
- **F_NonDerAbortsScript** (5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation) — $`result == 0`$
- **F_BIP90PreActivationPass** (5.4 BIP Validation Rules › 5.4.4 BIP90: Block Version Enforcement) — $`result == 1`$
- **F_BIP147PreActivationPass** (5.4 BIP Validation Rules › 5.4.5 BIP147: NULLDUMMY Enforcement) — $`result == 1`$
- **F_CtvTestnet4Inactive** (5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)) — $`(height >= 0) == result`$
- **F_BIP65Passes** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == true`$
- **F_BIP65PassesTimestamp** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == true`$
- **F_BIP65PassesZeroZero** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == true`$
- **F_BIP65RejectsTypeMismatch** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == false`$
- **F_BIP65RejectsTypeMismatchReverse** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == false`$
- **F_BIP65RejectsValueTooLow** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == false`$
- **F_BIP65RejectsTimestampValueTooLow** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == false`$
- **F_DecodeLocktimeNegativeZero** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == 0`$
- **F_DecodeLocktimeNegativeOne** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == -1`$
- **F_CltvRejectsNegative** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == false`$
- **F_CltvRejectsAboveU32** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — $`result == false`$
- **F_CSFSZeroPubkeyInvalid** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — $`result == false`$
- **F_CSFSUnknownPubkeyValid** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — $`result == true`$
- **F_CSFSEmptySigValid** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — $`result == true`$
- **F_CsfsTestnet4Inactive** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — $`(height >= 0) == result`$
- **F_Bip54SignalBit** (5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup) — $`result == 15`$
- **F_Bip54StartTimeZero** (5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup) — $`result == 0`$
- **F_BIP54ActivationThreshold** (5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup) — $`result == \text{true}`$
- **F_Bip54CoinbaseLocktime** (5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup) — $`result == height - 1`$
- **F_Bip54CoinbaseSequence** (5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup) — $`(sequence != 4294967295) == result`$
- **F_SequenceLockTimeMask** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result <= 65535`$
- **F_SequenceTypeTimeWhenBit22Set** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == true`$
- **F_SequenceTypeHeightWhenBit22Clear** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == false`$
- **F_SequenceDisabledWhenBit31Set** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == true`$
- **F_SequenceEnabledWhenBit31Clear** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == false`$
- **F_EvalSeqLocksDisabled** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == true`$
- **F_EvalSeqLocksHeightNotMet** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result = 0`$
- **F_EvalSeqLocksHeightMet** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == true`$
- **F_EvalSeqLocksTimeNotMet** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result = 0`$
- **F_EvalSeqLocksTimeMet** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == true`$
- **F_EvalSeqLocksBothMet** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == true`$
- **F_SequenceTimeEncoding** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result \leq 33553920`$
- **F_SequenceLockHeightAdd** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result \geq -1`$
- **F_MtpIndex** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == t1`$
- **F_MtpIndexN4** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == t2`$
- **F_MtpIndexN11** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == t5`$
- **F_CsvVersionBelowTwoFails** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == false`$
- **F_RelativeLockUnsignedVersion** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == (version \geq 2)`$
- **F_CsvDisableBitSkipsVersion** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — $`result == true`$
- **F_SubsidyZeroAfter64** (6. Economic Model › 6.1 Block Subsidy) — $`\text{result} = 0`$
- **F_SubsidyZeroAfter33** (6. Economic Model › 6.1 Block Subsidy) — $`\text{result} = 0`$
- **F_SubsidyPiecewise** (6. Economic Model › 6.1 Block Subsidy) — $`result \geq 0 \land result \leq INITIAL\_SUBSIDY`$
- **F_SubsidyFloorHalf** (6. Economic Model › 6.1 Block Subsidy) — $`\text{result} = 0`$
- **F_TotalSupplyNonNeg** (6. Economic Model › 6.2 Total Supply) — $`result \geq 0`$
- **F_TotalSupplyMonoStep** (6. Economic Model › 6.2 Total Supply) — $`result \geq supply`$
- **F_TotalSupplyBound** (6. Economic Model › 6.2 Total Supply) — $`result \leq \text{MAX\_MONEY}`$
- **F_TotalSupplyExact** (6. Economic Model › 6.2 Total Supply) — $`result == 2099999997690000`$
- **F_IssuedSupplyBelowCap** (6. Economic Model › 6.2 Total Supply) — $`result \leq MAX\_MONEY`$
- **F_FeeNonNeg** (6. Economic Model › 6.5 Fee Market) — $`result \geq 0`$
- **F_ExpandTargetDomain** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`\text{requires}(bits > 0)`$
- **F_ExpandTargetZeroMantissa** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result = 0`$
- **F_ExpandTargetNonZeroMantissa** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result \neq 0`$
- **F_ExpandTargetExponent** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result \leq 255`$
- **F_RetargetIntervalCount** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result == 2015`$
- **F_NextWorkClamped** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result > 0 \land result \leq 486604799`$
- **F_Bip94BitsFromFirst** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result == first\_bits`$
- **F_Bip94BitsFromLast** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result == last\_bits`$
- **F_Bip94Timewarp** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`(timestamp + 600 >= parent\_time) == result`$
- **F_Bip94TimewarpOffBoundary** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result == true`$
- **F_OffBoundaryParentBits** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`result == parent\_bits`$
- **F_HeaderBitsMatchRequired** (7. Proof of Work › 7.1 Difficulty Adjustment) — $`(header\_bits == required\_bits) == result`$
- **F_ProofNegativeCompactRejected** (7. Proof of Work › 7.2 Block Validation) — $`result == false`$
- **F_ProofEqualHashAccepted** (7. Proof of Work › 7.2 Block Validation) — $`result == true`$
- **F_MerkleMutationRejected** (8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot) — $`result == 0`$
- **F_WeightEquiv** (11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations) — $`result == 4 * base + wit`$
- **F_StrippedSizeCountsScripts** (11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations) — $`result \geq script\_sig + script\_pubkey`$
- **F_WeightToVSizeFloor** (11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations) — $`result \geq weight / 4`$
- **F_WeightToVSizeCeiling** (11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations) — $`result \leq weight / 4 + 1`$
- **F_WitnessEmptyByLength** (11.1 Segregated Witness (SegWit) › 11.1.2 Witness Structure Validation) — $`result == true`$
- **F_WitnessStackNullByLength** (11.1 Segregated Witness (SegWit) › 11.1.2 Witness Structure Validation) — $`(len == 0) == result`$
- **F_WitnessProgramLength20Valid** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — $`result == true`$
- **F_WitnessProgramLength32Valid** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — $`result == true`$
- **F_WitnessProgramLengthInvalid** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — $`result == false`$
- **F_WitnessVersionRejected** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — $`result == false`$
- **F_WitnessVersionAccepted** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — $`result == true`$
- **F_WitnessPayloadByte** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — $`result == (byte * (byte - 128) != 0)`$
- **F_WitnessPayloadEmpty** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — $`result = 0`$
- **F_CastToBoolSummary** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — `result == (len >= 1 && (prefix_nonzero != 0 || (last != 0 && last != 1 …`
- **F_UpgradableProgramShape** (11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction) — `result == (script_sig_len == 0 && witness_flag != 0 && discourage == 0 …`
- **F_WitnessCommitmentShape** (11.1 Segregated Witness (SegWit) › 11.1.5 Witness Commitment Validation) — `result == ((has_commitment == 0 && any_witness == 0) || (has_commitmen …`
- **F_NestedRedeemPushCanonical** (11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)) — $`result == false`$
- **F_P2shUnknownWitnessSucceeds** (11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)) — $`result == true`$
- **F_TaprootActivationMainnet** (11. Advanced Features › 11.2 Taproot) — $`result == 709632`$
- **F_TaprootActivationTestnet** (11. Advanced Features › 11.2 Taproot) — $`result == 2011968`$
- **F_TaprootActivationRegtest** (11. Advanced Features › 11.2 Taproot) — $`result == 0`$
- **F_TaprootOutputScriptLengthInvalid** (11.2 Taproot › 11.2.1 Taproot Script Validation) — $`result == false`$
- **F_TaprootSighashSingleMissingOutput** (11.2 Taproot › 11.2.6 Taproot Signature Hash) — $`result == false`$
- **F_TapscriptSighashSingleMissingOutput** (11.2 Taproot › 11.2.7 Tapscript Signature Hash (BIP 342)) — $`result == false`$
- **F_TapscriptTruncatedPushNotSuccess** (11.2 Taproot › 11.2.8 Tapscript Opcodes and SigOp Counting (BIP 342)) — $`result == false`$
- **F_OutputSumBounded** (13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow) — $`result == 0`$
- **F_FeeArithmeticNonNeg** (13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow) — $`result \geq 0`$
- **F_FeeArithmeticBounded** (13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow) — $`result \leq total\_in`$
- **F_CoinbaseScriptSigMin** (13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement) — $`result \geq 0`$
- **F_CoinbaseScriptSigMax** (13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement) — $`result \geq 0`$
- **F_StackSizeSafe** (13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement) — $`result \geq 0`$
- **F_StackCombinedSafe** (13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement) — $`result \geq 0`$
- **F_StackCombinedFail** (13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement) — $`result \geq 0`$
- **F_LocktimeTypeIsHeight** (13.3 Engineering Invariants › 13.3.5 Integration Proofs) — $`result \geq 0`$
- **F_LocktimeTypeIsTimestamp** (13.3 Engineering Invariants › 13.3.5 Integration Proofs) — $`result \geq 0`$
- **F_SpecLockWitness** (13.3 Engineering Invariants › 13.3.6 Spec-lock Formula Anchor Witness) — $`true`$

## 5. State Transition Functions

*5.1 Transaction Validation*

**Formula** (**F_NoDuplicateInputs**):

```math
result == 0
```

When two inputs share a prevout (txid and vout), CheckTransaction rejects. `result == 0` is that rejection. A match on txid alone is not a duplicate.

- Coinbase scriptSig length: $`result = \text{valid} \land \text{IsCoinbase}(tx) \implies 2 \leq |tx.\text{inputs}[0].\text{scriptSig}| \leq 100`$

---

*5.1 Transaction Validation*

**Formula** (**F_InputSumWithinMaxMoney**):

```math
result == 0
```

Each input value is already in range. The running sum is checked after every addition and must stay in $`[0, M_{\text{max}}]`$. A sum above $`M_{\text{max}}`$ makes CheckTxInputs return $`(\text{invalid}, 0)`$. One input of exactly $`M_{\text{max}}`$ is still in range.

---

*5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*

**Formula** (**F_FindAndDelete**):

```math
\text{FindAndDelete}(script, \text{SerializePush}(sig)) == \text{RemoveExactPush}(script, \text{SerializePush}(sig))
```

$`\text{RemoveExactPush}(script, pattern)`$ removes a push only when that push's encoding equals $`pattern`$. $`\text{SerializePush}(sig)`$ is the minimal push of $`sig`$. A longer push that merely contains $`sig`$ stays. Deleting it would change the legacy sighash.

---

*5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*

**Formula** (**F_SighashBase**):

```math
\forall byte: \text{SighashBase}(byte) = byte \% 32
```

The base type is the low five bits. For a byte, $`byte \bmod 32 = byte \mathbin{\&} 31`$.

---

*5.2 Script Execution*

**Formula** (**F_CheckMultisigCountsPubkeys**):

```math
result == 0
```

When `OP_CHECKMULTISIG` or `OP_CHECKMULTISIGVERIFY` actually runs, outside tapscript, and the pubkey count $`n`$ decodes in $`0..20`$, $`n`$ is added to the opcode count. The opcode itself is already counted. A total above 201 fails the script. A count outside that range is not added. An unexecuted branch does not add $`n`$.

---

*5.2 Script Execution*

**Formula** (**F_FalseResultEmpty**):

```math
result == 0
```

A false result from `OP_EQUAL`, `OP_CHECKSIG`, or `OP_CHECKMULTISIG` is the empty vector. A true result is the single byte `0x01`.

---

*5.2 Script Execution › 5.2.2 Signature Operation Counting*

**Formula** (**F_SigopCountPushOpcode**):

```math
(op \leq 96) == result
```

An opcode is a push for this extraction exactly when it is at most `OP_16` (96). `OP_1NEGATE` and `OP_RESERVED` are pushes. An opcode above that bound makes the predicate false.

---

*5.2 Script Execution › 5.2.4 Conditional Opcode Execution*

**Formula** (**F_MinimalIfEmptyTrue**):

```math
result == true
```

When the byte string is empty ($`|bytes| = 0`$), IsMinimalIfCondition always returns true. An empty stack element is the minimal encoding of false.

---

*5.2 Script Execution › 5.2.4 Conditional Opcode Execution*

**Formula** (**F_MinimalIfLongFalse**):

```math
result == false
```

When the byte string has more than one byte ($`|bytes| > 1`$), IsMinimalIfCondition always returns false. Multi-byte encodings are not minimal for a boolean condition.

---

*5.3 Block Validation › 5.3.1 Header Validation*

**Formula** (**F_HeaderTimestampAfterMtp**):

```math
(timestamp > mtp) == result
```

When a time context is present, H05 holds exactly when the header timestamp is strictly greater than the median time past. A timestamp equal to that median is invalid.

---

*5.3 Block Validation › 5.3.1 Header Validation*

**Formula** (**F_HeaderVersionFloor**):

```math
result = 1
```

When BIP34 is inactive and `block_version` is 0, the version check passes.

---

*5.3 Block Validation › 5.3.1 Header Validation*

**Formula** (**F_HeaderBitsFloor**):

```math
result = 0
```

When the compact bits word is zero (`bits == 0`), header validation always returns false (H06 rejected). A zero bits field encodes an invalid difficulty target: $`\text{ValidBlockHeader}(h, \ldots) = \text{false}`$ when $`h.\text{bits} = 0`$.

---

*5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate Coinbase Prevention*

**Formula** (**F_BIP30DuplicateRejected**):

```math
result == 0
```

When `duplicate == 1` and `exception == 0`, the check result is invalid (`0`). The two blocks in $`\text{BIP30Repeat}`$ are the only `exception == 1` cases.

---

*5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate Coinbase Prevention*

**Formula** (**F_Bip30RepeatRetiresPriorOutputs**):

```math
result == 0
```

On those two blocks the earlier coinbase outputs with the same txid are removed before the new coinbase outputs are inserted. The bip30 index then counts only the new outputs.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Formula** (**F_BIP34PreActivationPass**):

```math
result == 1
```

When `bip34_active == 0` (fork inactive), the coinbase-height check always passes (returns 1). The full property $`\forall b, n : h < H_{34}(n) \implies \text{BIP34Check}(b, h) = \text{valid}`$ is stated in prose; the Z3-verifiable guard is the postcondition under `requires(bip34_active == 0)`.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Formula** (**F_BIP34SmallHeightOpcode**):

```math
result == 80 + height
```

Heights 1 through 16 are one opcode. `OP_1` is `0x51` and `OP_16` is `0x60`, which is `0x50 + height`.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Formula** (**F_BIP34HeightZero**):

```math
result == 0
```

Height 0 is the single byte `OP_0`, not `0x50`.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Formula** (**F_BIP34HeightSeventeen**):

```math
result == 1
```

Height 17 is a one-byte push, so its first byte is the length `1`, not the opcode `0x50 + 17`.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Formula** (**F_BIP66ActivationBelow**):

```math
result == 1
```

Below height 363,725, `check_bip66_network` returns true for every signature.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Formula** (**F_BIP66ActivationAt**):

```math
result == strict\_der
```

At height 363,725 and above, `check_bip66_network(sig)` equals `is_strict_der(sig)`.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Formula** (**F_StrictDERSoundness**):

```math
result == 0
```

`is_strict_der` is true only when every clause holds: length in 9..=73, `s[0] == 0x30`, `s[1] == len - 3`, both integer tags are `0x02`, neither integer's first byte has the high bit set, neither integer has an unnecessary leading zero, and the lengths sum to `n`. A failed clause makes the result 0.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Formula** (**F_NonDerAbortsScript**):

```math
result == 0
```

After activation, a non-empty signature that fails `IsStrictDER` aborts the script. An empty signature does not: it pushes the empty vector and execution continues. A signature that is strict DER and simply does not verify also continues.

---

*5.4 BIP Validation Rules › 5.4.4 BIP90: Block Version Enforcement*

**Formula** (**F_BIP90PreActivationPass**):

```math
result == 1
```

Before BIP90 activation (fork not yet active), all blocks pass the version enforcement check regardless of version number.

---

---

*5.4 BIP Validation Rules › 5.4.5 BIP147: NULLDUMMY Enforcement*

**Formula** (**F_BIP147PreActivationPass**):

```math
result == 1
```

Before BIP147 activation (fork not yet active), all CHECKMULTISIG operations pass the null-dummy check regardless of the dummy element's content.

---

*5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)*

**Formula** (**F_CtvTestnet4Inactive**):

```math
(height >= 0) == result
```

`result` is the inactive bit. It is true for every non-negative height, so on testnet4 the opcode stays `OP_NOP4`.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65Passes**):

```math
result == true
```

When locktime types match and transaction locktime meets the script minimum ($`tx\_locktime \geq stack\_locktime`$), CLTV validation passes. $`(tx\_locktime, stack\_locktime) = (0, 0)`$ with matching types is valid on mainnet (block 659901).

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65PassesTimestamp**):

```math
result == true
```

Symmetric to F_BIP65Passes for the timestamp domain: when transaction locktime is a timestamp ($`tx\_locktime \geq 500{,}000{,}000`$), stack locktime is also a timestamp ($`stack\_locktime \geq 500{,}000{,}000`$), and $`tx\_locktime \geq stack\_locktime`$ — CLTV validation passes. Both locktimes share the same type, satisfying the type-match guard; the value comparison passes by the `requires`.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65PassesZeroZero**):

```math
result == true
```

$`(tx\_locktime, stack\_locktime) = (0, 0)`$: types match (both height) and
$`0 \geq 0`$. BIP65Check passes. Mainnet block 659901. There is no `tx.lockTime != 0` guard.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65RejectsTypeMismatch**):

```math
result == false
```

When the transaction uses a block-height-type locktime ($`tx\_locktime < 500{,}000{,}000`$) but the script requires a timestamp-type locktime ($`stack\_locktime \geq 500{,}000{,}000`$), the type-match guard `tx_is_height == sk_is_height` is `true == false = false` and CLTV validation rejects. Proves the cross-type incompatibility invariant.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65RejectsTypeMismatchReverse**):

```math
result == false
```

When the transaction uses a timestamp-type locktime ($`tx\_locktime \geq 500{,}000{,}000`$) but the script requires a block-height-type locktime ($`stack\_locktime < 500{,}000{,}000`$), the type-match guard fails and CLTV validation rejects. Symmetric to F_BIP65RejectsTypeMismatch.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65RejectsValueTooLow**):

```math
result == false
```

When both locktimes are the same type (both block-heights) but the transaction locktime does not meet the script minimum ($`tx\_locktime < stack\_locktime`$), CLTV validation rejects. The value-comparison term `tx_locktime >= stack_locktime` is false under this precondition.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65RejectsTimestampValueTooLow**):

```math
result == false
```

When both locktimes are timestamps ($`tx\_locktime \geq 500{,}000{,}000`$ and $`stack\_locktime \geq 500{,}000{,}000`$) but the transaction locktime does not meet the script minimum ($`tx\_locktime < stack\_locktime`$), CLTV validation rejects. Symmetric to F_BIP65RejectsValueTooLow in the timestamp domain. Together all rejection and acceptance cases form a complete case analysis of BIP65 correctness.

CLTV and CSV read the stack element as a script number of at most 5 bytes. The high bit of the last byte is the sign. A negative value fails the opcode. Negative zero (the sign bit set and every magnitude bit clear, including the single byte `0x80`) is 0. A non-negative CLTV value above $`2^{32}-1`$ fails the comparison. CSV, after rejecting a negative value, uses the low 32 bits.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_DecodeLocktimeNegativeZero**):

```math
result == 0
```

A one-byte stack element `0x80` is negative zero and decodes to 0.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_DecodeLocktimeNegativeOne**):

```math
result == -1
```

A one-byte stack element `0x81` has its sign bit set and magnitude 1, so it decodes to $`-1`$.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_CltvRejectsNegative**):

```math
result == false
```

A negative script number fails CLTV before the transaction locktime is compared.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_CltvRejectsAboveU32**):

```math
result == false
```

A non-negative script number greater than $`2^{32}-1`$ cannot satisfy CLTV.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Formula** (**F_CSFSZeroPubkeyInvalid**):

```math
result == false
```

When the public key has zero length ($`|pk| = 0`$), CSFS always returns invalid. The zero-pubkey check fires before any signature check.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Formula** (**F_CSFSUnknownPubkeyValid**):

```math
result == true
```

When the public key length is neither 0 nor 32 ($`|pk| > 0 \land |pk| \neq 32`$), $`\text{BIP348Check}`$ returns valid and does not verify a signature.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Formula** (**F_CSFSEmptySigValid**):

```math
result == true
```

When the signature is empty ($`|sig| = 0`$) and the pubkey is non-zero ($`|pk| > 0`$), CSFS always returns valid and pushes an empty vector. This matches OP_CHECKSIG behavior for scripts with optional signatures.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Formula** (**F_CsfsTestnet4Inactive**):

```math
(height >= 0) == result
```

`result` is the inactive bit. It is true for every non-negative height, so on testnet4 the opcode stays inactive.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_Bip54SignalBit**):

```math
result == 15
```

The BIP54 version-bits deployment always uses signal bit 15, universally across mainnet, testnet, and regtest. This is a spec constant.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_Bip54StartTimeZero**):

```math
result == 0
```

The BIP54 deployment start time is 0 (UNIX epoch), meaning signaling is valid from any timestamp.

The BIP54 deployment timeout is $`2^{64}-1`$ (never expires). This value exceeds the Z3 translator's literal range and is stated in prose rather than as a formula.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_BIP54ActivationThreshold**):

```math
result == \text{true}
```

Under precondition $`height \geq threshold`$: `IsBip54ActiveAt` returns `true`. Proven in `spec_witnesses` with `#[requires(height >= threshold)]` and `#[ensures(result == true)]`.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_Bip54CoinbaseLocktime**):

```math
result == height - 1
```

The coinbase lock time is the previous height.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_Bip54CoinbaseSequence**):

```math
(sequence != 4294967295) == result
```

The coinbase sequence is not `0xffffffff`.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceLockTimeMask**):

```math
result <= 65535
```

Extraction is bounded to the lower 16 bits: $`0 \leq \text{result} \leq 65535`$ for all $`seq \in \mathbb{N}_{32}`$. The exact definition is $`\text{result} = seq \mathbin{\&} \text{0x0000FFFF}`$.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceTypeTimeWhenBit22Set**):

```math
result == true
```

When bit 22 of the sequence number is set ($`(seq \mathbin{\&} \text{0x00400000}) \neq 0`$), ExtractSequenceTypeFlag returns true (time-based relative locktime). The body evaluates to the same bitwise expression, which is nonzero under the precondition.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceTypeHeightWhenBit22Clear**):

```math
result == false
```

When bit 22 of the sequence number is clear ($`(seq \mathbin{\&} \text{0x00400000}) = 0`$), ExtractSequenceTypeFlag returns false (block-height relative locktime). The body evaluates to the same bitwise expression, which is zero under the precondition.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceDisabledWhenBit31Set**):

```math
result == true
```

When bit 31 of the sequence number is set ($`(seq \mathbin{\&} \text{0x80000000}) \neq 0`$), IsSequenceDisabled returns true (relative locktime disabled). The body evaluates to the same bitwise expression, which is nonzero under the precondition.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceEnabledWhenBit31Clear**):

```math
result == false
```

When bit 31 of the sequence number is clear ($`(seq \mathbin{\&} \text{0x80000000}) = 0`$), IsSequenceDisabled returns false (relative locktime enabled). The body evaluates to the same bitwise expression, which is zero under the precondition.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksDisabled**):

```math
result == true
```

When both minimum height and minimum time are $`-1`$ (no constraints active), EvaluateSequenceLocks always returns true. This is the base case: $`-1 < 0`$ satisfies both guard conditions trivially.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksHeightNotMet**):

```math
result = 0
```

When a minimum block height constraint is active ($`\text{min\_height} \geq 0`$) and the current block height does not exceed it ($`\text{block\_height} \leq \text{min\_height}`$), EvaluateSequenceLocks returns false (locks not satisfied). The height guard `block_height > min_height` is false, short-circuiting the conjunction to false.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksHeightMet**):

```math
result == true
```

When a minimum block height constraint is active ($`\text{min\_height} \geq 0`$) and the block height strictly exceeds it ($`\text{block\_height} > \text{min\_height}`$), and there is no time constraint ($`\text{min\_time} < 0`$), EvaluateSequenceLocks returns true (height locks satisfied).

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksTimeNotMet**):

```math
result = 0
```

When a minimum timestamp constraint is active ($`\text{min\_time} \geq 0`$) and the current block time does not exceed it ($`\text{time} \leq \text{min\_time}`$), EvaluateSequenceLocks returns false (time locks not satisfied). The time guard `time > min_time` is false, short-circuiting the conjunction to false. Symmetric to F_EvalSeqLocksHeightNotMet.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksTimeMet**):

```math
result == true
```

When a minimum timestamp constraint is active ($`\text{min\_time} \geq 0`$) and the block time strictly exceeds it ($`\text{time} > \text{min\_time}`$), and there is no height constraint ($`\text{min\_height} < 0`$), EvaluateSequenceLocks returns true (time locks satisfied). Symmetric to F_EvalSeqLocksHeightMet.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksBothMet**):

```math
result == true
```

When both a height constraint and a timestamp constraint are active and both are satisfied ($`\text{block\_height} > \text{min\_height}`$ and $`\text{time} > \text{min\_time}`$), EvaluateSequenceLocks returns true. Both guard clauses evaluate to true, so their conjunction holds.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceTimeEncoding**):

```math
result \leq 33553920
```

The time-based sequence locktime value (in seconds) is bounded by $`65535 \times 512 = 33{,}553{,}920`$ seconds. Under $`value \leq 65535`$ (from the 16-bit mask), $`result = value \times 512 \leq 33{,}553{,}920`$.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceLockHeightAdd**):

```math
result \geq -1
```

Height-based BIP68 lock: $`required = ph + lock - 1`$ with $`ph \geq 0`$ and
$`0 \leq lock \leq 65535`$ (**F_SequenceLockTimeMask**). The $`-1`$ is last-invalid
semantics.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_MtpIndex**):

```math
result == t1
```

Even $`|T| = 2`$, already sorted $`t_0 \leq t_1`$: the upper middle is $`T[1] = t_1`$,
not $`(t_0 + t_1)/2`$.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_MtpIndexN4**):

```math
result == t2
```

Even $`|T| = 4`$, already sorted $`t_0 \leq t_1 \leq t_2 \leq t_3`$: the upper
middle is $`T[2] = t_2`$, not the mean of the two central values.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_MtpIndexN11**):

```math
result == t5
```

The BIP113 window: $`|T| = 11`$, already sorted. $`\lfloor 11/2 \rfloor = 5`$,
so the median is $`T[5] = t_5`$.
Even $`n`$ is only for a short chain; after 11 headers this is the live case.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_CsvVersionBelowTwoFails**):

```math
result == false
```

When the stack disable bit is clear and the transaction version is less than 2, CSV fails.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_RelativeLockUnsignedVersion**):

```math
result == (version \geq 2)
```

For a version word in $`0 \ldots 2^{32}-1`$, BIP68 and CSV are enabled exactly when that unsigned word is at least 2. Wire `0xffffffff` and wire `0x80000000` both enable them. A signed compare of those words would treat them as negative and would not.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_CsvDisableBitSkipsVersion**):

```math
result == true
```

When the stack disable bit is set, CSV succeeds even if the transaction version is less than 2.

## 6. Economic Model

*6.1 Block Subsidy*

**Formula** (**F_SubsidyZeroAfter64**):

```math
\text{result} = 0
```

Post-condition holds under `requires(height >= HALVING_INTERVAL * 64)`. Full claim: ∀ h ≥ HALVING_INTERVAL × 64, GetBlockSubsidy(h) = 0.

---

*6.1 Block Subsidy*

**Formula** (**F_SubsidyZeroAfter33**):

```math
\text{result} = 0
```

Tight zero: post-condition holds under `requires(height >= HALVING_INTERVAL * 33)`. Arms $`k \geq 33`$ are $`0`$. This is not the $`k \geq 64`$ undefined-shift guard.

---

*6.1 Block Subsidy*

**Formula** (**F_SubsidyPiecewise**):

```math
result \geq 0 \land result \leq INITIAL\_SUBSIDY
```

Full piecewise formula: result = INITIAL_SUBSIDY >> floor(h / HALVING_INTERVAL) for k < 64, else 0. The full formula on the real $`\text{GetBlockSubsidy}`$ body, for symbolic height, including $`0`$ when $`\lfloor h/H \rfloor \geq 64`$, is proven by blvm-spec-lock formal verification of **F_SubsidyPiecewise**.

---

*6.1 Block Subsidy*

**Formula** (**F_SubsidyFloorHalf**):

```math
\text{result} = 0
```

Integer floor-half for all heights: $`\text{GetBlockSubsidy}(h + H) = \text{GetBlockSubsidy}(h) \gg 1`$. The checked relation is $`\gg 1`$, which equals $`\lfloor \cdot / 2 \rfloor`$ because the subsidy is non-negative. The odd-$`k`$ set stays a remark. This is proven by blvm-spec-lock formal verification of **F_SubsidyFloorHalf**.

---

*6.2 Total Supply*

**Formula** (**F_TotalSupplyNonNeg**):

```math
result \geq 0
```

Non-negativity invariant: the total supply is always non-negative.

---

*6.2 Total Supply*

**Formula** (**F_TotalSupplyMonoStep**):

```math
result \geq supply
```

One-step monotonicity: $`supply + subsidy \geq supply`$ when $`supply \geq 0`$,
$`subsidy \geq 0`$, $`supply \leq M_{max}`$, and $`subsidy \leq M_{max}`$. The $`\forall`$ over
heights is this step plus **F_SubsidyPiecewise** ($`subsidy \geq 0`$).

---

*6.2 Total Supply*

**Formula** (**F_TotalSupplyBound**):

```math
result \leq \text{MAX\_MONEY}
```

Overflow-guard invariant: $`result \leq \text{MAX\_MONEY}`$. Issued supply is strictly below this cap (Theorems 6.2.3 and 6.1.2).

---

*6.2 Total Supply*

**Formula** (**F_TotalSupplyExact**):

```math
result == 2099999997690000
```

Issued supply after 33 halvings:
$`H \sum_{k=0}^{32} (\text{INITIAL\_SUBSIDY} \gg k) = 2{,}099{,}999{,}997{,}690{,}000`$.

---

*6.2 Total Supply*

**Formula** (**F_IssuedSupplyBelowCap**):

```math
result \leq MAX\_MONEY
```

Same unrolled sum as **F_TotalSupplyExact**. Issued supply is
$`2{,}310{,}000`$ sat below the overflow cap. Does not rewrite **F_TotalSupplyBound**.

---

*6.5 Fee Market*

**Formula** (**F_FeeNonNeg**):

```math
result \geq 0
```

Non-negativity of transaction fees for valid transactions when $`total\_in \geq total\_out \geq 0`$ and $`total\_in \leq M_{max}`$: total input value must be at least total output value, so the fee difference is always non-negative.

```math
\text{Fee}(tx, us) = \sum_{i \in tx.inputs} us(i.prevout).value - \sum_{o \in tx.outputs} o.value
```

## 7. Proof of Work

*7.1 Difficulty Adjustment*

**Formula** (**F_ExpandTargetDomain**):

```math
\text{requires}(bits > 0)
```

A compact word of zero expands to zero. It is not proof of work.

Where:
- $`\text{exponent} = (bits \gg 24) \land 0xff`$
- $`\text{mantissa} = bits \land 0x007fffff`$ (23-bit mantissa; bit `0x00800000` of the compact word lies outside this field)

- **Domain (compact exponent):** Let $`e = \text{exponent}`$ and $`m = \text{mantissa}`$. $`m = 0`$ expands to $`0`$. For $`e \le 3`$ the mantissa shifts right by $`8(3-e)`$ bits. For $`e > 3`$ it shifts left by $`8(e-3)`$ bits. The encoding overflows when $`m \neq 0`$ and ($`e > 34`$, or $`m > 255`$ and $`e > 33`$, or $`m > 65535`$ and $`e > 32`$).

*Proof*: Compact encoding is one exponent byte ($`e`$) and a 23-bit mantissa $`m`$. The shift and overflow cases are Theorem 7.1.1.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_ExpandTargetZeroMantissa**):

```math
result = 0
```

When the 23-bit mantissa of the compact bits word is zero ($`bits \mathbin{\&} \text{0x007FFFFF} = 0`$), the expanded target is zero.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_ExpandTargetNonZeroMantissa**):

```math
result \neq 0
```

A nonzero mantissa field has a nonzero sentinel. The expanded target is a separate value. It is zero when the right shift $`8(3-e)`$ drops every bit: every exponent $`0`$, exponent $`1`$ with mantissa below $`2^{16}`$, and exponent $`2`$ with mantissa below $`256`$. A nonzero mantissa otherwise expands to a nonzero target when the encoding does not overflow.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_ExpandTargetExponent**):

```math
result \leq 255
```

The exponent byte extracted from compact bits ($`\text{exponent} = (bits \gg 24) \mathbin{\&} \text{0xFF}`$) is always in the range $`[0, 255]`$. The bitwise AND with $`\text{0xFF}`$ masks to exactly 8 bits, bounding the result to at most 255.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_RetargetIntervalCount**):

```math
result == 2015
```

A $`D = 2016`$-block window measures $`D-1 = 2015`$ inter-block intervals
(`prev_last.time - prev_first.time`).
This is the lockable integer claim. It does not lock a real-valued fixed point.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_NextWorkClamped**):

```math
result > 0 \land result \leq 486604799
```

$`\text{GetNextWorkRequired}`$ clamps compact bits to
$`\text{MAX\_TARGET} = \text{0x1d00ffff} = 486604799`$ and rejects $`0`$.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_Bip94BitsFromFirst**):

```math
result == first\_bits
```

When BIP94 is enforced, the retarget base is the first block of the period.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_Bip94BitsFromLast**):

```math
result == last\_bits
```

When BIP94 is not enforced, the retarget base is the last block of the period.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_Bip94Timewarp**):

```math
(timestamp + 600 >= parent\_time) == result
```

For a parent at least 600 seconds old, the addition form is the same bound as $`\text{parent}.\text{time} - 600`$.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_Bip94TimewarpOffBoundary**):

```math
result == true
```

The 600-second check applies on a difficulty-period boundary. Off that boundary the check does not reject.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_OffBoundaryParentBits**):

```math
result == parent\_bits
```

Off a difficulty boundary the required compact bits are the parent header's bits.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_HeaderBitsMatchRequired**):

```math
(header\_bits == required\_bits) == result
```

---

*7.2 Block Validation*

**Formula** (**F_ProofNegativeCompactRejected**):

```math
result == false
```

Compact bit `0x00800000` makes CheckProofOfWork false before the hash is compared.

---

*7.2 Block Validation*

**Formula** (**F_ProofEqualHashAccepted**):

```math
result == true
```

A header hash equal to a positive expanded target meets the proof-of-work check. A hash one unit above that target does not.

## 8. Security Properties

*8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot*

**Formula** (**F_MerkleMutationRejected**):

```math
result == 0
```

If any adjacent pair on an unpadded level is equal, the merkle function reports the mutation. The copy appended for an odd level is not a mutation: when no unpadded pair is equal, the result is not the mutation error.

## 11. Advanced Features

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Formula** (**F_WeightEquiv**):

```math
result == 4 * base + wit
```

Under $`total = base + wit`$, when $`0 \leq base \leq W_{max}`$ and $`0 \leq wit \leq W_{max}`$, $`3 \times base + total = 4 \times base + wit`$. **F_WeightToVSizeFloor** / **F_WeightToVSizeCeiling**
are a different claim.

---

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Formula** (**F_StrippedSizeCountsScripts**):

```math
result \geq script\_sig + script\_pubkey
```

The stripped size counts every byte of `script_sig` and `script_pubkey`. A one-byte length placeholder with the script bytes omitted is not the stripped size, so a block of large scripts stays under the weight limit only when those bytes are actually absent.

---

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Formula** (**F_WeightToVSizeFloor**):

```math
result \geq weight / 4
```

The virtual size (vsize) is at least the floor of weight divided by 4: $`\text{vsize} = \lceil weight/4 \rceil \geq \lfloor weight/4 \rfloor`$. Ceiling division is always ≥ floor division.

---

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Formula** (**F_WeightToVSizeCeiling**):

```math
result \leq weight / 4 + 1
```

The virtual size is at most one more than the floor of weight divided by 4: $`\lceil weight/4 \rceil \leq \lfloor weight/4 \rfloor + 1`$. This bounds the ceiling to within 1 of the floor. Together with F_WeightToVSizeFloor, this characterizes ceiling division exactly.

---

*11.1 Segregated Witness (SegWit) › 11.1.2 Witness Structure Validation*

**Formula** (**F_WitnessEmptyByLength**):

```math
result == true
```

When the witness stack has zero elements ($`|w| = 0`$), IsWitnessEmpty always returns true. The outer emptiness check `is_empty()` returns true immediately.

---

*11.1 Segregated Witness (SegWit) › 11.1.2 Witness Structure Validation*

**Formula** (**F_WitnessStackNullByLength**):

```math
(len == 0) == result
```

A witness stack is absent exactly when it has no items. One empty item is still present.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessProgramLength20Valid**):

```math
result == true
```

When the witness program length is exactly 20 bytes, ValidateWitnessProgramLength returns true (P2WPKH).

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessProgramLength32Valid**):

```math
result == true
```

When the witness program length is exactly 32 bytes, ValidateWitnessProgramLength returns true (P2WSH or P2TR).

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessProgramLengthInvalid**):

```math
result == false
```

When the witness program length is neither 20 nor 32 bytes, ValidateWitnessProgramLength returns false (invalid length).

A witness program version byte is `OP_0` ($`0`$) or `OP_1` through `OP_16` ($`81`$ through $`96`$). `OP_1NEGATE` ($`79`$) and `OP_RESERVED` ($`80`$) are ordinary opcodes. Before Taproot activation, a native version-1 32-byte program is still a witness program: the script must be empty and the witness is ignored. After activation, Taproot rules apply to that program.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessVersionRejected**):

```math
result == false
```

When `op` is 79 (`OP_1NEGATE`) or 80 (`OP_RESERVED`), the opcode is not a witness version.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessVersionAccepted**):

```math
result == true
```

When `op` is 0 (`OP_0`), 81 (`OP_1`), or 96 (`OP_16`), the opcode is a witness version.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessPayloadByte**):

```math
result == (byte * (byte - 128) != 0)
```

A one-byte payload, $`0 \leq byte < 2^{8}`$, is a true program exactly when that byte is neither `0x00` nor `0x80`.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessPayloadEmpty**):

```math
result = 0
```

An empty payload is not a true program.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_CastToBoolSummary**):

```math
result == (len >= 1 \&\& (prefix\_nonzero != 0 || (last != 0 \&\& last != 128)))
```

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_UpgradableProgramShape**):

```math
result == (script\_sig\_len == 0 \&\& witness\_flag != 0 \&\& discourage == 0 \&\& len >= 1 \&\& (prefix\_nonzero != 0 || (last != 0 \&\& last != 128)))
```

The program accepts exactly when those gates are open and the payload summary is true.

---

*11.1 Segregated Witness (SegWit) › 11.1.5 Witness Commitment Validation*

**Formula** (**F_WitnessCommitmentShape**):

```math
result == ((has\_commitment == 0 \&\& any\_witness == 0) || (has\_commitment != 0 \&\& reserved\_len == 32 \&\& stored == implied\_hash(root, nonce)))
```

---

*11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)*

**Formula** (**F_NestedRedeemPushCanonical**):

```math
result == false
```

The scriptSig of a nested witness spend is the canonical push of the redeem script and nothing else. A 22-byte or 34-byte redeem uses a direct push. `OP_PUSHDATA1` of that redeem fails.

---

*11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)*

**Formula** (**F_P2shUnknownWitnessSucceeds**):

```math
result == true
```

A P2SH redeem that is a witness program, but not a 20-byte or 32-byte version-0 program, is not taproot. With the discourage-upgradable flag clear and a canonical redeem push, the spend succeeds and the witness bytes are ignored. An invalid version-0 length still fails.

---

*11.2 Taproot*

**Formula** (**F_TaprootActivationMainnet**):

```math
result == 709632
```

On mainnet ($`\text{network} = 0`$), TaprootActivationHeight returns 709,632 exactly.

---

*11.2 Taproot*

**Formula** (**F_TaprootActivationTestnet**):

```math
result == 2011968
```

On testnet ($`\text{network} = 1`$), TaprootActivationHeight returns 2,011,968 exactly.

---

*11.2 Taproot*

**Formula** (**F_TaprootActivationRegtest**):

```math
result == 0
```

On regtest ($`\text{network} = 2`$), TaprootActivationHeight returns 0 (immediate activation).

---

*11.2 Taproot › 11.2.1 Taproot Script Validation*

**Formula** (**F_TaprootOutputScriptLengthInvalid**):

```math
result == false
```

When the scriptPubKey is not exactly 34 bytes, IsTaprootOutput always returns false. The P2TR format requires $`|spk| = 34`$ (1 byte OP_1 + 1 byte push + 32 bytes key).

---

*11.2 Taproot › 11.2.6 Taproot Signature Hash*

**Formula** (**F_TaprootSighashSingleMissingOutput**):

```math
result == false
```

When the output type is 3 and $`input\_index \geq n\_outputs`$, no Taproot signature hash is produced.

---

*11.2 Taproot › 11.2.7 Tapscript Signature Hash (BIP 342)*

**Formula** (**F_TapscriptSighashSingleMissingOutput**):

```math
result == false
```

When the output type is 3 and $`input\_index \geq n\_outputs`$, no tapscript signature hash is produced.

---

*11.2 Taproot › 11.2.8 Tapscript Opcodes and SigOp Counting (BIP 342)*

**Formula** (**F_TapscriptTruncatedPushNotSuccess**):

```math
result == false
```

The tapscript success-opcode scan uses the same push rule. A direct push or `OP_PUSHDATA1`/`OP_PUSHDATA2`/`OP_PUSHDATA4` whose length header or payload does not fit is not an opcode. The scan stops. Leftover length bytes are not success opcodes, so the script does not succeed.

## 13. Engineering-Specific Edge Cases

*13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*

**Formula** (**F_OutputSumBounded**):

```math
result == 0
```

The output sum is a signed 64-bit `bvadd`. CheckTransaction returns the overflow error exactly when that addition overflows. A valid result implies every output value is non-negative, no output exceeds `MAX_MONEY`, and a value equal to `MAX_MONEY` is still in range.

---

*13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*

**Formula** (**F_FeeArithmeticNonNeg**):

```math
result \geq 0
```

For valid transactions with $`total\_in \geq total\_out \geq 0`$ and $`total\_in \leq M_{max}`$: fee $`= total\_in - total\_out \geq 0`$.

---

*13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*

**Formula** (**F_FeeArithmeticBounded**):

```math
result \leq total\_in
```

The computed fee is always bounded above by the total input value when $`total\_in \geq total\_out \geq 0`$ and $`total\_in \leq M_{max}`$.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_CoinbaseScriptSigMin**):

```math
result \geq 0
```

Headroom above the 2-byte minimum for a valid coinbase scriptSig: $`result = len - 2 \geq 0`$ when $`len \geq 2`$.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_CoinbaseScriptSigMax**):

```math
result \geq 0
```

Distance below the 100-byte maximum for a valid coinbase scriptSig: $`result = 100 - len \geq 0`$ when $`2 \leq len \leq 100`$.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_StackSizeSafe**):

```math
result \geq 0
```

Stack headroom before the 1000-item limit: $`result = 999 - depth \geq 0`$ when $`depth < 1000`$.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_StackCombinedSafe**):

```math
result \geq 0
```

Combined-stack headroom: $`result = 1000 - (stack + alt) \geq 0`$ when
$`0 \leq stack \leq L_{stack}`$, $`0 \leq alt \leq L_{stack}`$, and $`stack + alt \leq L_{stack}`$. **F_StackSizeSafe** is one stack only.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_StackCombinedFail**):

```math
result \geq 0
```

Overflow past the combined limit: $`result = (stack + alt) - 1001 \geq 0`$ when
$`0 \leq stack \leq L_{stack}`$, $`0 \leq alt \leq L_{stack}`$, and $`stack + alt \geq 1001`$.
1000 combined items pass; 1001 fail.

---

*13.3 Engineering Invariants › 13.3.5 Integration Proofs*

**Formula** (**F_LocktimeTypeIsHeight**):

```math
result \geq 0
```

Headroom below the block-height/timestamp boundary: $`result = 500{,}000{,}000 - lt \geq 0`$ when $`lt < 500{,}000{,}000`$. Establishes that a locktime value in the block-height range has non-negative distance from the threshold.

---

*13.3 Engineering Invariants › 13.3.5 Integration Proofs*

**Formula** (**F_LocktimeTypeIsTimestamp**):

```math
result \geq 0
```

Excess above the block-height/timestamp boundary: $`result = lt - 500{,}000{,}000 \geq 0`$ when $`500{,}000{,}000 \leq lt < 2^{32}`$. Establishes that a locktime value in the timestamp range has non-negative distance above the threshold.

---

*13.3 Engineering Invariants › 13.3.6 Spec-lock Formula Anchor Witness*

**Formula** (**F_SpecLockWitness**):

```math
true
```

---

## Appendix: VERIFIED_FORMULAS.md (type-level tautology sidecar)

This file registers `F_*` formula IDs whose content is a **type-level tautology** —
provable from the Rust type alone, without any mathematical body. They live here
(not in `PROTOCOL.md`) to keep the Orange Paper free of boilerplate.

**Editorial rule**: Add an ID here when the formula just records the return type
of a function (`result \in \{\text{true},\text{false}\}` for `bool`, `result \geq 0`
for `Natural`/`u64`). Add to `PROTOCOL.md` when the formula encodes a genuine
mathematical property of the function's *behaviour*.

---

## 13.6 Boolean-Valued Function Results

**Shared body** — all IDs in this section carry:

```math
result \in \{\text{true}, \text{false}\}
```

This is a type-level axiom: every Rust `bool`-returning function always produces
either `true` or `false`. No proof obligation beyond the return type.

**Formula** (**F_CheckTxBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_SighashBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_ScriptExecBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_P2SHBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_ScriptFlagExceptBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_ConnectBlockBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_HeaderValidationBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_ApplyTxBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_BIP66BoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_BIP90BoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_BIP147BoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_CTVTemplateBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_CTVScriptBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_BIP65BoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_BIP348BoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_BIP54BoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_SequenceTypeFlagBit**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_SequenceDisabledBit**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_IsCoinbaseBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_CheckPoWBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_MempoolAcceptBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_FinalTxBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_IsStandardTxBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_RBFChecksBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_IsWitnessEmptyBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_WitnessProgramBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_WitnessMerkleBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_WitnessCommitmentBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_IsSegWitTxBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_SegWitBlockBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_BIP143SighashBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_TaprootScriptBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_TaprootOutputBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_TaprootKeyAggBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_TaprootScriptPathBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_TaprootWitnessStructBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_TaprootTxBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_TaprootSighashBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_TapscriptSighashBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_CreateCoinbaseBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

**Formula** (**F_BlockTemplateBoolResult**):

```math
result \in \{\text{true}, \text{false}\}
```

---

## 13.7 Non-Negative Natural Number Results

**Shared body** — all IDs in this section carry:

```math
result \geq 0
```

This is a type-level axiom: Rust's `u64`, `u32`, and `usize` types are unsigned;
no negative value is representable.

**Formula** (**F_TxSizeNonNeg**):

```math
result \geq 0
```

**Formula** (**F_SigOpCountNonNeg**):

```math
result \geq 0
```

**Formula** (**F_ScriptFlagsNonNeg**):

```math
result \geq 0
```

**Formula** (**F_DifficultyNonNeg**):

```math
result \geq 0
```

**Formula** (**F_WitnessSigOpNonNeg**):

```math
result \geq 0
```

**Formula** (**F_WeightNonNeg**):

```math
result \geq 0
```

**Formula** (**F_VsizeNonNeg**):

```math
result \geq 0
```

**Formula** (**F_TapscriptSigOpNonNeg**):

```math
result \geq 0
```

