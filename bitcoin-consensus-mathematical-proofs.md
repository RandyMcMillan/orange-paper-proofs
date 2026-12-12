# Mathematical Proofs — The Orange Paper (Bitcoin Protocol Specification)

Extracted from [thebitcoincommons.org/protocol.html](https://thebitcoincommons.org/protocol.html), rendered live from [`BTCDecoded/blvm-spec` · `PROTOCOL.md`](https://github.com/BTCDecoded/blvm-spec/blob/main/PROTOCOL.md).

**75 formal statements** extracted (69 with explicit proofs, 52 with display math). Statements and proofs are reproduced verbatim, grouped by spec section.

## Index of Statements

- **Theorem 5.1.1** (5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation) — (Executing script code): The sighash uses the script being run, from after the …
- **Theorem 5.1.2** (5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation) — (Sighash byte 0x00): Sighash byte $0x00$ has ALL behavior at every height, and …
- **Theorem 5.1.3** (5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation) — (FindAndDelete Sighash Requirement): For legacy scripts, FindAndDelete must be …
- **Theorem 5.1.4** (5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation) — (CHECKMULTISIG Sighash Dispatch): OP_CHECKMULTISIG sighash depends on …
- **Theorem 5.2.1** (5.2 Script Execution › 5.2.1 P2SH Push-Only Validation) — (P2SH Push-Only Security): P2SH scriptSig must contain only push operations to …
- **Theorem 5.2.3** (5.2 Script Execution › 5.2.4 Conditional Opcode Execution) — (OP_VER Conditional Behavior): OP_VER fails only when executing, not in false …
- **Theorem 5.2.2** (5.2 Script Execution › 5.2.5 Script Verification Flags) — (Block script mask): Every transaction in a block is checked under the same …
- **Theorem 5.3.2** (5.3 Block Validation › 5.3.2 Transaction Application Equivalence) — (ApplyTransaction Equivalence): The functions `apply_transaction` and …
- **Corollary 5.3.2.1** (5.3 Block Validation › 5.3.2 Transaction Application Equivalence) — *(no explicit proof in source)* — Transaction application is deterministic and side-effect-free, regardless of …
- **Theorem 5.4.1** (5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate transaction ids) — (BIP30 Uniqueness): Except for those two blocks, a transaction whose id still …
- **Theorem 5.4.2** (5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase) — (BIP34 Height Consistency): BIP34 ensures that coinbase transactions encode the …
- **Theorem 5.4.3** (5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation) — (BIP66 Strict DER Enforcement): A signature that is checked against a key after …
- **Theorem 5.4.4** (5.4 BIP Validation Rules › 5.4.4 BIP90: Block Version Enforcement) — (BIP90 Version Enforcement): BIP90 ensures blocks use appropriate versions …
- **Theorem 5.4.5** (5.4 BIP Validation Rules › 5.4.5 BIP147: NULLDUMMY Enforcement) — (BIP147 NULLDUMMY Enforcement): When `SCRIPT_VERIFY_NULLDUMMY` is set, the …
- **Theorem 5.4.5.1** (5.4 BIP Validation Rules › 5.4.5 BIP147: NULLDUMMY Enforcement) — (OP_CHECKMULTISIG CScriptNum Requirement): OP_CHECKMULTISIG must use CScriptNum …
- **Theorem 5.4.6.1** (5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)) — (CTV Determinism): Template hash is deterministic:
- **Theorem 5.4.6.2** (5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)) — (CTV Uniqueness): Different transactions produce different template hashes with …
- **Theorem 5.4.6.3** (5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)) — (CTV Input-Specific): Template hash depends on input index:
- **Theorem 5.4.6.4** (5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)) — (CTV ScriptSig Independence): Template hash does not depend on scriptSig:
- **Theorem 5.4.7.1** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — (Locktime Encoding Round-Trip): Locktime encoding and decoding are inverse …
- **Theorem 5.4.7.2** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — (Locktime Type Determination Correctness): Locktime type determination is …
- **Theorem 5.4.7.3** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — (CLTV Type Matching Requirement): CLTV requires matching locktime types:
- **Theorem 5.4.7.4** (5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)) — (CLTV locktime ordering): Valid CLTV requires transaction locktime at least the …
- **Theorem 5.4.8.1** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — (CSFS Tapscript Restriction): CSFS is only available in Tapscript:
- **Theorem 5.4.8.2** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — (CSFS Zero Pubkey Rejection): Zero-length pubkeys always fail:
- **Theorem 5.4.8.3** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — (CSFS Empty Signature Handling): Empty signatures push empty vector and …
- **Theorem 5.4.8.4** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — (CSFS BIP 340 Verification): CSFS uses BIP 340 Schnorr signature verification:
- **Theorem 5.4.8.5** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — (CSFS Unknown Pubkey Type): Unknown pubkey types (non-32-byte) succeed:
- **Corollary 5.4.1** (5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)) — (BIP Activation Consistency): All BIP validation rules are enforced …
- **Theorem 5.5.1** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — (Sequence Lock Arithmetic Safety): Sequence lock calculations never overflow …
- **Theorem 5.5.2** (5. State Transition Functions › 5.5 Sequence Locks (BIP68)) — (Sequence Lock Correctness): Sequence locks correctly enforce relative locktime:
- **Theorem 6.1.1** (6. Economic Model › 6.1 Block Subsidy) — (Halving Schedule): For $k < 32$:
- **Theorem 6.1.2** (6. Economic Model › 6.1 Block Subsidy) — (Tight Subsidy Zero):
- **Theorem 6.2.1** (6. Economic Model › 6.2 Total Supply) — (Total Supply Monotonicity): Total supply is monotonically increasing:
- **Theorem 6.2.2** (6. Economic Model › 6.2 Total Supply) — (Total Supply Bounded): Total supply never exceeds MAX_MONEY:
- **Theorem 6.2.3** (6. Economic Model › 6.2 Total Supply) — (Supply Convergence): $\text{TotalSupply}(h)$ is constant for
- **Theorem 6.3.1** (6. Economic Model › 6.3 Supply Limit Validation) — (Supply Limit Correctness): The supply limit validation is correct:
- **Theorem 6.4.1** (6. Economic Model › 6.4 Coinbase Detection) — (Coinbase Uniqueness): Each block contains exactly one coinbase transaction:
- **Theorem 6.5** (6. Economic Model › 6.5 Fee Market) — (Fee Non-Negativity): Transaction fees are always non-negative for valid …
- **Theorem 7.1** (7. Proof of Work › 7.1 Difficulty Adjustment) — (Difficulty Adjustment Bounds): The difficulty adjustment is bounded by a …
- **Corollary 7.1** (7. Proof of Work › 7.1 Difficulty Adjustment) — *(no explicit proof in source)* — The difficulty can change by at most a factor of 4 between any two difficulty …
- **Theorem 7.1.1** (7. Proof of Work › 7.1 Difficulty Adjustment) — (Target expansion): Let $bits \in \mathbb{N}$, $e = (bits \gg 24) \land 0xff$ …
- **Theorem 7.1.2** (7. Proof of Work › 7.1 Difficulty Adjustment) — (Difficulty Adjustment Bounds Enforcement): Difficulty adjustment respects …
- **Theorem 7.1.3** (7. Proof of Work › 7.1 Difficulty Adjustment) — (Halving-Difficulty Grand Cycle). The halving interval $H$ and
- **Theorem 7.1.4** (7. Proof of Work › 7.1 Difficulty Adjustment) — (Retarget Convergence Target). Under constant hash rate,
- **Theorem 7.2** (7. Proof of Work › 7.1 Difficulty Adjustment) — (Difficulty Convergence): Under constant hash rate, difficulty
- **Theorem 8.1** (8. Security Properties › 8.1 Economic Security) — (Coins and issued supply): At height $h$ the sum of coin values is at most …
- **Theorem 8.2** (8. Security Properties › 8.1 Economic Security) — (Issued Supply After Halving 33): The total supply is constant for all
- **Theorem 8.3** (8. Security Properties › 8.3 Cryptographic Security) — (Signature Security): Assuming the [discrete logarithm …
- **Theorem 8.4** (8. Security Properties › 8.3 Cryptographic Security) — (Script Execution Bounds): Script execution is bounded in time and space.
- **Theorem 8.4.1** (8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot) — (ComputeMerkleRoot Uniqueness): For fixed input $H$ …
- **Theorem 8.5** (8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot) — (Merkle Tree Integrity): The [merkle …
- **Theorem 8.6** (8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot) — (Merkle Tree Malleability): Bitcoin's merkle tree implementation is vulnerable …
- **Corollary 8.1** (8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot) — *(no explicit proof in source)* — The merkle tree provides cryptographic commitment to transaction inclusion but …
- **Theorem 8.5.1** (8. Security Properties › 8.5 Deterministic Properties) — (Proof of Work Determinism): Proof of work validation is deterministic:
- **Theorem 8.5.2** (8. Security Properties › 8.5 Deterministic Properties) — (Transaction Application Determinism): Transaction application is deterministic:
- **Theorem 8.5.3** (8. Security Properties › 8.5 Deterministic Properties) — (Block Connection Determinism): Block connection is deterministic:
- **Theorem 10.1.1** (10.1 Message Types › 10.1.1 Message Header Parsing) — *(no explicit proof in source)* — (Message Size Bounds): Valid messages satisfy $24 \leq |data|$ and a payload of …
- **Theorem 10.1.2** (10.1 Message Types › 10.1.1 Message Header Parsing) — *(no explicit proof in source)* — (Checksum Rejection): $\text{checksum} \neq …
- **Theorem 10.2.1** (10.2 Connection Management › 10.2.1 Handshake Invariants) — *(no explicit proof in source)* — (Handshake Ordering): Version must be received before VerAck can be sent. This …
- **Theorem 11.1.1** (11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations) — (Weight Formula Equivalence):
- **Theorem 11.1.2** (11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)) — (Nested SegWit SigVersion): P2WSH-in-P2SH and P2WPKH-in-P2SH witness validation …
- **Theorem 11.1.4** (11.1 Segregated Witness (SegWit) › 11.1.9 BIP143 Witness Sighash (ComputeWitnessSignatureHash)) — (BIP143 Sighash Determinism): For fixed $(tx, i, scriptCode, amount, type)$ …
- **Theorem 11.1.3** (11.1 Segregated Witness (SegWit) › 11.1.9.1 DeriveWitnessScriptCode (BIP143 scriptCode)) — (P2WPKH scriptCode): Using the raw 22-byte witness program as BIP143 scriptCode …
- **Theorem 11.2.1** (11.2 Taproot › 11.2.1 Taproot Script Validation) — (Taproot Empty ScriptSig): Taproot transactions require empty scriptSig for all …
- **Theorem 11.2.2** (11.2 Taproot › 11.2.3 Taproot Script Path) — (Script Merkle Root Uniqueness): For fixed script $s$, proof $proof$, and leaf …
- **Theorem 11.2.3** (11.2 Taproot › 11.2.7 Tapscript Signature Hash (BIP 342)) — (Tapscript Sighash Uniqueness): For fixed transaction $tx$, input index $i$ …
- **Theorem 11.4.1** (11. Advanced Features › 11.4 UTXO Commitments) — (Consensus Threshold Correctness): Consensus threshold calculation using …
- **Theorem 11.4.2** (11. Advanced Features › 11.4 UTXO Commitments) — (Integer Threshold Correctness): Integer threshold calculation correctly …
- **Theorem 11.4.3** (11. Advanced Features › 11.4 UTXO Commitments) — (Commitment Verification): UTXO commitments can be verified without full UTXO …
- **Theorem 13.3.2.1** (13.3 Engineering Invariants › 13.3.2 Serialization/Deserialization Correctness) — (Serialization Round-Trip Correctness): Serialization and deserialization are …
- **Theorem 13.3.2.2** (13.3 Engineering Invariants › 13.3.2 Serialization/Deserialization Correctness) — (Serialization Determinism): Serialization is deterministic:
- **Theorem 13.3.5.1** (13.3 Engineering Invariants › 13.3.5 Integration Proofs) — (CLTV locktime type): The boundary at $500{,}000{,}000$ is the CLTV type rule. …
- **Theorem 13.3.5.2** (13.3 Engineering Invariants › 13.3.5 Integration Proofs) — (Locktime/Script Integration): Locktime validation integrates correctly with …
- **Theorem 13.3.5.3** (13.3 Engineering Invariants › 13.3.5 Integration Proofs) — (Economic/Block Integration): Economic rules integrate correctly with block …

## 5. State Transition Functions

*5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*

**Theorem 5.1.1** (Executing script code): The sighash uses the script being run, from after the last executed $\text{OP\_CODESEPARATOR}$. A signature checked inside a scriptSig covers that scriptSig.

*Proof*: $\text{BaseScriptCode}$ is that subscript. $\text{SighashScriptCode}$ is the same subscript. Unexecuted conditional branches do not move the start.

---

*5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*

**Theorem 5.1.2** (Sighash byte 0x00): Sighash byte $0x00$ has ALL behavior at every height, and the preimage stores $0x00$.

*Proof*: The base type of $0x00$ is $0$, which is neither NONE ($2$) nor SINGLE ($3$), so the byte has ALL behavior. BIP66 requires a strict DER encoding. It does not reject this sighash byte. Blocks before height 363,725 contain spends that use $0x00$.

---

*5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*

**Theorem 5.1.3** (FindAndDelete Sighash Requirement): For legacy scripts, FindAndDelete must be applied to scriptCode before sighash computation.

$$\forall tx \in \mathcal{TX}, i \in \mathbb{N}, sig \in \mathbb{S}, sv = \text{Base}: \text{IsSignatureOpcode}(opcode) \implies \text{CalculateSighash}(tx, i, us, st, h) \text{ uses } \text{FindAndDelete}(\text{BaseScriptCode}(tx, i, us), \text{SerializePush}(sig))$$

*Proof*: From the definition of $\text{SighashScriptCode}$, FindAndDelete is applied to remove signature patterns from scriptCode before computing sighash for legacy signature opcodes (OP_CHECKSIG, OP_CHECKSIGVERIFY, OP_CHECKMULTISIG, OP_CHECKMULTISIGVERIFY). This ensures that signatures appearing in the redeem script (e.g., P2SH multisig edge cases where signatures appear as "pubkeys") do not affect the sighash computation. For SegWit (BIP143), FindAndDelete is explicitly omitted, so this only applies to SigVersion::Base. The piecewise definition above requires FindAndDelete for legacy scripts when signature opcodes are used.

---

*5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*

**Theorem 5.1.4** (CHECKMULTISIG Sighash Dispatch): OP_CHECKMULTISIG sighash depends on SigVersion.

$$\forall sv = \text{WitnessV0}: \text{CHECKMULTISIG sighash} = \text{ComputeWitnessSignatureHash}(tx, i, \text{suffix}, amount, type)$$

$$\forall sv = \text{Base}: \text{CHECKMULTISIG removes all signature pushes from BaseScriptCode before any sighash computation, then applies SerializeScriptCode and CalculateSighash}$$

*Proof*: Witness sighash ([§11.1.9](#1119-bip143-witness-sighash-computewitnesssignaturehash)) does not apply FindAndDelete. Legacy CHECKMULTISIG removes each signature push from scriptCode before computing any input's sighash. WitnessV0 CHECKMULTISIG uses the suffix after the last executed $\text{OP\_CODESEPARATOR}$ ([§11.1.9.1](#11191-derivewitnessscriptcode-bip143-scriptcode)). The suffix is the whole witness script only when none has executed.

---

*5.2 Script Execution › 5.2.1 P2SH Push-Only Validation*

**Theorem 5.2.1** (P2SH Push-Only Security): P2SH scriptSig must contain only push operations to prevent script injection.

*Proof*: By construction, if a P2SH scriptSig $ss$ contains any non-push opcode, then $\text{P2SHPushOnlyCheck}(ss) = \text{invalid}$, causing $\text{VerifyScript}(ss, spk, w, f) = \text{false}$ before script execution. This prevents malicious opcodes from being executed, ensuring that only data (the redeem script) is pushed onto the stack.

---

*5.2 Script Execution › 5.2.4 Conditional Opcode Execution*

**Theorem 5.2.3** (OP_VER Conditional Behavior): OP_VER fails only when executing, not in false branches.

$$\forall stack \in \mathcal{ST}: \text{OP_VER}(stack, fExec) = \begin{cases}
\text{error} & \text{if } fExec = \text{true} \\
\text{skip} & \text{if } fExec = \text{false}
\end{cases}$$

*Proof*: From the piecewise definition, OP_VER yields error only when $fExec = \text{true}$. In non-executing branches ($fExec = \text{false}$), it yields skip and advances the instruction pointer. Truly disabled opcodes fail unconditionally; OP_VER is conditional.

---

*5.2 Script Execution › 5.2.5 Script Verification Flags*

**Theorem 5.2.2** (Block script mask): Every transaction in a block is checked under the same consensus script flags, except when a script-flag exception hash replaces the mask for that block.

*Proof*: `get_block_script_verify_flags_core` takes the block hash, the height, and the network. It does not take the transaction. The two mainnet exception hashes and the one testnet exception hash are the only replacements.

---

*5.3 Block Validation › 5.3.2 Transaction Application Equivalence*

**Theorem 5.3.2** (ApplyTransaction Equivalence): The functions `apply_transaction` and `apply_transaction_with_id` produce identical results:

$$\forall tx \in \mathcal{TX}, us \in \mathcal{US}, h \in \mathbb{N}:$$
$$\text{ApplyTransaction}(tx, us, h) = \text{ApplyTransactionWithId}(tx, \text{CalculateTxId}(tx), us, h)$$

*Proof*: Both functions apply identical UTXO set transformations. The sole difference is the source of the transaction identifier: $\text{ApplyTransaction}$ computes $\text{CalculateTxId}(tx)$ internally, while $\text{ApplyTransactionWithId}$ accepts it as argument. The outputs are identical by structural induction on the transaction application steps.

---

*5.3 Block Validation › 5.3.2 Transaction Application Equivalence*

**Corollary 5.3.2.1**: Transaction application is deterministic and side-effect-free, regardless of which function is used.

---

*5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate transaction ids*

**Theorem 5.4.1** (BIP30 Uniqueness): Except for those two blocks, a transaction whose id still has an unspent output is not a valid block.

*Proof*: If $\text{txid}(tx)$ still has an unspent output in $us$ and $(h, id) \notin \text{BIP30Repeat}$, then $\text{BIP30Check} = \text{invalid}$.

After the height-in-coinbase rule, a chain whose block at that activation has the known hash cannot create a new duplicate until a pre-activation coinbase carries an indicated height of 1,983,702 or greater. The check is mandatory again from that height. Skipping the lookup is allowed only inside that window, and only on that chain.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Theorem 5.4.2** (BIP34 Height Consistency): BIP34 ensures that coinbase transactions encode the correct block height.

*Proof*: For any block $b$ at height $h \geq H_{34}$, if the coinbase transaction $tx$ does not encode height $h$ in its scriptSig, then $\text{BIP34Check}(b, h) = \text{invalid}$, preventing block acceptance. This ensures that all blocks after activation height have consistent height encoding.

**Formula** (**F_BIP34PreActivationPass**):
$$result == 1$$

When `bip34_active == 0` (fork inactive), the coinbase-height check always passes (returns 1). The full property $\forall b, n : h < H_{34}(n) \implies \text{BIP34Check}(b, h) = \text{valid}$ is stated in prose; the Z3-verifiable guard is the postcondition under `requires(bip34_active == 0)`.

**Formula** (**F_BIP34SmallHeightOpcode**):
$$result == 80 + height$$

Heights 1 through 16 are one opcode. `OP_1` is `0x51` and `OP_16` is `0x60`, which is `0x50 + height`.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Theorem 5.4.3** (BIP66 Strict DER Enforcement): A signature that is checked against a key after activation height is strictly DER-encoded. `OP_CHECKMULTISIG` does not look at a signature it never reaches.

*Proof*: For a signature that is checked against a key at height $h \geq H_{66}$, if $\neg \text{IsStrictDER}(sig)$, then $\text{BIP66Check}(sig, h) = \text{invalid}$ and the script fails. A signature the check never reaches is not part of that rule.

**Formula** (**F_BIP66ActivationBelow**):
$$result == 1$$

Below height 363,725, `check_bip66_network` returns true for every signature.

**Formula** (**F_BIP66ActivationAt**):
$$result == strict_der$$

At height 363,725 and above, `check_bip66_network(sig)` equals `is_strict_der(sig)`.

**Formula** (**F_StrictDERSoundness**):
$$result == 0$$

`is_strict_der` is true only when every clause holds: length in 9..=73, `s[0] == 0x30`, `s[1] == len - 3`, both integer tags are `0x02`, neither integer's first byte has the high bit set, neither integer has an unnecessary leading zero, and the lengths sum to `n`. A failed clause makes the result 0.

**Formula** (**F_NonDerAbortsScript**):
$$result == 0$$

After activation, a non-empty signature that fails `IsStrictDER` aborts the script. An empty signature does not: it pushes the empty vector and execution continues. A signature that is strict DER and simply does not verify also continues.

---

*5.4 BIP Validation Rules › 5.4.4 BIP90: Block Version Enforcement*

**Theorem 5.4.4** (BIP90 Version Enforcement): BIP90 ensures blocks use appropriate versions based on activation heights.

*Proof*: For any block header $h$ at height $height$, if $version < \text{MinVersion}(height)$, then $\text{BIP90Check}(h, height) = \text{invalid}$, preventing block acceptance. This ensures that blocks after each BIP activation use the correct minimum version, simplifying activation logic.

**Formula** (**F_BIP90PreActivationPass**):
$$result == 1$$

Before BIP90 activation (fork not yet active), all blocks pass the version enforcement check regardless of version number.

---

---

*5.4 BIP Validation Rules › 5.4.5 BIP147: NULLDUMMY Enforcement*

**Theorem 5.4.5** (BIP147 NULLDUMMY Enforcement): When `SCRIPT_VERIFY_NULLDUMMY` is set, the extra stack element under the `OP_CHECKMULTISIG` or `OP_CHECKMULTISIGVERIFY` signatures is zero-length. The opcode is the same check.

*Proof*: The interpreter pops $n$, the $n$ keys, $m$, and the $m$ signatures, then requires the next element to be empty. The flag is off before BIP147, so a non-empty dummy passes. The same check applies to a redeem script and a witness script.

**Formula** (**F_BIP147PreActivationPass**):
$$result == 1$$

Before BIP147 activation (fork not yet active), all CHECKMULTISIG operations pass the null-dummy check regardless of the dummy element's content.

---

*5.4 BIP Validation Rules › 5.4.5 BIP147: NULLDUMMY Enforcement*

**Theorem 5.4.5.1** (OP_CHECKMULTISIG CScriptNum Requirement): OP_CHECKMULTISIG must use CScriptNum decoding for $m$ and $n$ values.

$$\forall stack \in \mathcal{ST}: \text{OP_CHECKMULTISIG}(stack) \text{ uses } n = \text{DecodeCScriptNum}(stack[|stack|-1]) \land m = \text{DecodeCScriptNum}(stack[|stack| - n - 2])$$

*Proof*: From the definition of $\text{DecodeCScriptNum}$, OP_CHECKMULTISIG parameters use CScriptNum decoding. This allows empty byte arrays to be interpreted as 0, which is required for certain edge cases (e.g., block 299,917). Raw byte parsing would reject empty arrays, but CScriptNum correctly decodes them to 0.

---

---

*5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)*

**Theorem 5.4.6.1** (CTV Determinism): Template hash is deterministic:

$$\forall tx \in \mathcal{TX}, i \in \mathbb{N} : \text{TemplateHash}(tx, i) \text{ is unique and deterministic}$$

*Proof*: By construction, $\text{TemplateHash}$ uses SHA256, which is a deterministic cryptographic hash function. Given the same transaction structure and input index, the template preimage is identical, producing the same hash.

---

*5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)*

**Theorem 5.4.6.2** (CTV Uniqueness): Different transactions produce different template hashes with overwhelming probability:

$$\forall tx_1, tx_2 \in \mathcal{TX}, tx_1 \neq tx_2 : P(\text{TemplateHash}(tx_1, i) = \text{TemplateHash}(tx_2, i)) \approx 2^{-256}$$

*Proof*: SHA256 is a cryptographic hash function with collision resistance. The probability of two different transactions producing the same template hash is approximately $2^{-256}$, which is negligible.

---

*5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)*

**Theorem 5.4.6.3** (CTV Input-Specific): Template hash depends on input index:

$$\forall tx \in \mathcal{TX}, i_1, i_2 \in \mathbb{N}, i_1 \neq i_2 : \text{TemplateHash}(tx, i_1) \neq \text{TemplateHash}(tx, i_2)$$

*Proof*: The input index $i$ is included in the template preimage. Since $i_1 \neq i_2$, the preimages differ, and by the collision resistance of SHA256, the hashes must differ.

---

*5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)*

**Theorem 5.4.6.4** (CTV ScriptSig Independence): Template hash does not depend on scriptSig:

$$\forall tx_1, tx_2 \in \mathcal{TX}, i \in \mathbb{N} : (\text{Structure}(tx_1) = \text{Structure}(tx_2) \land tx_1.\text{inputs}[i].\text{scriptSig} \neq tx_2.\text{inputs}[i].\text{scriptSig}) \implies \text{TemplateHash}(tx_1, i) = \text{TemplateHash}(tx_2, i)$$

Where $\text{Structure}(tx)$ includes all fields except scriptSig.

*Proof*: By construction, scriptSig is not included in the template preimage. Therefore, changes to scriptSig do not affect the template hash, allowing the same template to be satisfied by different scriptSigs.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Theorem 5.4.7.1** (Locktime Encoding Round-Trip): Locktime encoding and decoding are inverse operations:

$$\forall lt \in \mathbb{N}_{32}: \text{DecodeLocktime}(\text{EncodeLocktime}(lt)) = lt$$

*Proof*: By construction, the encoding uses minimal little-endian representation and decoding reconstructs the value from the byte string. Byte-string encode/decode is not a Z3 arithmetic obligation.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Theorem 5.4.7.2** (Locktime Type Determination Correctness): Locktime type determination is correct:

$$\forall lt \in \mathbb{N}_{32}: \text{LocktimeType}(lt) = \begin{cases}
\text{BlockHeight} & \text{if } lt < 500000000 \\
\text{Timestamp} & \text{otherwise}
\end{cases}$$

*Proof*: The threshold $500000000$ separates block heights from timestamps. This is proven by blvm-spec-lock formal verification of **F_LocktimeTypeIsHeight** and **F_LocktimeTypeIsTimestamp**.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Theorem 5.4.7.3** (CLTV Type Matching Requirement): CLTV requires matching locktime types:

$$\forall tx \in \mathcal{TX}, lt \in \mathbb{N}_{32}: \text{BIP65Check}(tx, i, lt, h) = \text{valid} \implies \text{LocktimeType}(tx.\text{lockTime}) = \text{LocktimeType}(lt)$$

*Proof*: If the types do not match, $\text{BIP65Check}$ returns $\text{invalid}$. This is proven by blvm-spec-lock formal verification of **F_BIP65RejectsTypeMismatch** and **F_BIP65RejectsTypeMismatchReverse**.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Theorem 5.4.7.4** (CLTV locktime ordering): Valid CLTV requires transaction locktime at least the stack value.

$$\forall tx \in \mathcal{TX}, lt \in \mathbb{N}_{32}: \text{BIP65Check}(tx, i, lt, h) = \text{valid} \implies tx.\text{lockTime} \geq lt$$

*Proof*: Matches BIP65: the script fails when the stack locktime exceeds `tx.lockTime`.

**Formula** (**F_BIP65Passes**):
$$result == true$$

When both locktimes are block heights ($tx\_locktime < 500{,}000{,}000$ and $stack\_locktime < 500{,}000{,}000$), so their types match, and transaction locktime meets the script minimum ($tx\_locktime \geq stack\_locktime$), CLTV validation passes. $(tx\_locktime, stack\_locktime) = (0, 0)$ with matching types is valid on mainnet (block 659901).

**Formula** (**F_BIP65PassesTimestamp**):
$$result == true$$

Symmetric to F_BIP65Passes for the timestamp domain: when transaction locktime is a timestamp ($tx\_locktime \geq 500{,}000{,}000$), stack locktime is also a timestamp ($stack\_locktime \geq 500{,}000{,}000$), and $tx\_locktime \geq stack\_locktime$ — CLTV validation passes. Both locktimes share the same type, satisfying the type-match guard; the value comparison passes by the `requires`.

**Formula** (**F_BIP65PassesZeroZero**):
$$result == true$$

$(tx\_locktime, stack\_locktime) = (0, 0)$: types match (both height) and
$0 \geq 0$. BIP65Check passes. Mainnet block 659901. There is no `tx.lockTime != 0` guard.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Theorem 5.4.8.1** (CSFS Tapscript Restriction): CSFS is only available in Tapscript:

$$\forall msg, pk, sig \in \mathbb{S}, h \in \mathbb{N}: \text{BIP348Check}(msg, pk, sig, h) = \text{valid} \implies \text{SigVersion} = \text{Tapscript}$$

*Proof*: By construction, CSFS opcode handler checks that $\text{SigVersion} = \text{Tapscript}$ before processing. This ensures CSFS is only used in the Tapscript execution context, maintaining security boundaries.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Theorem 5.4.8.2** (CSFS Zero Pubkey Rejection): Zero-length pubkeys always fail:

$$\forall msg, sig \in \mathbb{S}, h \in \mathbb{N}: |pk| = 0 \implies \text{BIP348Check}(msg, pk, sig, h) = \text{invalid}$$

*Proof*: By construction, if $|pk| = 0$, the check immediately returns $\text{invalid}$ regardless of message or signature. This prevents degenerate cases and ensures proper key validation.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Theorem 5.4.8.3** (CSFS Empty Signature Handling): Empty signatures push empty vector and continue:

$$\forall msg, pk \in \mathbb{S}, h \in \mathbb{N}: |sig| = 0 \implies \text{BIP348Check}(msg, pk, sig, h) = \text{valid} \land \text{StackPush}(\emptyset)$$

*Proof*: By construction, if $|sig| = 0$, the check returns $\text{valid}$ and pushes an empty vector to the stack. This matches OP_CHECKSIG behavior and allows scripts to handle optional signatures.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Theorem 5.4.8.4** (CSFS BIP 340 Verification): CSFS uses BIP 340 Schnorr signature verification:

$$\forall msg, pk, sig \in \mathbb{S}, h \in \mathbb{N}: \text{BIP348Check}(msg, pk, sig, h) = \text{valid} \land |pk| = 32 \land |sig| = 64 \implies \text{VerifySchnorr}(msg, pk, sig) = \text{true}$$

*Proof*: From the definition of $\text{BIP348Check}$, a 32-byte public key and a 64-byte signature are valid only when $\text{VerifySchnorr}(msg, pk, sig)$ is true. $\text{VerifySchnorr}$ requires those lengths and $\text{SchnorrVerify}(\text{SHA256}(msg), pk, sig)$.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Theorem 5.4.8.5** (CSFS Unknown Pubkey Type): Unknown pubkey types (non-32-byte) succeed:

$$\forall msg, sig \in \mathbb{S}, pk \in \mathbb{S}, h \in \mathbb{N}: |pk| \neq 32 \land |pk| > 0 \implies \text{BIP348Check}(msg, pk, sig, h) = \text{valid}$$

*Proof*: By construction, if $|pk| \neq 32$ and $|pk| > 0$, the check returns $\text{valid}$ without verification. This allows future extensions while maintaining backward compatibility.

**Formula** (**F_CSFSZeroPubkeyInvalid**):
$$result == false$$

When the public key has zero length ($|pk| = 0$), CSFS always returns invalid. The zero-pubkey check fires before any signature check.

**Formula** (**F_CSFSUnknownPubkeyValid**):
$$result == true$$

When the public key length is neither 0 nor 32 ($|pk| > 0 \land |pk| \neq 32$), $\text{BIP348Check}$ returns valid and does not verify a signature.

**Formula** (**F_CSFSEmptySigValid**):
$$result == true$$

When the signature is empty ($|sig| = 0$) and the pubkey is non-zero ($|pk| > 0$), CSFS always returns valid and pushes an empty vector. This matches OP_CHECKSIG behavior for scripts with optional signatures.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Corollary 5.4.1** (BIP Activation Consistency): All BIP validation rules are enforced consistently across the network after their respective activation heights, ensuring consensus compatibility.

*Proof*: Each BIP validation rule $P$ has an activation height $H_P$ such that for all blocks $b$ at height $h \geq H_P$, $P(b) = \text{valid}$ is required. Since all nodes enforce the same activation heights, consensus is maintained.

---

---

*5.5 Sequence Locks (BIP68)*

**Theorem 5.5.1** (Sequence Lock Arithmetic Safety): Sequence lock calculations never overflow for valid inputs:

$$\forall tx \in \mathcal{TX}, ph \in [\mathbb{N}], seq \in \mathbb{N}_{32}:$$
$$\text{CalculateSequenceLocks}(tx, f, ph, rh) \text{ does not overflow}$$

*Proof*: The locktime value is 16 bits (**F_SequenceLockTimeMask**). Time scaling is **F_SequenceTimeEncoding**. Height addition $ph + lock - 1$ for a single height-based input is proven by blvm-spec-lock formal verification of **F_SequenceLockHeightAdd**.

---

*5.5 Sequence Locks (BIP68)*

**Theorem 5.5.2** (Sequence Lock Correctness): Sequence locks correctly enforce relative locktime:

$$\forall tx \in \mathcal{TX}, ph \in [\mathbb{N}]:$$
$$\text{EvaluateSequenceLocks}(h, t, \text{CalculateSequenceLocks}(tx, f, ph, rh)) = \text{true}$$
$$\iff$$
$$\forall i \in tx.\text{inputs}: \text{IsSequenceDisabled}(i.\text{sequence}) \lor \text{LocktimeSatisfied}(i, ph[i], h, t)$$

Where $\text{LocktimeSatisfied}$ checks if the relative locktime constraint is met.

*Proof*: $\text{EvaluateSequenceLocks}$ is the case analysis of disabled / height / time guards. This is proven by blvm-spec-lock formal verification of **F_EvalSeqLocksDisabled**, **F_EvalSeqLocksHeightNotMet**, **F_EvalSeqLocksHeightMet**, **F_EvalSeqLocksTimeNotMet**, **F_EvalSeqLocksTimeMet**, and **F_EvalSeqLocksBothMet**.

**OP_CHECKSEQUENCEVERIFY** (opcode `0xb2`), when the CSV flag is set, reads the same 5-byte signed script number as CLTV. If bit 31 of that non-negative value is set, the opcode succeeds on every transaction version and does not compare input sequences. Otherwise the transaction version is the unsigned 32-bit wire word and must be at least 2. Wire `0xffffffff` and wire `0x80000000` enable CSV. A version below 2 fails the opcode. When that bit is clear and the version is at least 2, the opcode fails when bit 31 of the input's own sequence is set, when the operand and the sequence are not the same kind, and when the operand's value is above the sequence's value.

**Formula** (**F_CsvVersionBelowTwoFails**):
$$result == false$$

When the stack disable bit is clear and the transaction version is less than 2, CSV fails.

## 6. Economic Model

*6.1 Block Subsidy*

**Theorem 6.1.1** (Halving Schedule): For $k < 32$:
$$\text{GetBlockSubsidy}(k \times H + H) =
\left\lfloor \frac{\text{GetBlockSubsidy}(k \times H)}{2} \right\rfloor$$

The equality $\text{GetBlockSubsidy}(h + H) = \text{GetBlockSubsidy}(h) / 2$
holds exactly only when the subsidy at halving $k$ is even. It fails at halvings
$k \in \{9, 12, 13, 14, 15, 16, 18, 25, 27, 29, 32\}$ where truncation discards
a fractional satoshi.

*Proof*: $\text{GetBlockSubsidy}$ uses integer right-shift, so
$\text{GetBlockSubsidy}((k+1) \times H) = \text{INITIAL\_SUBSIDY} \gg (k+1)
= \lfloor (\text{INITIAL\_SUBSIDY} \gg k) / 2 \rfloor$.
When $\text{INITIAL\_SUBSIDY} \gg k$ is odd, floor division discards 0.5 satoshis.

---

*6.1 Block Subsidy*

**Theorem 6.1.2** (Tight Subsidy Zero):
$$\forall h \geq 33 \times H: \text{GetBlockSubsidy}(h) = 0$$

*Proof*: Let $k = \lfloor h/H \rfloor$. Then $h \geq 33 \times H$ implies $k \geq 33$.
$\lfloor 5{,}000{,}000{,}000 / 2^{33} \rfloor = 0$, so
$\text{INITIAL\_SUBSIDY} \gg k = 0$ for every $k \geq 33$. The $k \geq 64$
arm of the definition (and **F_SubsidyZeroAfter64**) is a valid but non-tight
guard for undefined 64-bit shifts.

**Formula** (**F_SubsidyZeroAfter64**):

$$\text{result} = 0$$

Post-condition holds under `requires(height >= HALVING_INTERVAL * 64)`. Full claim: ∀ h ≥ HALVING_INTERVAL × 64, GetBlockSubsidy(h) = 0.

---

*6.2 Total Supply*

**Theorem 6.2.1** (Total Supply Monotonicity): Total supply is monotonically increasing:

$$\forall h_1, h_2 \in \mathbb{N}, h_1 \leq h_2: \text{TotalSupply}(h_1) \leq \text{TotalSupply}(h_2)$$

*Proof*: $\text{GetBlockSubsidy}(i) \geq 0$ (**F_SubsidyPiecewise**), so each added term cannot decrease the sum. This is proven by blvm-spec-lock formal verification of **F_TotalSupplyMonoStep**.

---

*6.2 Total Supply*

**Theorem 6.2.2** (Total Supply Bounded): Total supply never exceeds MAX_MONEY:

$$\forall h \in \mathbb{N}: \text{TotalSupply}(h) \leq \text{MAX\_MONEY}$$

Where $\text{MAX\_MONEY} = 21 \times 10^6 \times C$ is the overflow-guard cap, not the issued supply.

*Proof*: Every subsidy is non-negative and the integer schedule sums to
$2{,}099{,}999{,}997{,}690{,}000$ satoshis (Theorem 6.2.3), which is
$2{,}310{,}000$ satoshis below $\text{MAX\_MONEY}$. Checked arithmetic
prevents overflow. This is proven by blvm-spec-lock formal verification of
**F_TotalSupplyExact**, **F_IssuedSupplyBelowCap**, and first-epoch
**F_TotalSupplyBound**.

---

*6.2 Total Supply*

**Theorem 6.2.3** (Supply Convergence): $\text{TotalSupply}(h)$ is constant for
all $h \geq 33 \times H$ and equals exactly $2{,}099{,}999{,}997{,}690{,}000$
satoshis.

*Proof*: $\text{GetBlockSubsidy}$ uses integer right-shift:
$\text{INITIAL\_SUBSIDY} \gg \lfloor h/H \rfloor$ where
$\text{INITIAL\_SUBSIDY} = 5{,}000{,}000{,}000$ satoshis.
At $k = 33$, $\lfloor 5{,}000{,}000{,}000 / 2^{33} \rfloor = 0$, so all halvings
$k \geq 33$ contribute zero subsidy. The finite integer sum is:

$$\text{TotalSupply}(\infty) = H \sum_{k=0}^{32} \left\lfloor
\frac{\text{INITIAL\_SUBSIDY}}{2^k} \right\rfloor = 2{,}099{,}999{,}997{,}690{,}000
\text{ sat}$$

This is $2{,}310{,}000$ satoshis short of $\text{MAX\_MONEY}$, arising from
accumulated floor truncation across 33 halvings. The real-valued series
$H \times \text{INITIAL\_SUBSIDY} \times 2 = \text{MAX\_MONEY}$ is the
theoretical limit without integer truncation; the actual integer protocol
produces a supply that approaches but does not reach that limit.

---

*6.3 Supply Limit Validation*

**Theorem 6.3.1** (Supply Limit Correctness): The supply limit validation is correct:

$$\forall h \in \mathbb{N}: \text{ValidateSupplyLimit}(h) = \text{valid} \iff \text{TotalSupply}(h) \leq \text{MAX\_MONEY}$$

*Proof*: $\text{ValidateSupplyLimit}$ is defined as that biconditional. The
right-hand side holds by blvm-spec-lock formal verification of
**F_IssuedSupplyBelowCap**, **F_TotalSupplyExact**, and **F_TotalSupplyBound**.

**Note (MAX\_MONEY Roles).** $M_{\max}$ serves two structurally distinct roles.
In §5.1 and §13.3.1 it is an overflow guard: output values and their sums are
checked against $M_{\max}$ to prevent integer overflow in monetary arithmetic.
In $\text{ValidateSupplyLimit}$ it is a supply bound. In this second role it is
a non-binding invariant: the true total issuance ($2{,}099{,}999{,}997{,}690{,}000$
satoshis) is $2{,}310{,}000$ satoshis below $M_{\max}$, so
$\text{ValidateSupplyLimit}(h) = \text{valid}$ for all $h$ unconditionally.
The effective supply ceiling is enforced implicitly by the halving schedule
geometry, not by this predicate.

---

*6.4 Coinbase Detection*

**Theorem 6.4.1** (Coinbase Uniqueness): Each block contains exactly one coinbase transaction:

$$\forall b = (h, txs) \in \mathcal{B}: \sum_{tx \in txs} \text{IsCoinbase}(tx) = 1$$

*Proof*: A valid block's first transaction is the unique coinbase; every later transaction fails $\text{IsCoinbase}$. Block structure is not a Z3 arithmetic obligation.

---

*6.5 Fee Market*

**Theorem 6.5** (Fee Non-Negativity): Transaction fees are always non-negative for valid transactions:

$$\forall tx \in \mathcal{TX}, us \in \mathcal{US}: \text{Fee}(tx, us) \geq 0$$

*Proof*: $\text{Fee}(tx, us) = \sum_{i \in tx.inputs} us(i.prevout).value - \sum_{o \in tx.outputs} o.value$. For a valid transaction, inputs cover outputs. This is proven by blvm-spec-lock formal verification of **F_FeeNonNeg**.

```mermaid
flowchart TD
    A[Transaction Inputs] --> B[Sum Input Values]
    C[Transaction Outputs] --> D[Sum Output Values]
    
    B --> E[Total Input Value]
    D --> F[Total Output Value]
    
    E --> G[Calculate Fee]
    F --> G
    
    G --> H{Fee ≥ 0?}
    H -->|No| I[❌ Invalid: Negative Fee]
    H -->|Yes| J[Calculate Weight]
    
    J --> K[Calculate Fee Rate]
    G --> K
    
    K --> L[Fee Rate = Fee / Weight]
    L --> M[✅ Valid Fee]
    
    style A fill:#e1f5fe
    style C fill:#e1f5fe
    style M fill:#c8e6c9
    style I fill:#ffcdd2
```

## 7. Proof of Work

*7.1 Difficulty Adjustment*

**Theorem 7.1** (Difficulty Adjustment Bounds): The difficulty adjustment is bounded by a factor of 4 in either direction.

*Proof*: Write $\tau_{\mathrm{raw}} = prev_{\text{last}}.\text{time} - prev_{\text{first}}.\text{time}$ and $\tau = \text{ClampTime}(\tau_{\mathrm{raw}})$. By definition of $\text{ClampTime}$, $\tau \in [T_{\text{expected}}/4,\, 4\,T_{\text{expected}}]$. The adjustment ratio $\tau / T_{\text{expected}}$ therefore lies in $[\frac{1}{4},\,4]$, which bounds multiplicative difficulty change across a retarget period.

---

*7.1 Difficulty Adjustment*

**Corollary 7.1**: The difficulty can change by at most a factor of 4 between any two difficulty adjustment periods.

---

*7.1 Difficulty Adjustment*

**Theorem 7.1.1** (Target expansion): Let $bits \in \mathbb{N}$, $e = (bits \gg 24) \land 0xff$, $m = bits \land 0x007fffff$. $m = 0$ expands to $0$. Otherwise the mantissa shifts right by $8(3-e)$ when $e \le 3$ and left by $8(e-3)$ when $e > 3$. The value overflows when $m \neq 0$ and ($e > 34$, or $m > 255$ and $e > 33$, or $m > 65535$ and $e > 32$).

*Proof*: If $m = 0$ the expansion is $0$. If $e \le 3$ the mantissa shifts right by $8(3-e)$ and the result fits in $\mathbb{U}_{256}$. If $m \neq 0$ and ($e > 34$, or $m > 255$ and $e > 33$, or $m > 65535$ and $e > 32$) the left shift does not fit. Otherwise the mantissa shifts left by $8(e-3)$. That shift is at most $248$ bits, and the overflow cases excluded above leave the value inside $\mathbb{U}_{256}$.

---

*7.1 Difficulty Adjustment*

**Theorem 7.1.2** (Difficulty Adjustment Bounds Enforcement): Difficulty adjustment respects maximum and minimum bounds:

$$\forall h \in \mathcal{H}, prev \in \mathcal{H}^*, n \in \text{Network}:$$
$$\text{GetNextWorkRequired}(h, prev, n) \leq \text{MAX\_TARGET}$$

*Proof*: The algorithm clamps compact bits to $\text{MAX\_TARGET}$. It does not reject $0$. This is proven by blvm-spec-lock formal verification of **F_NextWorkClamped**.

---

*7.1 Difficulty Adjustment*

**Theorem 7.1.3** (Halving-Difficulty Grand Cycle). The halving interval $H$ and
the difficulty adjustment interval $D$ are commensurable with ratio $H/D = 625/6$.
Their least common multiple is:

$$\text{lcm}(H, D) = 1{,}260{,}000 \text{ blocks} = 6 \text{ halvings}
= 625 \text{ difficulty epochs}$$

Within each grand cycle, each halving lands exactly $H \bmod D = 336$ blocks
deeper into its difficulty epoch than the previous one, stepping through offsets:

$$\{0,\; 336,\; 672,\; 1{,}008,\; 1{,}344,\; 1{,}680\}$$

and returning to offset 0 at the sixth halving. The mid-epoch displacement of
each halving is therefore not random drift but a deterministic six-phase rotation.

*Proof*: $\gcd(H, D) = \gcd(210{,}000, 2{,}016) = 336$, so
$\text{lcm}(H, D) = H \times D / 336 = 1{,}260{,}000$. The offset of halving $k$
into its difficulty epoch is $(k \times H) \bmod D = (k \times 336) \bmod 2{,}016$,
which cycles with period 6 since $6 \times 336 = 2{,}016 = D$.

---

*7.1 Difficulty Adjustment*

**Theorem 7.1.4** (Retarget Convergence Target). Under constant hash rate,
$\text{GetNextWorkRequired}$ converges to a mean block interval of
$T_{\text{block}} \times D/(D-1) = 600 \times 2016/2015 \approx 600.2978$
seconds, not $T_{\text{block}} = 600$ seconds.

*Proof*: $\text{timeSpan}$ in §7.1 is
$\text{prev\_last}.\text{time} - \text{prev\_first}.\text{time}$ across a
$D$-block window, so it spans $D-1 = 2{,}015$ inter-block intervals
(**F_RetargetIntervalCount**). $T_{\text{expected}} = D \times T_{\text{block}}
= 2{,}016 \times 600$. The adjustment is
$\text{new\_target} = \text{old\_target} \times \text{timeSpan} /
T_{\text{expected}}$. At equilibrium the target is constant, so
$\text{timeSpan} = T_{\text{expected}}$:

$$(D-1) \cdot T = D \cdot T_{\text{block}}
\implies T = 600 \times 2016/2015 \approx 600.2978\,\text{s}.$$

If blocks are exactly $600$ seconds, $\text{timeSpan}/\text{T\_expected}
= 2015/2016 < 1$: the target decreases, difficulty increases, and the
next period is slower. The ratio $600 \times 2015/2016 \approx 599.7024$
is $\text{timeSpan}/D$ at $600$ seconds per block, not the fixed point.
The equilibrium offset from $T_{\text{block}}$ is

$$\Delta t_{\text{halving}} = H \times T_{\text{block}} / (D-1)
= 210{,}000 \times 600 / 2{,}015 \approx 62{,}531 \text{ seconds}
\approx 17.37 \text{ hours}$$

per halving period, and approximately $23.88$ days over the 33-halving
issuance schedule to block $6{,}930{,}000$. This identity is not an
$F_*$ (Z3 is integer).

**Note (BIP94 Scope).** The BIP94 timewarp constraint (testnet4 / $\text{EnforceBIP94}$)
prevents the first block of a new difficulty period from being more than
$\text{MAX\_TIMEWARP} = 600$ seconds earlier than the last block of the previous
period. That is independent of the $D-1$ interval bias in Theorem 7.1.4.
BIP94 addresses intentional backward manipulation of the period-start timestamp;
Theorem 7.1.4 describes the unintentional pull toward intervals slightly
longer than $T_{\text{block}}$. BIP54 (§5.4.9) is the related mainnet-cleanup
rule on period boundaries.

---

*7.1 Difficulty Adjustment*

**Theorem 7.2** (Difficulty Convergence): Under constant hash rate, difficulty
converges to the fixed point of Theorem 7.1.4
($T_{\text{block}} \times D/(D-1) = 600 \times 2016/2015$), not to
$T_{\text{block}} = 600$.

*Proof*: Immediate from Theorem 7.1.4.

## 8. Security Properties

*8.1 Economic Security*

**Theorem 8.1** (Coins and issued supply): At height $h$ the sum of coin values is at most $\text{TotalSupply}(h)$. On the main chain it is less. The genesis coinbase is not a coin. Two later coinbases overwrote earlier ones of the same id. A coinbase may claim less than the subsidy plus fees (`BLK-006`). An output that can never be spent is not a coin.

**VerifyUtxoSupply**: $\mathcal{US} \times \mathbb{N} \rightarrow \{\text{true}, \text{false}\}$

$$\text{VerifyUtxoSupply}(us, h) = \text{true} \iff \text{TotalSupply}(h) \in [0, \text{MAX\_MONEY}] \land (\forall utxo \in us:\ utxo.\text{value} \in [0, \text{MAX\_MONEY}]) \land \sum_{utxo \in us} utxo.\text{value} \leq \text{TotalSupply}(h)$$

The sum uses a checked addition. Overflow is false. This is a debug check. It does not reject a block.

*Proof*: The equality with $\text{TotalSupply}(h)$ is not the claim.

**Base case**: At height 0 the genesis coinbase is not a coin, so the sum of coins is not $\text{TotalSupply}(0)$.

**Inductive step**: Assume the sum of coins at height $h-1$ is at most $\text{TotalSupply}(h-1)$.

1. **Non-coinbase transactions**: The fee is the difference between the inputs and the outputs. That difference was already in the set. It is not a new issue of supply.

2. **Coinbase transaction**: The coinbase adds at most the subsidy plus those fees (`BLK-006`). The fees were already in the previous sum, so the net addition is at most $\text{GetBlockSubsidy}(h)$.

The main chain is short of $\text{TotalSupply}(h)$ for the four reasons in the theorem. The fees are not added a second time.

---

*8.1 Economic Security*

**Theorem 8.2** (Issued Supply After Halving 33): The total supply is constant for all
$h \geq 33 \times H$ (block 6,930,000) and equals exactly
$2{,}099{,}999{,}997{,}690{,}000$ satoshis ($20{,}999{,}999.9769$ BTC).

*Proof*: From Theorem 6.2.3. The integer right-shift semantics of
$\text{GetBlockSubsidy}$ cause the subsidy to reach zero at halving 33, not
halving 64. The real-valued approximation
$100 \times C \times (1 - 2^{-64})$ overstates the supply and describes a
hypothetical non-integer protocol; it does not describe Bitcoin.
The shortfall of $2{,}310{,}000$ satoshis from $\text{MAX\_MONEY}$ is permanent
and cannot be recovered.

---

*8.3 Cryptographic Security*

**Theorem 8.3** (Signature Security): Assuming the [discrete logarithm problem](https://en.wikipedia.org/wiki/Discrete_logarithm) is hard in the secp256k1 group, signature forgery is computationally infeasible.

*Proof*: This follows directly from the security of [ECDSA](https://tools.ietf.org/html/rfc6979) with [secp256k1](https://www.secg.org/sec2-v2.pdf). Any successful signature forgery would imply a solution to the discrete logarithm problem in the secp256k1 group, which is believed to be computationally infeasible.

---

*8.3 Cryptographic Security*

**Theorem 8.4** (Script Execution Bounds): Script execution is bounded in time and space.

*Proof*: From the script limits:
- Maximum script size: $L_{script} = 10,000$ bytes for Base and WitnessV0. A Tapscript is not held to this limit.
- Maximum operations: $L_{ops} = 201$ for Base and WitnessV0. A Tapscript is not held to this cap.
- Maximum combined stack and altstack size: $L_{stack} = 1,000$ (where $|stack| + |altstack| \leq L_{stack}$)

For Base and WitnessV0, each operation takes constant time and the combined stack and altstack size is bounded, so script execution is [$O(L_{ops}) = O(1)$](https://en.wikipedia.org/wiki/Big_O_notation) in the worst case.

---

*8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot*

**Theorem 8.4.1** (ComputeMerkleRoot Uniqueness): For fixed input $H$, $\text{ComputeMerkleRoot}(H)$ is uniquely determined.

*Proof*: Each step is deterministic; the algorithm terminates when $|L_i| = 1$.

---

*8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot*

**Theorem 8.5** (Merkle Tree Integrity): The [merkle root](https://en.wikipedia.org/wiki/Merkle_tree) commits to all transactions in the block.

*Proof*: The merkle root is computed as:
$$\text{MerkleRoot}(txs) = \text{ComputeMerkleRoot}(\{\text{Hash}(tx) : tx \in txs\})$$

Any change to any transaction would result in a different merkle root, assuming [SHA-256](https://en.wikipedia.org/wiki/SHA-2) is [collision-resistant](https://en.wikipedia.org/wiki/Collision_resistance).

---

*8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot*

**Theorem 8.6** (Merkle Tree Malleability): Bitcoin's merkle tree implementation is vulnerable to [CVE-2012-2459](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2012-2459).

*Proof*: The vulnerability occurs when the number of hashes at a given level is odd, causing the last hash to be duplicated. This can result in different transaction lists producing the same merkle root. The implementation mitigates this by detecting when identical hashes are hashed together and treating such blocks as invalid.

---

*8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot*

**Corollary 8.1**: The merkle tree provides cryptographic commitment to transaction inclusion but requires additional validation to prevent malleability attacks.

---

*8.5 Deterministic Properties*

**Theorem 8.5.1** (Proof of Work Determinism): Proof of work validation is deterministic:

$$\forall h \in \mathcal{H}: \text{CheckProofOfWork}(h) \text{ is deterministic}$$

*Proof*: The function uses only the block header and SHA256. Same header, same digest. Hash determinism is not a Z3 arithmetic obligation.

---

*8.5 Deterministic Properties*

**Theorem 8.5.2** (Transaction Application Determinism): Transaction application is deterministic:

$$\forall tx \in \mathcal{TX}, us \in \mathcal{US}, h \in \mathbb{N}:$$
$$\text{ApplyTransaction}(tx, us, h) \text{ is deterministic}$$

*Proof*: Transaction application uses only the transaction, UTXO set, and height. UTXO insert/remove is not a Z3 arithmetic obligation.

---

*8.5 Deterministic Properties*

**Theorem 8.5.3** (Block Connection Determinism): Block connection is deterministic:

$$\forall b \in \mathcal{B}, us \in \mathcal{US}, h \in \mathbb{N}:$$
$$\text{ConnectBlock}(b, us, h) \text{ is deterministic}$$

*Proof*: Block connection applies transactions deterministically and performs deterministic validation checks. This ensures all nodes reach the same consensus state.

## 10. Network Protocol

*10.1 Message Types › 10.1.1 Message Header Parsing*

**Theorem 10.1.1** (Message Size Bounds): Valid messages satisfy $24 \leq |data|$ and a payload of at most 4,000,000 bytes.

---

*10.1 Message Types › 10.1.1 Message Header Parsing*

**Theorem 10.1.2** (Checksum Rejection): $\text{checksum} \neq \text{CalculateChecksum}(\text{payload}) \implies \text{ParseMessage}(data) = \text{error}$

---

*10.2 Connection Management › 10.2.1 Handshake Invariants*

**Theorem 10.2.1** (Handshake Ordering): Version must be received before VerAck can be sent. This ensures proper connection establishment and prevents protocol violations.

## 11. Advanced Features

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Theorem 11.1.1** (Weight Formula Equivalence):
$$3 \times |\text{non-witness}| + |\text{total}|
= 4 \times |\text{non-witness}| + |\text{witness}|$$

*Proof*: $|\text{total}| = |\text{non-witness}| + |\text{witness}|$, so
$3B + (B+W) = 4B + W$. The first form is how a legacy block of $n$ bytes
maps to the weight cap ($4n$). The second states the pricing: non-witness
bytes cost 4 weight units, witness bytes cost 1.

**Formula** (**F_WeightEquiv**):
$$result == 4 * base + wit$$

Under $total = base + wit$, when $0 \leq base \leq W_{max}$ and $0 \leq wit \leq W_{max}$, $3 \times base + total = 4 \times base + wit$. **F_WeightToVSizeFloor** / **F_WeightToVSizeCeiling**
are a different claim.

---

*11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)*

**Theorem 11.1.2** (Nested SegWit SigVersion): P2WSH-in-P2SH and P2WPKH-in-P2SH witness validation uses $\text{SigVersion} = \text{WitnessV0}$ and BIP143 sighash. $\text{SCRIPT\_VERIFY\_WITNESS\_PUBKEYTYPE}$ ($0x8000$) is the policy rule that a v0 witness public key be compressed. It is not a block flag, and it does **not** select Tapscript semantics for nested SegWit v0 spends.

*Proof*: Witness program validation dispatches v0 programs to WitnessV0 regardless of WITNESS_PUBKEYTYPE; Tapscript applies only to v1 P2TR witness programs (BIP341).

**Formula** (**F_NestedRedeemPushCanonical**):
$$result == false$$

The scriptSig of a nested witness spend is the canonical push of the redeem script and nothing else. A 22-byte or 34-byte redeem uses a direct push. `OP_PUSHDATA1` of that redeem fails.

---

*11.1 Segregated Witness (SegWit) › 11.1.9 BIP143 Witness Sighash (ComputeWitnessSignatureHash)*

**Theorem 11.1.4** (BIP143 Sighash Determinism): For fixed $(tx, i, scriptCode, amount, type)$, $\text{ComputeWitnessSignatureHash}$ is uniquely determined.

*Proof*: Preimage is deterministic from inputs; SHA256d is deterministic. Thus the hash is unique.

---

*11.1 Segregated Witness (SegWit) › 11.1.9.1 DeriveWitnessScriptCode (BIP143 scriptCode)*

**Theorem 11.1.3** (P2WPKH scriptCode): Using the raw 22-byte witness program as BIP143 scriptCode for P2WPKH is incorrect; implementations must expand to the P2PKH script above.

*Proof*: For a 22-byte program, $\text{DeriveWitnessScriptCode}$ is the 25-byte script above, not the program. $\text{ComputeWitnessSignatureHash}$ commits to that $\text{scriptCode}$.

---

*11.2 Taproot › 11.2.1 Taproot Script Validation*

**Theorem 11.2.1** (Taproot Empty ScriptSig): Taproot transactions require empty scriptSig for all inputs spending P2TR outputs.

*Proof*: Taproot validation happens entirely through witness data (key path or script path). The scriptPubKey `OP_1 <32-byte-hash>` is not executable as a script, so scriptSig must be empty. If scriptSig is non-empty, validation fails before witness processing. The same output is spent under the block script mask. Height 709,632 is not that gate.

**Formula** (**F_TaprootOutputScriptLengthInvalid**):
$$result == false$$

When the scriptPubKey is not exactly 34 bytes, IsTaprootOutput always returns false. The P2TR format requires $|spk| = 34$ (1 byte OP_1 + 1 byte push + 32 bytes key).

---

*11.2 Taproot › 11.2.3 Taproot Script Path*

**Theorem 11.2.2** (Script Merkle Root Uniqueness): For fixed script $s$, proof $proof$, and leaf version $v$, $\text{ComputeScriptMerkleRoot}(s, proof, v)$ is uniquely determined.

*Proof*: TapLeafHash and TapBranchHash are deterministic cryptographic hash functions. The iterative construction processes each proof element in order; sibling ordering is fixed by lexicographic comparison. Thus the computation is deterministic and produces a unique 32-byte root.

---

*11.2 Taproot › 11.2.7 Tapscript Signature Hash (BIP 342)*

**Theorem 11.2.3** (Tapscript Sighash Uniqueness): For fixed transaction $tx$, input index $i$, UTXO data $us$, tapscript $s$, leaf version $v$, codesep position $\text{codesep}$, and sighash type $type$, $\text{ComputeTapscriptSignatureHash}(tx, i, us, s, v, \text{codesep}, type)$ is uniquely determined.

*Proof*: SigMsg is deterministic from $(tx, i, us, type)$ when a hash is returned. The three extension fields are appended after that message. They are not part of the key-path message. TapLeafHash is deterministic. TaggedHash is a deterministic cryptographic hash, so each successful call produces one 32-byte hash. SIGHASH_SINGLE with no output at index $i$ is not one of those calls: it returns no hash, for both this function and $\text{ComputeTaprootSignatureHash}$.

**Formula** (**F_TapscriptSighashSingleMissingOutput**):
$$result == false$$

When $output\_type = 3$, $n\_outputs \geq 0$ and $input\_index \geq n\_outputs$, no tapscript signature hash is produced.

---

*11.4 UTXO Commitments*

**Theorem 11.4.1** (Consensus Threshold Correctness): Consensus threshold calculation using integer arithmetic is correct:

$$\forall cs \in [\mathcal{UC}], t \in [0,1]:$$
$$\text{FindConsensus}(cs, t) = c \iff \lceil |cs| \times t \rceil \text{ peers agree on } c$$

*Proof*: The threshold is $required = \lceil |cs| \times t \rceil$ in integer arithmetic. The $\forall$ over rational $t$ and floating-point $\epsilon$ is not a Z3 integer obligation.

---

*11.4 UTXO Commitments*

**Theorem 11.4.2** (Integer Threshold Correctness): Integer threshold calculation correctly implements consensus thresholds:

$$\forall n \in \mathbb{N}, t \in [0,1]:$$
$$required = \lceil n \times t \rceil \implies \forall agreement \in \mathbb{N}:$$
$$(agreement \geq required \implies \frac{agreement}{n} \geq t - \epsilon) \land$$
$$(agreement < required \implies \frac{agreement}{n} < t + \epsilon)$$

Where $\epsilon$ is floating-point precision error (typically $< 10^{-15}$).

*Proof*: Ceiling of an integer product errs toward a larger $required$. The floating-point $\epsilon$ bound is not a Z3 integer obligation.

---

*11.4 UTXO Commitments*

**Theorem 11.4.3** (Commitment Verification): UTXO commitments can be verified without full UTXO set:

$$\forall us \in \mathcal{US}, uc = \text{GenerateCommitment}(us, bh, h):$$
$$\text{VerifyCommitment}(uc, merkle\_proof, outpoint, utxo) = \text{valid}$$
$$\iff$$
$$utxo \in us \land us[\text{outpoint}] = utxo$$

*Proof*: By construction, the Merkle tree provides cryptographic commitment. A Merkle proof for a specific outpoint can verify inclusion without revealing the entire UTXO set.

## 13. Engineering-Specific Edge Cases

*13.3 Engineering Invariants › 13.3.2 Serialization/Deserialization Correctness*

**Theorem 13.3.2.1** (Serialization Round-Trip Correctness): Serialization and deserialization are inverse operations:

$$\forall x \in \mathcal{D}: \text{deserialize}(\text{serialize}(x)) = x$$

Where $\mathcal{D}$ is the domain of serializable data structures (block headers, transactions, etc.).

*Proof*: Wire fields are encoded in a fixed little-endian / VarInt layout that decode inverts. Byte-string round-trip is not a Z3 arithmetic obligation.

---

*13.3 Engineering Invariants › 13.3.2 Serialization/Deserialization Correctness*

**Theorem 13.3.2.2** (Serialization Determinism): Serialization is deterministic:

$$\forall x \in \mathcal{D}: \text{serialize}(x) \text{ is deterministic (same input always produces same output)}$$

*Proof*: Serialization uses only the input structure and fixed encoding rules. Determinism of a byte encoder is not a Z3 arithmetic obligation.

---

*13.3 Engineering Invariants › 13.3.5 Integration Proofs*

**Theorem 13.3.5.1** (CLTV locktime type): The boundary at $500{,}000{,}000$ is the CLTV type rule. It is not the kind of a relative lock.

$$\forall lt \in \mathbb{N}_{32}: \text{DecodeLocktime}(\text{EncodeLocktime}(lt)) = lt$$

*Proof*: Below $500{,}000{,}000$ the type is a block height, and at or above it the type is a timestamp. That determination is proven by blvm-spec-lock formal verification of **F_LocktimeTypeIsHeight** and **F_LocktimeTypeIsTimestamp**. Encode/decode round-trip is not a Z3 arithmetic obligation. A relative lock's kind is bit 22 (`CTX-002`).

**Formula** (**F_LocktimeTypeIsHeight**):
$$result \geq 0$$

Headroom below the block-height/timestamp boundary: $result = 500{,}000{,}000 - lt \geq 0$ when $0 \leq lt < 500{,}000{,}000$. Establishes that a locktime value in the block-height range has non-negative distance from the threshold.

**Formula** (**F_LocktimeTypeIsTimestamp**):
$$result \geq 0$$

Excess above the block-height/timestamp boundary: $result = lt - 500{,}000{,}000 \geq 0$ when $500{,}000{,}000 \leq lt < 2^{32}$. Establishes that a locktime value in the timestamp range has non-negative distance above the threshold.

---

*13.3 Engineering Invariants › 13.3.5 Integration Proofs*

**Theorem 13.3.5.2** (Locktime/Script Integration): Locktime validation integrates correctly with script execution:

$$\forall tx \in \mathcal{TX}, script \in \mathcal{SC}, lt \in \mathbb{N}_{32}:$$
$$\text{ExecuteScript}(script, tx, lt) \text{ uses consistent locktime validation}$$

*Proof*: Script CLTV uses the same $\text{BIP65Check}$ as transaction locktime. This is proven by blvm-spec-lock formal verification of **F_BIP65Passes**, **F_BIP65PassesZeroZero**, **F_BIP65PassesTimestamp**, **F_BIP65RejectsTypeMismatch**, **F_BIP65RejectsTypeMismatchReverse**, **F_BIP65RejectsValueTooLow**, and **F_BIP65RejectsTimestampValueTooLow**.

---

*13.3 Engineering Invariants › 13.3.5 Integration Proofs*

**Theorem 13.3.5.3** (Economic/Block Integration): Economic rules integrate correctly with block validation:

$$\forall b \in \mathcal{B}, h \in \mathbb{N}:$$
$$\text{ConnectBlock}(b, us, h) \text{ enforces economic invariants (subsidy, fees, supply limits)}$$

*Proof*: ConnectBlock applies subsidy, fee, and supply checks. Those checks are proven by blvm-spec-lock formal verification of **F_SubsidyZeroAfter33**, **F_FeeNonNeg**, and **F_TotalSupplyBound**.

---
