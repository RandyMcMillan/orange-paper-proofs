# Formulas

## Index of Formulas

- *5. State Transition Functions › 5.1 Transaction Validation*<br>
  **F_NoDuplicateInputs**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.1 Transaction Validation*<br>
  **F_InputSumWithinMaxMoney**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*<br>
  **F_FindAndDelete**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0dc1145f87a2b61555aa3d7f1f9498e35fa87f14170658c69b467f86d8452665-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0dc1145f87a2b61555aa3d7f1f9498e35fa87f14170658c69b467f86d8452665-light.png" alt="\text{FindAndDelete}(script, \text{SerializePush}(sig)) == \text{RemoveExactPush}(script, \text{SerializePush}(sig))" width="258" height="59" align="middle"></picture>
- *5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*<br>
  **F_SighashBase**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b825b7d6f06efb9881d3249291ae47a9c29579a4919f168e67c7aa3c8f43fa51-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b825b7d6f06efb9881d3249291ae47a9c29579a4919f168e67c7aa3c8f43fa51-light.png" alt="\forall byte: \text{SighashBase}(byte) = byte \% 32" width="264" height="20" align="middle"></picture>
- *5. State Transition Functions › 5.2 Script Execution*<br>
  **F_CheckMultisigCountsPubkeys**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.2 Script Execution*<br>
  **F_FalseResultEmpty**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.2 Script Execution › 5.2.2 Signature Operation Counting*<br>
  **F_SigopCountPushOpcode**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/03c0994c9054f193490d0765f28f80456004179bd05df3fde162ba04ee96eb29-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/03c0994c9054f193490d0765f28f80456004179bd05df3fde162ba04ee96eb29-light.png" alt="(op \leq 96) == result" width="146" height="20" align="middle"></picture>
- *5.2 Script Execution › 5.2.4 Conditional Opcode Execution*<br>
  **F_MinimalIfEmptyTrue**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5.2 Script Execution › 5.2.4 Conditional Opcode Execution*<br>
  **F_MinimalIfLongFalse**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5.3 Block Validation › 5.3.1 Header Validation*<br>
  **F_HeaderTimestampAfterMtp**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f8b8c7dc9bda4b484ec597a51402976fb468ba44510179f745b2be8d511cb4da-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f8b8c7dc9bda4b484ec597a51402976fb468ba44510179f745b2be8d511cb4da-light.png" alt="(timestamp &gt; mtp) == result" width="218" height="20" align="middle"></picture>
- *5.3 Block Validation › 5.3.1 Header Validation*<br>
  **F_HeaderVersionFloor**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/784b5d96f99d93957683c3e0e087bd996754527a6f994b90695eab770e6f2442-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/784b5d96f99d93957683c3e0e087bd996754527a6f994b90695eab770e6f2442-light.png" alt="result = 1" width="76" height="16" align="middle"></picture>
- *5.3 Block Validation › 5.3.1 Header Validation*<br>
  **F_HeaderBitsFloor**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate transaction ids*<br>
  **F_BIP30DuplicateRejected**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate transaction ids*<br>
  **F_Bip30RepeatRetiresPriorOutputs**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*<br>
  **F_BIP34PreActivationPass**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*<br>
  **F_BIP34SmallHeightOpcode**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f09a152d14d8a34b910fdde25fb78046a9e917e2b800b59e5b94773c1dd8b65-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f09a152d14d8a34b910fdde25fb78046a9e917e2b800b59e5b94773c1dd8b65-light.png" alt="result == 80 + height" width="161" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*<br>
  **F_BIP34HeightZero**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*<br>
  **F_BIP34HeightSeventeen**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*<br>
  **F_BIP66ActivationBelow**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*<br>
  **F_BIP66ActivationAt**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/802358f9e3ebd93101dd19a23d316b7b0f913e98180785376a4c3b20e16ba219-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/802358f9e3ebd93101dd19a23d316b7b0f913e98180785376a4c3b20e16ba219-light.png" alt="result == strict\_der" width="147" height="18" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*<br>
  **F_StrictDERSoundness**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*<br>
  **F_NonDerAbortsScript**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.4 BIP90: Block Version Enforcement*<br>
  **F_BIP90PreActivationPass**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.5 BIP147: NULLDUMMY Enforcement*<br>
  **F_BIP147PreActivationPass**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6a10f89048b9552fa70fd178c9b9042d59fb379befa80f8f2d5a485a8a59426-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)*<br>
  **F_CtvTestnet4Inactive**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7309a60b30d54e41cc8992ae0ce6377e0cf6768e06bda53c2461af7031ebb90f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7309a60b30d54e41cc8992ae0ce6377e0cf6768e06bda53c2461af7031ebb90f-light.png" alt="(height &gt;= 0) == result" width="179" height="20" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_BIP65Passes**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_BIP65PassesTimestamp**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_BIP65PassesZeroZero**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_BIP65RejectsTypeMismatch**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_BIP65RejectsTypeMismatchReverse**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_BIP65RejectsValueTooLow**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_BIP65RejectsTimestampValueTooLow**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_DecodeLocktimeNegativeZero**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_DecodeLocktimeNegativeOne**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6811250a9908dd3cc28937e09b42797de6920dde4a1d3be2cb7066eb3a01c82d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6811250a9908dd3cc28937e09b42797de6920dde4a1d3be2cb7066eb3a01c82d-light.png" alt="result == -1" width="101" height="17" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_CltvRejectsNegative**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*<br>
  **F_CltvRejectsAboveU32**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*<br>
  **F_CSFSZeroPubkeyInvalid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*<br>
  **F_CSFSUnknownPubkeyValid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*<br>
  **F_CSFSEmptySigValid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*<br>
  **F_CsfsTestnet4Inactive**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7309a60b30d54e41cc8992ae0ce6377e0cf6768e06bda53c2461af7031ebb90f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7309a60b30d54e41cc8992ae0ce6377e0cf6768e06bda53c2461af7031ebb90f-light.png" alt="(height &gt;= 0) == result" width="179" height="20" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*<br>
  **F_Bip54SignalBit**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e397deb68dddbe3b23fd34d7616d04dc4a6255a2e96db72d3d319a6ba6b08421-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e397deb68dddbe3b23fd34d7616d04dc4a6255a2e96db72d3d319a6ba6b08421-light.png" alt="result == 15" width="96" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*<br>
  **F_Bip54StartTimeZero**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*<br>
  **F_BIP54ActivationThreshold**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/516a4ae300e29ea5e14dc78d813451bc85986a7a6f5b84060c0af84b7ea154cc-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/516a4ae300e29ea5e14dc78d813451bc85986a7a6f5b84060c0af84b7ea154cc-light.png" alt="result == \text{true}" width="109" height="16" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*<br>
  **F_Bip54CoinbaseLocktime**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ba3a763001e7fba639ee5424ef58375318ad27fb670e01c29485dfc58d35f8c9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ba3a763001e7fba639ee5424ef58375318ad27fb670e01c29485dfc58d35f8c9-light.png" alt="result == height - 1" width="153" height="19" align="middle"></picture>
- *5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*<br>
  **F_Bip54CoinbaseSequence**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c9cc2c18c7106287d7f6cc860c91b6b1ae9ec69bb6b011201e0e3815ce3113b8-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c9cc2c18c7106287d7f6cc860c91b6b1ae9ec69bb6b011201e0e3815ce3113b8-light.png" alt="(sequence != 4294967295) == result" width="261" height="20" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_SequenceLockTimeMask**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a00f31d501ef9bb3171153c16948309002557bf3bc2eccd4dd3185a519a45022-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a00f31d501ef9bb3171153c16948309002557bf3bc2eccd4dd3185a519a45022-light.png" alt="result &lt;= 65535" width="120" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_SequenceTypeTimeWhenBit22Set**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_SequenceTypeHeightWhenBit22Clear**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_SequenceDisabledWhenBit31Set**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_SequenceEnabledWhenBit31Clear**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_EvalSeqLocksDisabled**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_EvalSeqLocksHeightNotMet**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_EvalSeqLocksHeightMet**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_EvalSeqLocksTimeNotMet**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_EvalSeqLocksTimeMet**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_EvalSeqLocksBothMet**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_SequenceTimeEncoding**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dba9a45caac94775d5a5299fe79b9d529a49ddc6b92bcb2614e8167d021a6619-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dba9a45caac94775d5a5299fe79b9d529a49ddc6b92bcb2614e8167d021a6619-light.png" alt="result \leq 33553920" width="132" height="18" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_SequenceLockHeightAdd**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4a4bc1ab46e23a7ae8821461a59d2e602d9a073468ce83801d2dc798fa8e5a5c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4a4bc1ab46e23a7ae8821461a59d2e602d9a073468ce83801d2dc798fa8e5a5c-light.png" alt="result \geq -1" width="88" height="18" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_MtpIndex**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/66ddd7187641bd6f02e11d0ef153b30cd21d36f74d2d353b1d4a1a178b7ec1b1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/66ddd7187641bd6f02e11d0ef153b30cd21d36f74d2d353b1d4a1a178b7ec1b1-light.png" alt="result == t1" width="94" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_MtpIndexN4**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/bd2b157987be7b79947f42953a8ca9e5968fa287a7e502325a7eb082665a3595-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/bd2b157987be7b79947f42953a8ca9e5968fa287a7e502325a7eb082665a3595-light.png" alt="result == t2" width="94" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_MtpIndexN11**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b9c368a0e8d48ef0bdaa63b98b201c24628d187464be33910fcd7eaf13f651c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b9c368a0e8d48ef0bdaa63b98b201c24628d187464be33910fcd7eaf13f651c-light.png" alt="result == t5" width="94" height="16" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_CsvVersionBelowTwoFails**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_RelativeLockUnsignedVersion**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e1367263a3dfe7965d020643ec5c33e422d473a217cc4aad517e779bc32abe34-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e1367263a3dfe7965d020643ec5c33e422d473a217cc4aad517e779bc32abe34-light.png" alt="result == (version \geq 2)" width="175" height="20" align="middle"></picture>
- *5. State Transition Functions › 5.5 Sequence Locks (BIP68)*<br>
  **F_CsvDisableBitSkipsVersion**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *6. Economic Model › 6.1 Block Subsidy*<br>
  **F_SubsidyZeroAfter64**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b31a45f7cbcf3d28eb62e23be18369f4940eb069ca7a92d8e88c9029918c302-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b31a45f7cbcf3d28eb62e23be18369f4940eb069ca7a92d8e88c9029918c302-light.png" alt="\text{result} = 0" width="73" height="16" align="middle"></picture>
- *6. Economic Model › 6.1 Block Subsidy*<br>
  **F_SubsidyZeroAfter33**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b31a45f7cbcf3d28eb62e23be18369f4940eb069ca7a92d8e88c9029918c302-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b31a45f7cbcf3d28eb62e23be18369f4940eb069ca7a92d8e88c9029918c302-light.png" alt="\text{result} = 0" width="73" height="16" align="middle"></picture>
- *6. Economic Model › 6.1 Block Subsidy*<br>
  **F_SubsidyPiecewise**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2c884b4d44567c8a1bb8ca68ebcff8a4d4695923ab1a9fa9ba143c7c686ea68a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2c884b4d44567c8a1bb8ca68ebcff8a4d4695923ab1a9fa9ba143c7c686ea68a-light.png" alt="result \geq 0 \land result \leq INITIAL\_SUBSIDY" width="177" height="40" align="middle"></picture>
- *6. Economic Model › 6.1 Block Subsidy*<br>
  **F_SubsidyFloorHalf**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b31a45f7cbcf3d28eb62e23be18369f4940eb069ca7a92d8e88c9029918c302-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b31a45f7cbcf3d28eb62e23be18369f4940eb069ca7a92d8e88c9029918c302-light.png" alt="\text{result} = 0" width="73" height="16" align="middle"></picture>
- *6. Economic Model › 6.2 Total Supply*<br>
  **F_TotalSupplyNonNeg**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *6. Economic Model › 6.2 Total Supply*<br>
  **F_TotalSupplyMonoStep**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/802693cf6c932422735a0cbac640efae6955136148f461f9d6e9b32a17c6f724-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/802693cf6c932422735a0cbac640efae6955136148f461f9d6e9b32a17c6f724-light.png" alt="result \geq supply" width="113" height="19" align="middle"></picture>
- *6. Economic Model › 6.2 Total Supply*<br>
  **F_TotalSupplyBound**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5df28d3fc05a658eb0bdd093ae5dc8fa16795f7d0667dc63c6a34d283efa3bb0-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5df28d3fc05a658eb0bdd093ae5dc8fa16795f7d0667dc63c6a34d283efa3bb0-light.png" alt="result \leq \text{MAX\_MONEY}" width="174" height="18" align="middle"></picture>
- *6. Economic Model › 6.2 Total Supply*<br>
  **F_TotalSupplyExact**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/575d1882746c870c042a7a522c98d6b28d8ca68ef92377507dcb9dd6246dcb3e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/575d1882746c870c042a7a522c98d6b28d8ca68ef92377507dcb9dd6246dcb3e-light.png" alt="result == 2099999997690000" width="208" height="16" align="middle"></picture>
- *6. Economic Model › 6.2 Total Supply*<br>
  **F_IssuedSupplyBelowCap**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/206c63d3437d46e1be5ae4a2d07f8a0298a5fc4185ad1ba57f7e6a10f38cfea6-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/206c63d3437d46e1be5ae4a2d07f8a0298a5fc4185ad1ba57f7e6a10f38cfea6-light.png" alt="result \leq MAX\_MONEY" width="183" height="18" align="middle"></picture>
- *6. Economic Model › 6.5 Fee Market*<br>
  **F_FeeNonNeg**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_ExpandTargetDomain**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3be5d0b9fca430590906fc9907f20bffdce4f062fe33ff17a6282933fbbfeb4b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3be5d0b9fca430590906fc9907f20bffdce4f062fe33ff17a6282933fbbfeb4b-light.png" alt="\text{requires}(bits &gt; 0)" width="127" height="20" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_ExpandTargetZeroMantissa**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_ExpandTargetNonZeroMantissa**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e513683c058ff061aa9a7d224d0ed01f048ff3d930d51950dbe196a7c2c7cee8-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e513683c058ff061aa9a7d224d0ed01f048ff3d930d51950dbe196a7c2c7cee8-light.png" alt="result \neq 0" width="76" height="20" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_ExpandTargetExponent**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0fd391fe4366ee5471edd48749eabdc525d51fd93a70b9606a99c6b055efad9f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0fd391fe4366ee5471edd48749eabdc525d51fd93a70b9606a99c6b055efad9f-light.png" alt="result \leq 255" width="92" height="18" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_RetargetIntervalCount**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2646ee765040a95b7698d4991ce007d9a864d7416305bce6ac6e4a464f3b2e07-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2646ee765040a95b7698d4991ce007d9a864d7416305bce6ac6e4a464f3b2e07-light.png" alt="result == 2015" width="112" height="16" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_NextWorkClamped**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/735c18366ddd132fe6acffdb6218bb2d8aa9f6ce89b6e022c9817838d27944a7-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/735c18366ddd132fe6acffdb6218bb2d8aa9f6ce89b6e022c9817838d27944a7-light.png" alt="result \leq 486604799" width="140" height="18" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_Bip94BitsFromFirst**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c0c7026f96180240a8a02db8e6fb0c062877df14655f01402f0bd61727af9b99-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c0c7026f96180240a8a02db8e6fb0c062877df14655f01402f0bd61727af9b99-light.png" alt="result == first\_bits" width="146" height="19" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_Bip94BitsFromLast**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0b09a7e68a13afc28c5ed8cd2d9e362f61af48441ae0ac819a235e46e82ed8b0-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0b09a7e68a13afc28c5ed8cd2d9e362f61af48441ae0ac819a235e46e82ed8b0-light.png" alt="result == last\_bits" width="138" height="18" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_Bip94Timewarp**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c685af646aae06ae31a4775e76211976e7ba82a41a38edefdbc47f4431f30e8b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c685af646aae06ae31a4775e76211976e7ba82a41a38edefdbc47f4431f30e8b-light.png" alt="(timestamp + 600 &gt;= parent\_time) == result" width="256" height="40" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_Bip94TimewarpOffBoundary**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_OffBoundaryParentBits**
- *7. Proof of Work › 7.1 Difficulty Adjustment*<br>
  **F_HeaderBitsMatchRequired**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0c2c44b76f30c3285dd9f38b03c77ac95b763d85307cd5ce0318207fa022acbe-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0c2c44b76f30c3285dd9f38b03c77ac95b763d85307cd5ce0318207fa022acbe-light.png" alt="(header\_bits == required\_bits) == result" width="220" height="40" align="middle"></picture>
- *7. Proof of Work › 7.2 Block Validation*<br>
  **F_ProofNegativeCompactRejected**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *7. Proof of Work › 7.2 Block Validation*<br>
  **F_ProofEqualHashAccepted**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot*<br>
  **F_MerkleMutationRejected**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*<br>
  **F_WeightEquiv**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0fe975a57e626d1d05e5bb34a39c80ce206c7306dcb54ddd08dfaeebaa3d8c09-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0fe975a57e626d1d05e5bb34a39c80ce206c7306dcb54ddd08dfaeebaa3d8c09-light.png" alt="result == 4 * base + wit" width="176" height="17" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*<br>
  **F_StrippedSizeCountsScripts**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ba8d8cae4f0019b0a2fea8ec2513065540dd064de3005fa21a31d3a96afcc4c2-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ba8d8cae4f0019b0a2fea8ec2513065540dd064de3005fa21a31d3a96afcc4c2-light.png" alt="result \geq script\_sig + script\_pubkey" width="248" height="19" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*<br>
  **F_WeightToVSizeFloor**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a2ac8b287657c6412153d2a5af63d3bba315fcc5643c5f8effce5c2cacd452c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a2ac8b287657c6412153d2a5af63d3bba315fcc5643c5f8effce5c2cacd452c1-light.png" alt="result \geq weight / 4" width="131" height="20" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*<br>
  **F_WeightToVSizeCeiling**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/caf9157fb580d6113107b54ee4f42ea2c676cb6897bc91b68911e39a26324f9d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/caf9157fb580d6113107b54ee4f42ea2c676cb6897bc91b68911e39a26324f9d-light.png" alt="result \leq weight / 4 + 1" width="158" height="20" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.2 Witness Structure Validation*<br>
  **F_WitnessEmptyByLength**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.2 Witness Structure Validation*<br>
  **F_WitnessStackNullByLength**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/267f1e300b5c4bf056b16d2d260bb925bafc2abb11a438242f6b4152c7a25c51-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/267f1e300b5c4bf056b16d2d260bb925bafc2abb11a438242f6b4152c7a25c51-light.png" alt="(len == 0) == result" width="156" height="20" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_WitnessProgramLength20Valid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_WitnessProgramLength32Valid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_WitnessProgramLengthInvalid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_WitnessVersionRejected**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_WitnessVersionAccepted**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_WitnessPayloadByte**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8be3a56e8d90bfad6c54cda67187e9d886df67c4fac91ae56cc6aa95a47be471-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8be3a56e8d90bfad6c54cda67187e9d886df67c4fac91ae56cc6aa95a47be471-light.png" alt="result == (byte * (byte - 128) != 0)" width="253" height="20" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_WitnessPayloadEmpty**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3dca5dc3e5a01b265a973f002d3062e44a7568f60f1f45d1e3da0ec465987efb-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_CastToBoolSummary**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7bc7c5d85baad5f0d451e81f5cd9079efb99d5075df889a1b02e6e5492991d18-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7bc7c5d85baad5f0d451e81f5cd9079efb99d5075df889a1b02e6e5492991d18-light.png" alt="result == (len &gt;= 1 \&amp;\&amp; (prefix\_nonzero != 0 || (last != 0 \&amp;\&amp; last != 128)))" width="240" height="59" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*<br>
  **F_UpgradableProgramShape**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a56c269a7b00da6852f22e0f518efa92625b591a1da5ac479809b3aa679bfba8-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a56c269a7b00da6852f22e0f518efa92625b591a1da5ac479809b3aa679bfba8-light.png" alt="result == (script\_sig\_len == 0 \&amp;\&amp; witness\_flag != 0 \&amp;\&amp; discourage == 0 \&amp;\&amp; len &gt;= 1 \&amp;\&amp; (prefix\_nonzero != 0 || (last != 0 \&amp;\&amp; last != 128)))" width="256" height="97" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.5 Witness Commitment Validation*<br>
  **F_WitnessCommitmentShape**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/939dfa335e055ae47ea8e43bf7eea1c95a33cec1aa9b7cac97ca68c41bbbf052-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/939dfa335e055ae47ea8e43bf7eea1c95a33cec1aa9b7cac97ca68c41bbbf052-light.png" alt="result == ((has\_commitment == 0 \&amp;\&amp; any\_witness == 0) || (has\_commitment != 0 \&amp;\&amp; reserved\_len == 32 \&amp;\&amp; stored == implied\_hash(root, nonce)))" width="265" height="97" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)*<br>
  **F_NestedRedeemPushCanonical**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)*<br>
  **F_P2shUnknownWitnessSucceeds**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *11. Advanced Features › 11.2 Taproot*<br>
  **F_TaprootActivationMainnet**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4a04ac1b051cbf2c11f9f96bbe4df26a9aeb5214ebbe5c05063f7d351b4f3f41-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4a04ac1b051cbf2c11f9f96bbe4df26a9aeb5214ebbe5c05063f7d351b4f3f41-light.png" alt="result == 709632" width="128" height="16" align="middle"></picture>
- *11. Advanced Features › 11.2 Taproot*<br>
  **F_TaprootActivationTestnet**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6f0df9c2253ef171a5fbbfaa89a873dd860f6edeb3aa4cc0112a5f895bfbde-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6f0df9c2253ef171a5fbbfaa89a873dd860f6edeb3aa4cc0112a5f895bfbde-light.png" alt="result == 2011968" width="136" height="16" align="middle"></picture>
- *11. Advanced Features › 11.2 Taproot*<br>
  **F_TaprootActivationRegtest**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *11.2 Taproot › 11.2.1 Taproot Script Validation*<br>
  **F_TaprootOutputScriptLengthInvalid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.2 Taproot › 11.2.6 Taproot Signature Hash*<br>
  **F_TaprootSighashSingleMissingOutput**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.2 Taproot › 11.2.7 Tapscript Signature Hash (BIP 342)*<br>
  **F_TapscriptSighashSingleMissingOutput**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.2 Taproot › 11.2.8 Tapscript Opcodes and SigOp Counting (BIP 342)*<br>
  **F_TapscriptTruncatedPushNotSuccess**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.1 P2MR Output Script and Control Block (BIP 360)*<br>
  **F_P2mrOutputScriptLengthInvalid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.1 P2MR Output Script and Control Block (BIP 360)*<br>
  **F_P2mrControlBlockSizeValid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a5fe9a6eba06816aef94a5555564f2be151a1f38aa737c12924f37694d42e02e-light.png" alt="result == true" width="110" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.1 P2MR Output Script and Control Block (BIP 360)*<br>
  **F_P2mrControlBlockDepthExceedsMax**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.1 P2MR Output Script and Control Block (BIP 360)*<br>
  **F_P2mrControlBlockParityZeroInvalid**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.2 SHRINCS Signature Format and Sizing (Draft v0.2.0)*<br>
  **F_ShrincsStatelessSignatureSize**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/442e4cbc04d04f2441a268ef3de2c838dcc9b08f5b14172c7a38c6ac41d9889e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/442e4cbc04d04f2441a268ef3de2c838dcc9b08f5b14172c7a38c6ac41d9889e-light.png" alt="result == 5777" width="112" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.2 SHRINCS Signature Format and Sizing (Draft v0.2.0)*<br>
  **F_ShrincsStatefulDepthFromIndicator**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6981a80bc115d1f65fd6706969606d37cb365877d815dd92c2db00a0247ea70c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6981a80bc115d1f65fd6706969606d37cb365877d815dd92c2db00a0247ea70c-light.png" alt="result == 255 - indicator" width="189" height="17" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.2 SHRINCS Signature Format and Sizing (Draft v0.2.0)*<br>
  **F_ShrincsStatefulLeafIndexOutOfRange**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.3 OP_CHECKSHRINCS Opcodes, Validation Weight, and Element Limits*<br>
  **F_CheckShrincsValidationWeightCost**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/64143f7a6e9067dd371c82ecc049199ca2ea3238fb3dd37ff7be8aac43dfe85c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/64143f7a6e9067dd371c82ecc049199ca2ea3238fb3dd37ff7be8aac43dfe85c-light.png" alt="result == 750" width="104" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.3 OP_CHECKSHRINCS Opcodes, Validation Weight, and Element Limits*<br>
  **F_CheckShrincsElementLimitUniform**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/da78cac403aa75280d53518dcfc9c454e8ea22b1a272f9ef94340d8e33f97572-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/da78cac403aa75280d53518dcfc9c454e8ea22b1a272f9ef94340d8e33f97572-light.png" alt="result == 6000" width="112" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.3 OP_CHECKSHRINCS Opcodes, Validation Weight, and Element Limits*<br>
  **F_CheckShrincsExplicitZeroHashTypeRejected**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*<br>
  **F_P521Packed66PubkeySize**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6bba6410fc968cfc71380127a65db5ee7988d31085f8e35b7bd1cdef1821162d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6bba6410fc968cfc71380127a65db5ee7988d31085f8e35b7bd1cdef1821162d-light.png" alt="result == 66" width="96" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*<br>
  **F_P521SignatureSizeWithoutHashType**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/55cf373d2aa555a41ad99c427f63c8fd382960b2399644e88bb834d7a34bee3b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/55cf373d2aa555a41ad99c427f63c8fd382960b2399644e88bb834d7a34bee3b-light.png" alt="result == 132" width="104" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*<br>
  **F_P521KeyVersion**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/954e6d64d8b66d3525d93f87b85f1eb760ffbd45c0880dd1d129293fcf25a2d3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/954e6d64d8b66d3525d93f87b85f1eb760ffbd45c0880dd1d129293fcf25a2d3-light.png" alt="result == 4" width="88" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*<br>
  **F_P521ValidationWeightCost**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d51106abf8cd57d2f41cba034c07705c8559b3faf2c5ee19ff54b8716bbaa92e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d51106abf8cd57d2f41cba034c07705c8559b3faf2c5ee19ff54b8716bbaa92e-light.png" alt="result == 201" width="104" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*<br>
  **F_P521ExplicitZeroHashTypeRejected**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_CsmuxLeafVersion**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/265f8e05ef34f9f3e931695c4e53d1895f130eb88a4a4859822d4db11ce57f00-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/265f8e05ef34f9f3e931695c4e53d1895f130eb88a4a4859822d4db11ce57f00-light.png" alt="result == 194" width="104" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_CsmuxSchnorrFlag**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a2eaf1e553a37cc7655456bc7ab263b8b3703ecdd123782ef3178d6b148ca3ae-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a2eaf1e553a37cc7655456bc7ab263b8b3703ecdd123782ef3178d6b148ca3ae-light.png" alt="result == 2" width="88" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_CsmuxBip340SignatureSize**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7190faeb62df247e5240544ed1d7aa440d8f0af01344b6164d4c6af0cb0872ac-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7190faeb62df247e5240544ed1d7aa440d8f0af01344b6164d4c6af0cb0872ac-light.png" alt="result == 65" width="96" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_CsmuxSchnorrCost**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/861949730a6c12c43a612468cd451d5415362b4886d59ecf75e78d72674ccdf5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/861949730a6c12c43a612468cd451d5415362b4886d59ecf75e78d72674ccdf5-light.png" alt="result == 50" width="96" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_PanicShrincsFlag**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a7a5dfa56c733ad4f5181c63e24540dab3bafbde6fd5df7a189126878ee8096b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a7a5dfa56c733ad4f5181c63e24540dab3bafbde6fd5df7a189126878ee8096b-light.png" alt="result == 3" width="88" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_PanicShrincsStatefulCost**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f8bc993c282eca79d281255f568f9503f680fb0255e23f9520987fe36b1241f7-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f8bc993c282eca79d281255f568f9503f680fb0255e23f9520987fe36b1241f7-light.png" alt="result == 75" width="96" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_PanicShrincsStatelessCost**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/64143f7a6e9067dd371c82ecc049199ca2ea3238fb3dd37ff7be8aac43dfe85c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/64143f7a6e9067dd371c82ecc049199ca2ea3238fb3dd37ff7be8aac43dfe85c-light.png" alt="result == 750" width="104" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_CsmuxElementLimit**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/da78cac403aa75280d53518dcfc9c454e8ea22b1a272f9ef94340d8e33f97572-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/da78cac403aa75280d53518dcfc9c454e8ea22b1a272f9ef94340d8e33f97572-light.png" alt="result == 6000" width="112" height="16" align="middle"></picture>
- *11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*<br>
  **F_CsmuxDefaultSighashRejected**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d04b335bc3a8a4201fb92aa469203aaa36270d7c2cba08c1c46f5e503635cdc3-light.png" alt="result == false" width="117" height="19" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*<br>
  **F_OutputSumBounded**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29fb981a445fbfef8cbd8970e7b8e1c9fc7974c832b62b6f0503c15494d50c0a-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*<br>
  **F_FeeArithmeticNonNeg**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*<br>
  **F_FeeArithmeticBounded**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/75bc8add00fd96e6f67e83464170be3241f21afc431bd3eab8c566052cfdb1e5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/75bc8add00fd96e6f67e83464170be3241f21afc431bd3eab8c566052cfdb1e5-light.png" alt="result \leq total\_in" width="121" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*<br>
  **F_CoinbaseScriptSigMin**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*<br>
  **F_CoinbaseScriptSigMax**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*<br>
  **F_StackSizeSafe**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*<br>
  **F_StackCombinedSafe**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*<br>
  **F_StackCombinedFail**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.5 Integration Proofs*<br>
  **F_LocktimeTypeIsHeight**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.5 Integration Proofs*<br>
  **F_LocktimeTypeIsTimestamp**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/324df66c464754bb37763194ed66c22c3b87d390ddbf97b591afe5a064c4dabf-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>
- *13.3 Engineering Invariants › 13.3.6 Spec-lock Formula Anchor Witness*<br>
  **F_SpecLockWitness**<br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6fd0a77ccda538c8b14742e0c72d86680e9992dceac88ebcc490b0352a308fa-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d6fd0a77ccda538c8b14742e0c72d86680e9992dceac88ebcc490b0352a308fa-light.png" alt="true" width="34" height="15" align="middle"></picture>

## 5. State Transition Functions

*5.1 Transaction Validation*

**Formula** (**F_NoDuplicateInputs**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

When two inputs share a prevout (txid and vout), CheckTransaction rejects. `result == 0` is that rejection. A match on txid alone is not a duplicate.

- Coinbase scriptSig length: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/520f087c1aa6a373463a801252bb373f63ce437eaf1f9759566931a0c1aa3ce6-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/520f087c1aa6a373463a801252bb373f63ce437eaf1f9759566931a0c1aa3ce6-light.png" alt="result = \text{valid} \land \text{IsCoinbase}(tx) \implies 2 \leq |tx.\text{inputs}[0].\text{scriptSig}| \leq 100" width="265" height="40" align="middle"></picture>

---

*5.1 Transaction Validation*

**Formula** (**F_InputSumWithinMaxMoney**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

Each input value is already in range. The running sum is checked after every addition and must stay in <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/48b3b08ff75432c1733f23a71a47b025db3e0407b7d9645a714b1bf106441d79-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/48b3b08ff75432c1733f23a71a47b025db3e0407b7d9645a714b1bf106441d79-light.png" alt="[0, M_{\text{max}}]" width="66" height="20" align="middle"></picture>. A sum above <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c0c7174c5532174cbdd49d8e69d95c1396836510e8946f1fdb3e415845368064-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c0c7174c5532174cbdd49d8e69d95c1396836510e8946f1fdb3e415845368064-light.png" alt="M_{\text{max}}" width="42" height="18" align="middle"></picture> makes CheckTxInputs return <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/16f52dfdf0a3d64adb72d2819853832ae78fff1879cc861814e0d5113cdb1add-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/16f52dfdf0a3d64adb72d2819853832ae78fff1879cc861814e0d5113cdb1add-light.png" alt="(\text{invalid}, 0)" width="80" height="20" align="middle"></picture>. One input of exactly <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c0c7174c5532174cbdd49d8e69d95c1396836510e8946f1fdb3e415845368064-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c0c7174c5532174cbdd49d8e69d95c1396836510e8946f1fdb3e415845368064-light.png" alt="M_{\text{max}}" width="42" height="18" align="middle"></picture> is still in range.

---

*5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*

**Formula** (**F_FindAndDelete**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dfae9227020ee8fb8153780e5da94b2c55ea807faef297a1059a8a096a6e50ad-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dfae9227020ee8fb8153780e5da94b2c55ea807faef297a1059a8a096a6e50ad-light.png" alt="\text{FindAndDelete}(script, \text{SerializePush}(sig)) == \text{RemoveExactPush}(script, \text{SerializePush}(sig))" width="258" height="59" align="middle"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/20736ba4abefc54b30afdd9778556792828efbb11595aac92dbcf965beaa5d5f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/20736ba4abefc54b30afdd9778556792828efbb11595aac92dbcf965beaa5d5f-light.png" alt="\text{RemoveExactPush}(script, pattern)" width="249" height="20" align="middle"></picture> removes a push only when that push's encoding equals <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a366ba38f478b443a6af6dbdea1a28f37347113a95837a49e7c5241ab25999cf-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a366ba38f478b443a6af6dbdea1a28f37347113a95837a49e7c5241ab25999cf-light.png" alt="pattern" width="57" height="18" align="middle"></picture>. <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dc00e72199d744a547e946f53e0b3053c4d85dec8a107576078dba1039fada89-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dc00e72199d744a547e946f53e0b3053c4d85dec8a107576078dba1039fada89-light.png" alt="\text{SerializePush}(sig)" width="130" height="20" align="middle"></picture> is the minimal push of <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f1006f7bb7cb5c24bd436af17be7f450b3f656423146bbd44dd548bbc35244b3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f1006f7bb7cb5c24bd436af17be7f450b3f656423146bbd44dd548bbc35244b3-light.png" alt="sig" width="25" height="18" align="middle"></picture>. A longer push that merely contains <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f1006f7bb7cb5c24bd436af17be7f450b3f656423146bbd44dd548bbc35244b3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f1006f7bb7cb5c24bd436af17be7f450b3f656423146bbd44dd548bbc35244b3-light.png" alt="sig" width="25" height="18" align="middle"></picture> stays. Deleting it would change the legacy sighash.

---

*5.1 Transaction Validation › 5.1.1 Transaction Sighash Calculation*

**Formula** (**F_SighashBase**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/95a9b6a57e38eaf77bfd235bf62195337df7695f07691a096804686c883b5664-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/95a9b6a57e38eaf77bfd235bf62195337df7695f07691a096804686c883b5664-light.png" alt="\forall byte: \text{SighashBase}(byte) = byte \% 32" width="264" height="20" align="middle"></picture>

The base type is the low five bits. For a byte, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ca7d90445d1696e5c1bd626a7b0da052049343bc147898a8c41523cd449c2e6f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ca7d90445d1696e5c1bd626a7b0da052049343bc147898a8c41523cd449c2e6f-light.png" alt="byte \bmod 32 = byte \mathbin{\&amp;} 31" width="172" height="19" align="middle"></picture>.

---

*5.2 Script Execution*

**Formula** (**F_CheckMultisigCountsPubkeys**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

When `OP_CHECKMULTISIG` or `OP_CHECKMULTISIGVERIFY` actually runs, outside tapscript, and the pubkey count <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6471e3569685cef5191e4f1b80d028df3d6489bd8eb338e3d9c4463ee5151a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6471e3569685cef5191e4f1b80d028df3d6489bd8eb338e3d9c4463ee5151a-light.png" alt="n" width="14" height="12" align="middle"></picture> decodes in <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6af1c55c7dddb7b4b58c3bbd5de5546282cfeccd523a63fcbdf7773b06d59302-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6af1c55c7dddb7b4b58c3bbd5de5546282cfeccd523a63fcbdf7773b06d59302-light.png" alt="0..20" width="37" height="16" align="middle"></picture>, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6471e3569685cef5191e4f1b80d028df3d6489bd8eb338e3d9c4463ee5151a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6471e3569685cef5191e4f1b80d028df3d6489bd8eb338e3d9c4463ee5151a-light.png" alt="n" width="14" height="12" align="middle"></picture> is added to the opcode count. The opcode itself is already counted. A total above 201 fails the script. A count outside that range is not added. An unexecuted branch does not add <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6471e3569685cef5191e4f1b80d028df3d6489bd8eb338e3d9c4463ee5151a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6471e3569685cef5191e4f1b80d028df3d6489bd8eb338e3d9c4463ee5151a-light.png" alt="n" width="14" height="12" align="middle"></picture>.

---

*5.2 Script Execution*

**Formula** (**F_FalseResultEmpty**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

A false result from `OP_EQUAL`, `OP_CHECKSIG`, or `OP_CHECKMULTISIG` is the empty vector. A true result is the single byte `0x01`.

---

*5.2 Script Execution › 5.2.2 Signature Operation Counting*

**Formula** (**F_SigopCountPushOpcode**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/984ead158a77b9243d0ee1e303a66901850008d353bbedc8ee34886a991a2a60-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/984ead158a77b9243d0ee1e303a66901850008d353bbedc8ee34886a991a2a60-light.png" alt="(op \leq 96) == result" width="146" height="20" align="middle"></picture>

An opcode is a push for this extraction exactly when it is at most `OP_16` (96). `OP_1NEGATE` and `OP_RESERVED` are pushes. An opcode above that bound makes the predicate false.

---

*5.2 Script Execution › 5.2.4 Conditional Opcode Execution*

**Formula** (**F_MinimalIfEmptyTrue**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When the byte string is empty (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e48d0bc12c938b8ca1a794691ba4e8776b1db068cb785d2a5d7e34993b053aa-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e48d0bc12c938b8ca1a794691ba4e8776b1db068cb785d2a5d7e34993b053aa-light.png" alt="|bytes| = 0" width="78" height="20" align="middle"></picture>), IsMinimalIfCondition always returns true. An empty stack element is the minimal encoding of false.

---

*5.2 Script Execution › 5.2.4 Conditional Opcode Execution*

**Formula** (**F_MinimalIfLongFalse**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the byte string has more than one byte (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d004e78ad07f0e20debdd02a720f9274f5032a5a55694b2bc459bf7296991e9f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d004e78ad07f0e20debdd02a720f9274f5032a5a55694b2bc459bf7296991e9f-light.png" alt="|bytes| &gt; 1" width="78" height="20" align="middle"></picture>), IsMinimalIfCondition always returns false. Multi-byte encodings are not minimal for a boolean condition.

---

*5.3 Block Validation › 5.3.1 Header Validation*

**Formula** (**F_HeaderTimestampAfterMtp**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8d214ba2b23fb604cf28594ad01d8fe7638dc6e3269f02c3cb067798eecb1b8f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8d214ba2b23fb604cf28594ad01d8fe7638dc6e3269f02c3cb067798eecb1b8f-light.png" alt="(timestamp &gt; mtp) == result" width="218" height="20" align="middle"></picture>

When a time context is present, H05 holds exactly when the header timestamp is strictly greater than the median time past. A timestamp equal to that median is invalid.

---

*5.3 Block Validation › 5.3.1 Header Validation*

**Formula** (**F_HeaderVersionFloor**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ff1f54c2b0c992ad46472fc4eb107a1a53d8969003bee91b6b46ec1d2be89098-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ff1f54c2b0c992ad46472fc4eb107a1a53d8969003bee91b6b46ec1d2be89098-light.png" alt="result = 1" width="76" height="16" align="middle"></picture>

When BIP34 is inactive and `block_version` is 0, the version check passes.

---

*5.3 Block Validation › 5.3.1 Header Validation*

**Formula** (**F_HeaderBitsFloor**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>

When the compact bits word is zero (`bits == 0`), header validation always returns false (H06 rejected). A zero bits field encodes an invalid difficulty target: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7c94e2accf25b7630af52c6d084b3d93a936f8917f3cd919a544beb660f24015-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7c94e2accf25b7630af52c6d084b3d93a936f8917f3cd919a544beb660f24015-light.png" alt="\text{ValidBlockHeader}(h, \ldots) = \text{false}" width="225" height="20" align="middle"></picture> when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6530902e95652c4da8bde23603ce55b7f3bcc62653601a95b54e97cda14efb03-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6530902e95652c4da8bde23603ce55b7f3bcc62653601a95b54e97cda14efb03-light.png" alt="h.\text{bits} = 0" width="73" height="16" align="middle"></picture>.

---

*5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate transaction ids*

**Formula** (**F_BIP30DuplicateRejected**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

When `duplicate == 1` and `exception == 0`, the check result is invalid (`0`). The two blocks in <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7b4d396893975dcae797227bef45f2986632d7c82e506c22bace34bf43a89047-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7b4d396893975dcae797227bef45f2986632d7c82e506c22bace34bf43a89047-light.png" alt="\text{BIP30Repeat}" width="98" height="19" align="middle"></picture> are the only `exception == 1` cases.

---

*5.4 BIP Validation Rules › 5.4.1 BIP30: Duplicate transaction ids*

**Formula** (**F_Bip30RepeatRetiresPriorOutputs**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

On those two blocks the earlier coinbase outputs with the same txid are removed before the new coinbase outputs are inserted. The bip30 index then counts only the new outputs.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Formula** (**F_BIP34PreActivationPass**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>

When `bip34_active == 0` (fork inactive), the coinbase-height check always passes (returns 1). The full property <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/bee1e39d0e3adfdb1de5088ab00f6d0c020018a998fcbb24db4557cbe00aac84-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/bee1e39d0e3adfdb1de5088ab00f6d0c020018a998fcbb24db4557cbe00aac84-light.png" alt="\forall b, n : h &lt; H_{34}(n) \implies \text{BIP34Check}(b, h) = \text{valid}" width="215" height="40" align="middle"></picture> is stated in prose; the Z3-verifiable guard is the postcondition under `requires(bip34_active == 0)`.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Formula** (**F_BIP34SmallHeightOpcode**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3ae2195533575de7bf6579a4755b61d6eac3230010f8797f5a595a4975e453a7-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3ae2195533575de7bf6579a4755b61d6eac3230010f8797f5a595a4975e453a7-light.png" alt="result == 80 + height" width="161" height="19" align="middle"></picture>

Heights 1 through 16 are one opcode. `OP_1` is `0x51` and `OP_16` is `0x60`, which is `0x50 + height`.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Formula** (**F_BIP34HeightZero**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

Height 0 is the single byte `OP_0`, not `0x50`.

---

*5.4 BIP Validation Rules › 5.4.2 BIP34: Block Height in Coinbase*

**Formula** (**F_BIP34HeightSeventeen**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>

Height 17 is a one-byte push, so its first byte is the length `1`, not the opcode `0x50 + 17`.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Formula** (**F_BIP66ActivationBelow**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>

Below height 363,725, `check_bip66_network` returns true for every signature.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Formula** (**F_BIP66ActivationAt**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/cdb721c3179848807cafafed9720fcdbd434488f91da16424f7aef89dc34b610-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/cdb721c3179848807cafafed9720fcdbd434488f91da16424f7aef89dc34b610-light.png" alt="result == strict\_der" width="147" height="18" align="middle"></picture>

At height 363,725 and above, `check_bip66_network(sig)` equals `is_strict_der(sig)`.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Formula** (**F_StrictDERSoundness**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

`is_strict_der` is true only when every clause holds: length in 9..=73, `s[0] == 0x30`, `s[1] == len - 3`, both integer tags are `0x02`, neither integer's first byte has the high bit set, neither integer has an unnecessary leading zero, and the lengths sum to `n`. A failed clause makes the result 0.

---

*5.4 BIP Validation Rules › 5.4.3 BIP66: Strict DER Signature Validation*

**Formula** (**F_NonDerAbortsScript**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

After activation, a non-empty signature that fails `IsStrictDER` aborts the script. An empty signature does not: it pushes the empty vector and execution continues. A signature that is strict DER and simply does not verify also continues.

---

*5.4 BIP Validation Rules › 5.4.4 BIP90: Block Version Enforcement*

**Formula** (**F_BIP90PreActivationPass**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>

Before BIP90 activation (fork not yet active), all blocks pass the version enforcement check regardless of version number.

---

---

*5.4 BIP Validation Rules › 5.4.5 BIP147: NULLDUMMY Enforcement*

**Formula** (**F_BIP147PreActivationPass**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e54d0b5eed894a3f9a64e88094511eab79d5c42ffcea478f9c2e3df4925914d-light.png" alt="result == 1" width="88" height="16" align="middle"></picture>

Before BIP147 activation (fork not yet active), all CHECKMULTISIG operations pass the null-dummy check regardless of the dummy element's content.

---

*5.4 BIP Validation Rules › 5.4.6 BIP119: OP_CHECKTEMPLATEVERIFY (CTV)*

**Formula** (**F_CtvTestnet4Inactive**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3687765716c44efad5b4a28c6ecbc32b94d08f23667b9d1ed7fb39acc1fe7a5f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3687765716c44efad5b4a28c6ecbc32b94d08f23667b9d1ed7fb39acc1fe7a5f-light.png" alt="(height &gt;= 0) == result" width="179" height="20" align="middle"></picture>

`result` is the inactive bit. It is true for every non-negative height, so on testnet4 the opcode stays `OP_NOP4`.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65Passes**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When both locktimes are block heights (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7e73dd42600194ac402577813554deeaa6719e7cc235f4419ad67611c705772f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7e73dd42600194ac402577813554deeaa6719e7cc235f4419ad67611c705772f-light.png" alt="tx\_locktime &lt; 500{,}000{,}000" width="188" height="19" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e89f764c77b96f16fe9336f09decbe84b1330ae81f240e88064fe454414bc411-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e89f764c77b96f16fe9336f09decbe84b1330ae81f240e88064fe454414bc411-light.png" alt="stack\_locktime &lt; 500{,}000{,}000" width="210" height="19" align="middle"></picture>), so their types match, and transaction locktime meets the script minimum (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7479438c90346e17fde93a4b9ac8e6e725293b73d55a9a6f909bb4ab23b0947b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7479438c90346e17fde93a4b9ac8e6e725293b73d55a9a6f909bb4ab23b0947b-light.png" alt="tx\_locktime \geq stack\_locktime" width="210" height="18" align="middle"></picture>), CLTV validation passes. <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/130396ee03d11775e69b526dfb32d2f53c1f540984b8de63fa5ea6b71cb34f3c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/130396ee03d11775e69b526dfb32d2f53c1f540984b8de63fa5ea6b71cb34f3c-light.png" alt="(tx\_locktime, stack\_locktime) = (0, 0)" width="265" height="20" align="middle"></picture> with matching types is valid on mainnet (block 659901).

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65PassesTimestamp**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

Symmetric to F_BIP65Passes for the timestamp domain: when transaction locktime is a timestamp (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/78ff444a352dbd207f2ecec87c5d9052f354a1438239fd8c8cb8a2494488a343-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/78ff444a352dbd207f2ecec87c5d9052f354a1438239fd8c8cb8a2494488a343-light.png" alt="tx\_locktime \geq 500{,}000{,}000" width="188" height="19" align="middle"></picture>), stack locktime is also a timestamp (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f1a848292f732ea62ab9d32db6cd178f687d10e82bda8d7b23d59a8a9afbdde-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f1a848292f732ea62ab9d32db6cd178f687d10e82bda8d7b23d59a8a9afbdde-light.png" alt="stack\_locktime \geq 500{,}000{,}000" width="210" height="19" align="middle"></picture>), and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7479438c90346e17fde93a4b9ac8e6e725293b73d55a9a6f909bb4ab23b0947b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7479438c90346e17fde93a4b9ac8e6e725293b73d55a9a6f909bb4ab23b0947b-light.png" alt="tx\_locktime \geq stack\_locktime" width="210" height="18" align="middle"></picture> — CLTV validation passes. Both locktimes share the same type, satisfying the type-match guard; the value comparison passes by the `requires`.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65PassesZeroZero**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/130396ee03d11775e69b526dfb32d2f53c1f540984b8de63fa5ea6b71cb34f3c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/130396ee03d11775e69b526dfb32d2f53c1f540984b8de63fa5ea6b71cb34f3c-light.png" alt="(tx\_locktime, stack\_locktime) = (0, 0)" width="265" height="20" align="middle"></picture>: types match (both height) and
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dc1cdb3e4f0c43d82a788635ba6e85512269f3a4f30bd15318da60ae0bfffb8c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dc1cdb3e4f0c43d82a788635ba6e85512269f3a4f30bd15318da60ae0bfffb8c-light.png" alt="0 \geq 0" width="42" height="17" align="middle"></picture>. BIP65Check passes. Mainnet block 659901. There is no `tx.lockTime != 0` guard.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65RejectsTypeMismatch**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the transaction uses a block-height-type locktime (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7e73dd42600194ac402577813554deeaa6719e7cc235f4419ad67611c705772f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7e73dd42600194ac402577813554deeaa6719e7cc235f4419ad67611c705772f-light.png" alt="tx\_locktime &lt; 500{,}000{,}000" width="188" height="19" align="middle"></picture>) but the script requires a timestamp-type locktime (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f1a848292f732ea62ab9d32db6cd178f687d10e82bda8d7b23d59a8a9afbdde-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f1a848292f732ea62ab9d32db6cd178f687d10e82bda8d7b23d59a8a9afbdde-light.png" alt="stack\_locktime \geq 500{,}000{,}000" width="210" height="19" align="middle"></picture>), the type-match guard `tx_is_height == sk_is_height` is `true == false = false` and CLTV validation rejects. Proves the cross-type incompatibility invariant.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65RejectsTypeMismatchReverse**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the transaction uses a timestamp-type locktime (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/78ff444a352dbd207f2ecec87c5d9052f354a1438239fd8c8cb8a2494488a343-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/78ff444a352dbd207f2ecec87c5d9052f354a1438239fd8c8cb8a2494488a343-light.png" alt="tx\_locktime \geq 500{,}000{,}000" width="188" height="19" align="middle"></picture>) but the script requires a block-height-type locktime (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e89f764c77b96f16fe9336f09decbe84b1330ae81f240e88064fe454414bc411-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e89f764c77b96f16fe9336f09decbe84b1330ae81f240e88064fe454414bc411-light.png" alt="stack\_locktime &lt; 500{,}000{,}000" width="210" height="19" align="middle"></picture>), the type-match guard fails and CLTV validation rejects. Symmetric to F_BIP65RejectsTypeMismatch.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65RejectsValueTooLow**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When both locktimes are block heights (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7e73dd42600194ac402577813554deeaa6719e7cc235f4419ad67611c705772f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7e73dd42600194ac402577813554deeaa6719e7cc235f4419ad67611c705772f-light.png" alt="tx\_locktime &lt; 500{,}000{,}000" width="188" height="19" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e89f764c77b96f16fe9336f09decbe84b1330ae81f240e88064fe454414bc411-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e89f764c77b96f16fe9336f09decbe84b1330ae81f240e88064fe454414bc411-light.png" alt="stack\_locktime &lt; 500{,}000{,}000" width="210" height="19" align="middle"></picture>) but the transaction locktime does not meet the script minimum (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/acd28822caeaee7dbeaf0840d8ee20daf083474df42f0fb77e497769ecaa02f2-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/acd28822caeaee7dbeaf0840d8ee20daf083474df42f0fb77e497769ecaa02f2-light.png" alt="tx\_locktime &lt; stack\_locktime" width="210" height="18" align="middle"></picture>), CLTV validation rejects. The value-comparison term `tx_locktime >= stack_locktime` is false under this precondition.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_BIP65RejectsTimestampValueTooLow**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When both locktimes are timestamps (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/78ff444a352dbd207f2ecec87c5d9052f354a1438239fd8c8cb8a2494488a343-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/78ff444a352dbd207f2ecec87c5d9052f354a1438239fd8c8cb8a2494488a343-light.png" alt="tx\_locktime \geq 500{,}000{,}000" width="188" height="19" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f1a848292f732ea62ab9d32db6cd178f687d10e82bda8d7b23d59a8a9afbdde-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f1a848292f732ea62ab9d32db6cd178f687d10e82bda8d7b23d59a8a9afbdde-light.png" alt="stack\_locktime \geq 500{,}000{,}000" width="210" height="19" align="middle"></picture>) but the transaction locktime does not meet the script minimum (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/acd28822caeaee7dbeaf0840d8ee20daf083474df42f0fb77e497769ecaa02f2-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/acd28822caeaee7dbeaf0840d8ee20daf083474df42f0fb77e497769ecaa02f2-light.png" alt="tx\_locktime &lt; stack\_locktime" width="210" height="18" align="middle"></picture>), CLTV validation rejects. Symmetric to F_BIP65RejectsValueTooLow in the timestamp domain. Together all rejection and acceptance cases form a complete case analysis of BIP65 correctness.

CLTV and CSV read the stack element as a script number of at most 5 bytes. The high bit of the last byte is the sign. A negative value fails the opcode. Negative zero (the sign bit set and every magnitude bit clear, including the single byte `0x80`) is 0. A non-negative CLTV value above <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3efee9578f75b0b8182c960718bab1776d90b03996dd629211d43df41be0e546-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3efee9578f75b0b8182c960718bab1776d90b03996dd629211d43df41be0e546-light.png" alt="2^{32}-1" width="53" height="19" align="middle"></picture> fails the comparison. CSV, after rejecting a negative value, uses the low 32 bits.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_DecodeLocktimeNegativeZero**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

A one-byte stack element `0x80` is negative zero and decodes to 0.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_DecodeLocktimeNegativeOne**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d757a2b68953aaa2d50b2468f9c9a192be486a8ee601237d8a9382ed4d4a6315-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d757a2b68953aaa2d50b2468f9c9a192be486a8ee601237d8a9382ed4d4a6315-light.png" alt="result == -1" width="101" height="17" align="middle"></picture>

A one-byte stack element `0x81` has its sign bit set and magnitude 1, so it decodes to <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7870a102031e600e74a02b211fb921966c44fd6cde72a2f86d800a5274ed919b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7870a102031e600e74a02b211fb921966c44fd6cde72a2f86d800a5274ed919b-light.png" alt="-1" width="25" height="16" align="middle"></picture>.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_CltvRejectsNegative**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

A negative script number fails CLTV before the transaction locktime is compared.

---

*5.4 BIP Validation Rules › 5.4.7 BIP65: OP_CHECKLOCKTIMEVERIFY (CLTV)*

**Formula** (**F_CltvRejectsAboveU32**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

A non-negative script number greater than <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3efee9578f75b0b8182c960718bab1776d90b03996dd629211d43df41be0e546-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3efee9578f75b0b8182c960718bab1776d90b03996dd629211d43df41be0e546-light.png" alt="2^{32}-1" width="53" height="19" align="middle"></picture> cannot satisfy CLTV.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Formula** (**F_CSFSZeroPubkeyInvalid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the public key has zero length (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b44e92ab5e6476fd3b7de511bae555d926cd11b3c06e73ec4a68b020d92944d9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b44e92ab5e6476fd3b7de511bae555d926cd11b3c06e73ec4a68b020d92944d9-light.png" alt="|pk| = 0" width="59" height="20" align="middle"></picture>), CSFS always returns invalid. The zero-pubkey check fires before any signature check.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Formula** (**F_CSFSUnknownPubkeyValid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When the public key length is neither 0 nor 32 (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/bcf448bbd381d89949fa17e0b9049808d0487a3dff65ef0022c1e449995d53ea-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/bcf448bbd381d89949fa17e0b9049808d0487a3dff65ef0022c1e449995d53ea-light.png" alt="|pk| &gt; 0 \land |pk| \neq 32" width="140" height="20" align="middle"></picture>), <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/191ecc61bb6449c625cb869bc591579b3f61e7941fcb200641e43ff7ac0aede3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/191ecc61bb6449c625cb869bc591579b3f61e7941fcb200641e43ff7ac0aede3-light.png" alt="\text{BIP348Check}" width="100" height="16" align="middle"></picture> returns valid and does not verify a signature.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Formula** (**F_CSFSEmptySigValid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When the signature is empty (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d545369b9efcbeb63ddc543e45952a1b4293b2ee20f2dd079027a9474eebe405-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d545369b9efcbeb63ddc543e45952a1b4293b2ee20f2dd079027a9474eebe405-light.png" alt="|sig| = 0" width="63" height="20" align="middle"></picture>) and the pubkey is non-zero (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f1882273371712e08a0d31d08e661542b8b47a8d840ae4ab8d303203cb9739c7-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f1882273371712e08a0d31d08e661542b8b47a8d840ae4ab8d303203cb9739c7-light.png" alt="|pk| &gt; 0" width="59" height="20" align="middle"></picture>), CSFS always returns valid and pushes an empty vector. This matches OP_CHECKSIG behavior for scripts with optional signatures.

---

*5.4 BIP Validation Rules › 5.4.8 BIP348: OP_CHECKSIGFROMSTACK (CSFS)*

**Formula** (**F_CsfsTestnet4Inactive**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3687765716c44efad5b4a28c6ecbc32b94d08f23667b9d1ed7fb39acc1fe7a5f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3687765716c44efad5b4a28c6ecbc32b94d08f23667b9d1ed7fb39acc1fe7a5f-light.png" alt="(height &gt;= 0) == result" width="179" height="20" align="middle"></picture>

`result` is the inactive bit. It is true for every non-negative height, so on testnet4 the opcode stays inactive.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_Bip54SignalBit**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d12fceed97c5cab5aec1382aeea450482e0daef78b23c5b822851e799ae5a6b8-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d12fceed97c5cab5aec1382aeea450482e0daef78b23c5b822851e799ae5a6b8-light.png" alt="result == 15" width="96" height="16" align="middle"></picture>

The BIP54 version-bits deployment always uses signal bit 15, universally across mainnet, testnet, and regtest. This is a spec constant.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_Bip54StartTimeZero**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

The BIP54 deployment start time is 0 (UNIX epoch), meaning signaling is valid from any timestamp.

The BIP54 deployment timeout is <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/95c059b9a7f6296880abad914c7bf87146f76b2c848288036d0d217cfadd1e61-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/95c059b9a7f6296880abad914c7bf87146f76b2c848288036d0d217cfadd1e61-light.png" alt="2^{64}-1" width="53" height="19" align="middle"></picture> (never expires). This value exceeds the Z3 translator's literal range and is stated in prose rather than as a formula.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_BIP54ActivationThreshold**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/367eea8867c2075e43fbec634fa3eb635c2cdc988adda28cd68d62e1afc9b600-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/367eea8867c2075e43fbec634fa3eb635c2cdc988adda28cd68d62e1afc9b600-light.png" alt="result == \text{true}" width="109" height="16" align="middle"></picture>

Under precondition <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6f3f8222749c0cdeb7e05a85fd00e1a704e8956860f701005c5ab868e926286b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6f3f8222749c0cdeb7e05a85fd00e1a704e8956860f701005c5ab868e926286b-light.png" alt="height \geq threshold" width="138" height="19" align="middle"></picture>: `IsBip54ActiveAt` returns `true`. Proven in `spec_witnesses` with `#[requires(height >= threshold)]` and `#[ensures(result == true)]`.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_Bip54CoinbaseLocktime**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/68dec1a9dccac8e98c9d3df10fdc59c2a2d14409ff39a5ecafc6acc4f72edd31-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/68dec1a9dccac8e98c9d3df10fdc59c2a2d14409ff39a5ecafc6acc4f72edd31-light.png" alt="result == height - 1" width="153" height="19" align="middle"></picture>

The coinbase lock time is the previous height.

---

*5.4 BIP Validation Rules › 5.4.9 BIP54: Consensus Cleanup*

**Formula** (**F_Bip54CoinbaseSequence**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ac9ed340ec0e326843cfcab94c9afecaf7d9fee67673587390ca5e888533680c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ac9ed340ec0e326843cfcab94c9afecaf7d9fee67673587390ca5e888533680c-light.png" alt="(sequence != 4294967295) == result" width="261" height="20" align="middle"></picture>

The coinbase sequence is not `0xffffffff`.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceLockTimeMask**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8fd5b93b4b5b6eff866ecaacc08a2e6d2349672b725386d9e9f40a1ef254fe1a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8fd5b93b4b5b6eff866ecaacc08a2e6d2349672b725386d9e9f40a1ef254fe1a-light.png" alt="result &lt;= 65535" width="120" height="16" align="middle"></picture>

Extraction is bounded to the lower 16 bits: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f4f6605013b0888ed3c198abc7073a9b8753f6d7aa6de3dd68e52e65aa20ea32-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f4f6605013b0888ed3c198abc7073a9b8753f6d7aa6de3dd68e52e65aa20ea32-light.png" alt="0 \leq \text{result} \leq 65535" width="134" height="18" align="middle"></picture> for all <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ddc1a457982fa0b460ae81f139f08c03f1be42d616b18b9eae3a5170ea006d7a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ddc1a457982fa0b460ae81f139f08c03f1be42d616b18b9eae3a5170ea006d7a-light.png" alt="seq \in \mathbb{N}_{32}" width="70" height="19" align="middle"></picture>. The exact definition is <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b96f70d74209ccab7bd1f114a56c05b88459e7ee83fd821da11421967f745b7f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b96f70d74209ccab7bd1f114a56c05b88459e7ee83fd821da11421967f745b7f-light.png" alt="\text{result} = seq \mathbin{\&amp;} \text{0x0000FFFF}" width="197" height="19" align="middle"></picture>.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceTypeTimeWhenBit22Set**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When bit 22 of the sequence number is set (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/15a6a7c96ad897eb9e56492cbf016168db641083e890da5e675708618ae9bfde-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/15a6a7c96ad897eb9e56492cbf016168db641083e890da5e675708618ae9bfde-light.png" alt="(seq \mathbin{\&amp;} \text{0x00400000}) \neq 0" width="168" height="20" align="middle"></picture>), ExtractSequenceTypeFlag returns true (time-based relative locktime). The body evaluates to the same bitwise expression, which is nonzero under the precondition.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceTypeHeightWhenBit22Clear**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When bit 22 of the sequence number is clear (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fce7eaf3691c4a02c0e0cde4d9caeb96d59b2f0ae4b336669fc9df137303216a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fce7eaf3691c4a02c0e0cde4d9caeb96d59b2f0ae4b336669fc9df137303216a-light.png" alt="(seq \mathbin{\&amp;} \text{0x00400000}) = 0" width="168" height="20" align="middle"></picture>), ExtractSequenceTypeFlag returns false (block-height relative locktime). The body evaluates to the same bitwise expression, which is zero under the precondition.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceDisabledWhenBit31Set**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When bit 31 of the sequence number is set (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f10afb967efeea5ef01a4bdbcbbabd799d336994e0b0f9ec54f8033540642ebc-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f10afb967efeea5ef01a4bdbcbbabd799d336994e0b0f9ec54f8033540642ebc-light.png" alt="(seq \mathbin{\&amp;} \text{0x80000000}) \neq 0" width="168" height="20" align="middle"></picture>), IsSequenceDisabled returns true (relative locktime disabled). The body evaluates to the same bitwise expression, which is nonzero under the precondition.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceEnabledWhenBit31Clear**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When bit 31 of the sequence number is clear (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/626c4e0135e7a9639106d8af996a387ffe34c036a55032d4b66272e4a8b7edf9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/626c4e0135e7a9639106d8af996a387ffe34c036a55032d4b66272e4a8b7edf9-light.png" alt="(seq \mathbin{\&amp;} \text{0x80000000}) = 0" width="168" height="20" align="middle"></picture>), IsSequenceDisabled returns false (relative locktime enabled). The body evaluates to the same bitwise expression, which is zero under the precondition.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksDisabled**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When both minimum height and minimum time are <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7870a102031e600e74a02b211fb921966c44fd6cde72a2f86d800a5274ed919b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7870a102031e600e74a02b211fb921966c44fd6cde72a2f86d800a5274ed919b-light.png" alt="-1" width="25" height="16" align="middle"></picture> (no constraints active), EvaluateSequenceLocks always returns true. This is the base case: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/23462ca3249d90c029678b53638877bb280926bd2fdfe90102afd8216cc6c591-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/23462ca3249d90c029678b53638877bb280926bd2fdfe90102afd8216cc6c591-light.png" alt="-1 &lt; 0" width="54" height="16" align="middle"></picture> satisfies both guard conditions trivially.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksHeightNotMet**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>

When a minimum block height constraint is active (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1318ce040f23534a4bf3dff19c155a3783bcf648e0a4badb99409b11c21a0fee-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1318ce040f23534a4bf3dff19c155a3783bcf648e0a4badb99409b11c21a0fee-light.png" alt="\text{min\_height} \geq 0" width="109" height="19" align="middle"></picture>) and the current block height does not exceed it (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/32195970296223ccc81a51a415c7fc0954420c5cc3dfc7045e16ca468e0efc2b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/32195970296223ccc81a51a415c7fc0954420c5cc3dfc7045e16ca468e0efc2b-light.png" alt="\text{block\_height} \leq \text{min\_height}" width="187" height="19" align="middle"></picture>), EvaluateSequenceLocks returns false (locks not satisfied). The height guard `block_height > min_height` is false, short-circuiting the conjunction to false.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksHeightMet**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When a minimum block height constraint is active (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1318ce040f23534a4bf3dff19c155a3783bcf648e0a4badb99409b11c21a0fee-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1318ce040f23534a4bf3dff19c155a3783bcf648e0a4badb99409b11c21a0fee-light.png" alt="\text{min\_height} \geq 0" width="109" height="19" align="middle"></picture>) and the block height strictly exceeds it (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/694746ac5ed1e5b501f640ad07f5077a220099a7ba7542cc580b7180625660f4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/694746ac5ed1e5b501f640ad07f5077a220099a7ba7542cc580b7180625660f4-light.png" alt="\text{block\_height} &gt; \text{min\_height}" width="187" height="19" align="middle"></picture>), and there is no time constraint (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d06076647394921cd08fd5ccebda869da38882eddafa6c5adf4cab50cff937e5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d06076647394921cd08fd5ccebda869da38882eddafa6c5adf4cab50cff937e5-light.png" alt="\text{min\_time} &lt; 0" width="97" height="17" align="middle"></picture>), EvaluateSequenceLocks returns true (height locks satisfied).

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksTimeNotMet**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>

When a minimum timestamp constraint is active (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e8102b681b02111fb56257d68b1c7e49d85fdb0f37db01d41b7bd108d7ad5969-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e8102b681b02111fb56257d68b1c7e49d85fdb0f37db01d41b7bd108d7ad5969-light.png" alt="\text{min\_time} \geq 0" width="97" height="17" align="middle"></picture>) and the median time of the blocks before the block being judged does not exceed it (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/eeb49e44ffb25cb283bebe920882422cdaf7ecb25e26557dbc726589565b86c0-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/eeb49e44ffb25cb283bebe920882422cdaf7ecb25e26557dbc726589565b86c0-light.png" alt="\text{time} \leq \text{min\_time}" width="120" height="17" align="middle"></picture>), EvaluateSequenceLocks returns false (time locks not satisfied). The time guard `time > min_time` is false, short-circuiting the conjunction to false. Symmetric to F_EvalSeqLocksHeightNotMet. The parameter <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29ce5d68104bae547fe211e915dc7791d2d47e8fe12e458016c65b8fc09919f6-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29ce5d68104bae547fe211e915dc7791d2d47e8fe12e458016c65b8fc09919f6-light.png" alt="\text{time}" width="36" height="15" align="middle"></picture> is that median.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksTimeMet**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When a minimum timestamp constraint is active (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e8102b681b02111fb56257d68b1c7e49d85fdb0f37db01d41b7bd108d7ad5969-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e8102b681b02111fb56257d68b1c7e49d85fdb0f37db01d41b7bd108d7ad5969-light.png" alt="\text{min\_time} \geq 0" width="97" height="17" align="middle"></picture>) and the median time of the blocks before the block being judged strictly exceeds it (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6f8e33e2739de61358daaedd61b8d989cbe7a108efd716d70121bd301b685663-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6f8e33e2739de61358daaedd61b8d989cbe7a108efd716d70121bd301b685663-light.png" alt="\text{time} &gt; \text{min\_time}" width="120" height="17" align="middle"></picture>), and there is no height constraint (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b38fa4cfda712fbfcef06632515c549fd38b62d87aa6ec1a0f2d5056a7d85d2c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b38fa4cfda712fbfcef06632515c549fd38b62d87aa6ec1a0f2d5056a7d85d2c-light.png" alt="\text{min\_height} &lt; 0" width="109" height="19" align="middle"></picture>), EvaluateSequenceLocks returns true (time locks satisfied). Symmetric to F_EvalSeqLocksHeightMet. The parameter <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29ce5d68104bae547fe211e915dc7791d2d47e8fe12e458016c65b8fc09919f6-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/29ce5d68104bae547fe211e915dc7791d2d47e8fe12e458016c65b8fc09919f6-light.png" alt="\text{time}" width="36" height="15" align="middle"></picture> is that median.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_EvalSeqLocksBothMet**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When both a height constraint and a timestamp constraint are active and both are satisfied (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/694746ac5ed1e5b501f640ad07f5077a220099a7ba7542cc580b7180625660f4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/694746ac5ed1e5b501f640ad07f5077a220099a7ba7542cc580b7180625660f4-light.png" alt="\text{block\_height} &gt; \text{min\_height}" width="187" height="19" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6f8e33e2739de61358daaedd61b8d989cbe7a108efd716d70121bd301b685663-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6f8e33e2739de61358daaedd61b8d989cbe7a108efd716d70121bd301b685663-light.png" alt="\text{time} &gt; \text{min\_time}" width="120" height="17" align="middle"></picture>, with <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4550ac987393aafb42ed6876e4246ecc635cf1cbb44e556a2fbfa3fcd73ba4f1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4550ac987393aafb42ed6876e4246ecc635cf1cbb44e556a2fbfa3fcd73ba4f1-light.png" alt="min\_height \geq 0" width="113" height="19" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5d58aaeae71b501cced951e69516b849c0df6233d92cd8c9571259e404de9339-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5d58aaeae71b501cced951e69516b849c0df6233d92cd8c9571259e404de9339-light.png" alt="min\_time \geq 0" width="101" height="17" align="middle"></picture>), EvaluateSequenceLocks returns true. Both guard clauses evaluate to true, so their conjunction holds.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceTimeEncoding**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2617547b951f6e08e708a4eb036647ba7b9c39fa368477811fae40a5bd866e62-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2617547b951f6e08e708a4eb036647ba7b9c39fa368477811fae40a5bd866e62-light.png" alt="result \leq 33553920" width="132" height="18" align="middle"></picture>

The time-based sequence locktime value (in seconds) is bounded by <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7b642fe656fe6814e41e10299685dfb210e0bf44e74d201229b05905b742e5cd-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7b642fe656fe6814e41e10299685dfb210e0bf44e74d201229b05905b742e5cd-light.png" alt="65535 \times 512 = 33{,}553{,}920" width="182" height="18" align="middle"></picture> seconds. Under <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/48c5a03c5acc1ac30866f4ed20abcf9783a088c55ba3a64eb517e9cf0f023005-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/48c5a03c5acc1ac30866f4ed20abcf9783a088c55ba3a64eb517e9cf0f023005-light.png" alt="0 \leq value \leq 65535" width="133" height="18" align="middle"></picture> (from the 16-bit mask), <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/00e38606851d4d29e7f875f942ae4554297ed09d26e05c14853e7ca82e780904-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/00e38606851d4d29e7f875f942ae4554297ed09d26e05c14853e7ca82e780904-light.png" alt="result = value \times 512 \leq 33{,}553{,}920" width="243" height="19" align="middle"></picture>.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_SequenceLockHeightAdd**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7f5247ab34fa9d1522d88c1b1e30f754b21706a38cbb3d036d2d947e2c5a349a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7f5247ab34fa9d1522d88c1b1e30f754b21706a38cbb3d036d2d947e2c5a349a-light.png" alt="result \geq -1" width="88" height="18" align="middle"></picture>

Height-based BIP68 lock: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/27aeec4de6d846569a63dd4305989b4b66b918dd79f5e1a0c6c80524ce25386e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/27aeec4de6d846569a63dd4305989b4b66b918dd79f5e1a0c6c80524ce25386e-light.png" alt="required = ph + lock - 1" width="178" height="19" align="middle"></picture> with <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a89028da69b168a91b0d6c7ac374cdfd71dc9b6d6f1d6731fcfc493bf0eb1738-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a89028da69b168a91b0d6c7ac374cdfd71dc9b6d6f1d6731fcfc493bf0eb1738-light.png" alt="ph \geq 0" width="51" height="19" align="middle"></picture> and
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5988adf0db107ea6e6051c44333651dcf1cc8b13d1b37087fe40611e78346c4b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5988adf0db107ea6e6051c44333651dcf1cc8b13d1b37087fe40611e78346c4b-light.png" alt="0 \leq lock \leq 65535" width="123" height="18" align="middle"></picture> (**F_SequenceLockTimeMask**). The <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7870a102031e600e74a02b211fb921966c44fd6cde72a2f86d800a5274ed919b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7870a102031e600e74a02b211fb921966c44fd6cde72a2f86d800a5274ed919b-light.png" alt="-1" width="25" height="16" align="middle"></picture> is last-invalid
semantics.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_MtpIndex**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f0674e8bd0b50ea135f04167894ad1b68649a6743223894e693f69ea47fcec2c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f0674e8bd0b50ea135f04167894ad1b68649a6743223894e693f69ea47fcec2c-light.png" alt="result == t1" width="94" height="16" align="middle"></picture>

Even <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f6e8b454558ea35ff441a24cbd3a8eba43458ef0af81d91fa10718ecf8728836-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f6e8b454558ea35ff441a24cbd3a8eba43458ef0af81d91fa10718ecf8728836-light.png" alt="|T| = 2" width="54" height="20" align="middle"></picture>, already sorted <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2bfa26254e0d69a17d486f8860a7f35f6150f7ddb4035c3b77d5d5cc3b087216-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2bfa26254e0d69a17d486f8860a7f35f6150f7ddb4035c3b77d5d5cc3b087216-light.png" alt="t_0 \leq t_1" width="51" height="17" align="middle"></picture>: the upper middle is <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd5a98547907b35f653493f32cf963a3c043f30f39219b9d52144ece3d5a2310-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd5a98547907b35f653493f32cf963a3c043f30f39219b9d52144ece3d5a2310-light.png" alt="T[1] = t_1" width="67" height="20" align="middle"></picture>,
not <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b96fd4575a1466d519541c6485088810b7e6be3b2bd1c0ac61e20b76dab53d5b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b96fd4575a1466d519541c6485088810b7e6be3b2bd1c0ac61e20b76dab53d5b-light.png" alt="(t_0 + t_1)/2" width="78" height="20" align="middle"></picture>.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_MtpIndexN4**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0aaaae3961806093a7635e16a58664f7a2782466ed9ce3f777858ae4130ce7e5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0aaaae3961806093a7635e16a58664f7a2782466ed9ce3f777858ae4130ce7e5-light.png" alt="result == t2" width="94" height="16" align="middle"></picture>

Even <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e1fcc8525fbd072fea00ecb84f2e0409ee9a2df68899483701a2a36fd710ef73-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e1fcc8525fbd072fea00ecb84f2e0409ee9a2df68899483701a2a36fd710ef73-light.png" alt="|T| = 4" width="54" height="20" align="middle"></picture>, already sorted <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4fba566fa9833e6a250b1fcaa41da39e3f258c485712500ed2021a15ef00db54-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4fba566fa9833e6a250b1fcaa41da39e3f258c485712500ed2021a15ef00db54-light.png" alt="t_0 \leq t_1 \leq t_2 \leq t_3" width="120" height="17" align="middle"></picture>: the upper
middle is <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a23abf222e221a2dce7b1b4664c120f05bc1fb2986c37d1d416d76656d540f27-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a23abf222e221a2dce7b1b4664c120f05bc1fb2986c37d1d416d76656d540f27-light.png" alt="T[2] = t_2" width="67" height="20" align="middle"></picture>, not the mean of the two central values.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_MtpIndexN11**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/22d0e102a45f904452a59a5f81acb49adb5c0f32efff7b9b27b64ee5e0f7b77f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/22d0e102a45f904452a59a5f81acb49adb5c0f32efff7b9b27b64ee5e0f7b77f-light.png" alt="result == t5" width="94" height="16" align="middle"></picture>

The BIP113 window: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f29a64838db4d7679a4da95bf6855524d7cd91aa01e0c289cd047ae75d66bf3b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f29a64838db4d7679a4da95bf6855524d7cd91aa01e0c289cd047ae75d66bf3b-light.png" alt="|T| = 11" width="62" height="20" align="middle"></picture>, already sorted. <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/827c2df16f0cc02a3d7bd0f7cfd223b7c2778e5aa05486d644279cf4cc01e21c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/827c2df16f0cc02a3d7bd0f7cfd223b7c2778e5aa05486d644279cf4cc01e21c-light.png" alt="\lfloor 11/2 \rfloor = 5" width="80" height="20" align="middle"></picture>,
so the median is <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/201081cdc7147df0e5ec89fba430e4c6498842934635f6a07e28f056b9a6b375-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/201081cdc7147df0e5ec89fba430e4c6498842934635f6a07e28f056b9a6b375-light.png" alt="T[5] = t_5" width="67" height="20" align="middle"></picture>.
Even <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6471e3569685cef5191e4f1b80d028df3d6489bd8eb338e3d9c4463ee5151a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2a6471e3569685cef5191e4f1b80d028df3d6489bd8eb338e3d9c4463ee5151a-light.png" alt="n" width="14" height="12" align="middle"></picture> is only for a short chain; after 11 headers this is the live case.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_CsvVersionBelowTwoFails**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the stack disable bit is clear and the transaction version is less than 2, CSV fails.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_RelativeLockUnsignedVersion**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/857683ea46d6f5266c2691722246f482269331ccd5be03ed5a99946dff04ff1d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/857683ea46d6f5266c2691722246f482269331ccd5be03ed5a99946dff04ff1d-light.png" alt="result == (version \geq 2)" width="175" height="20" align="middle"></picture>

For a version word in <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/02e885fca633daea13b2a37618e8bf460c65a1fad1ae5a8ace20c47d8f682e2b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/02e885fca633daea13b2a37618e8bf460c65a1fad1ae5a8ace20c47d8f682e2b-light.png" alt="0 \ldots 2^{32}-1" width="79" height="19" align="middle"></picture>, BIP68 and CSV are enabled exactly when that unsigned word is at least 2. Wire `0xffffffff` and wire `0x80000000` both enable them. A signed compare of those words would treat them as negative and would not.

---

*5.5 Sequence Locks (BIP68)*

**Formula** (**F_CsvDisableBitSkipsVersion**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When the stack disable bit is set, CSV succeeds even if the transaction version is less than 2.

## 6. Economic Model

*6.1 Block Subsidy*

**Formula** (**F_SubsidyZeroAfter64**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1bca2df4282cac82634e292d3947bc5516700ed2b618db4753f89aefe8f09ab-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1bca2df4282cac82634e292d3947bc5516700ed2b618db4753f89aefe8f09ab-light.png" alt="\text{result} = 0" width="73" height="16" align="middle"></picture>

Post-condition holds under `requires(height >= HALVING_INTERVAL * 64)`. Full claim: ∀ h ≥ HALVING_INTERVAL × 64, GetBlockSubsidy(h) = 0.

---

*6.1 Block Subsidy*

**Formula** (**F_SubsidyZeroAfter33**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1bca2df4282cac82634e292d3947bc5516700ed2b618db4753f89aefe8f09ab-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1bca2df4282cac82634e292d3947bc5516700ed2b618db4753f89aefe8f09ab-light.png" alt="\text{result} = 0" width="73" height="16" align="middle"></picture>

Tight zero: post-condition holds under `requires(height >= HALVING_INTERVAL * 33)`. Arms <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5a525e7a6d750dbf49a7be6c20200b7a3dd1801bdd02b6160ea763a5ced70b99-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5a525e7a6d750dbf49a7be6c20200b7a3dd1801bdd02b6160ea763a5ced70b99-light.png" alt="k \geq 33" width="50" height="18" align="middle"></picture> are <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-light.png" alt="0" width="12" height="16" align="middle"></picture>. This is not the <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a4fecda9bb8d6f6a4564a8dc2f67073dd7ba18a53405ba0bc24855dd4da7cd9e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a4fecda9bb8d6f6a4564a8dc2f67073dd7ba18a53405ba0bc24855dd4da7cd9e-light.png" alt="k \geq 64" width="50" height="18" align="middle"></picture> undefined-shift guard.

---

*6.1 Block Subsidy*

**Formula** (**F_SubsidyPiecewise**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/69bd34397f56c8ebf0908cd21bb31fbd2ac1ca24f78231d2c19bb8537beaa952-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/69bd34397f56c8ebf0908cd21bb31fbd2ac1ca24f78231d2c19bb8537beaa952-light.png" alt="result \geq 0 \land result \leq INITIAL\_SUBSIDY" width="177" height="40" align="middle"></picture>

Full piecewise formula: result = INITIAL_SUBSIDY >> floor(h / HALVING_INTERVAL) for k < 64, else 0. The full formula on the real <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/066a9c9256237f6d539af90c6b5e9996f680a8b232dbe0cb1d0d65cd13b289ff-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/066a9c9256237f6d539af90c6b5e9996f680a8b232dbe0cb1d0d65cd13b289ff-light.png" alt="\text{GetBlockSubsidy}" width="124" height="19" align="middle"></picture> body, for symbolic height, including <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-light.png" alt="0" width="12" height="16" align="middle"></picture> when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d1ce606e0348e268caa190027b110578829a135ce08ba068a0f305da399abe76-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d1ce606e0348e268caa190027b110578829a135ce08ba068a0f305da399abe76-light.png" alt="\lfloor h/H \rfloor \geq 64" width="87" height="20" align="middle"></picture>, is proven by blvm-spec-lock formal verification of **F_SubsidyPiecewise**.

---

*6.1 Block Subsidy*

**Formula** (**F_SubsidyFloorHalf**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1bca2df4282cac82634e292d3947bc5516700ed2b618db4753f89aefe8f09ab-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1bca2df4282cac82634e292d3947bc5516700ed2b618db4753f89aefe8f09ab-light.png" alt="\text{result} = 0" width="73" height="16" align="middle"></picture>

Integer floor-half for all heights: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/980a0e38150dc7ff595c8cf0208a909a827d5f36a6be756e0a682f731eaa2c18-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/980a0e38150dc7ff595c8cf0208a909a827d5f36a6be756e0a682f731eaa2c18-light.png" alt="\text{GetBlockSubsidy}(h + H) = \text{GetBlockSubsidy}(h) \gg 1" width="196" height="40" align="middle"></picture>. The checked relation is <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f365e83c98f5fc8d34acd91caef08f22f9739480458944aeccca4b308b855311-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f365e83c98f5fc8d34acd91caef08f22f9739480458944aeccca4b308b855311-light.png" alt="\gg 1" width="33" height="16" align="middle"></picture>, which equals <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9fb44801bba82329b99e491b424b0b7cdcd34d2b8ae9a7b0894d3edcf4c30057-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9fb44801bba82329b99e491b424b0b7cdcd34d2b8ae9a7b0894d3edcf4c30057-light.png" alt="\lfloor \cdot / 2 \rfloor" width="39" height="20" align="middle"></picture> because the subsidy is non-negative. The odd-<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a1f58fd697b1db0781080a9ecb2cb90d7f5c71261d02383cc30af67c0fd65257-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a1f58fd697b1db0781080a9ecb2cb90d7f5c71261d02383cc30af67c0fd65257-light.png" alt="k" width="13" height="16" align="middle"></picture> set stays a remark. This is proven by blvm-spec-lock formal verification of **F_SubsidyFloorHalf**.

---

*6.2 Total Supply*

**Formula** (**F_TotalSupplyNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Non-negativity invariant: the total supply is always non-negative.

---

*6.2 Total Supply*

**Formula** (**F_TotalSupplyMonoStep**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9548df494a60165e75fdf940f38ed692695124a231a1a6946a0d5ca519bf3480-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9548df494a60165e75fdf940f38ed692695124a231a1a6946a0d5ca519bf3480-light.png" alt="result \geq supply" width="113" height="19" align="middle"></picture>

One-step monotonicity: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/195a81a25c1b5ee08874db31a0d47326c79f3d0496fbbc59989372d7438134db-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/195a81a25c1b5ee08874db31a0d47326c79f3d0496fbbc59989372d7438134db-light.png" alt="supply + subsidy \geq supply" width="189" height="19" align="middle"></picture> when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/12999193d09cdabfe7c38be149ea55455b086ad8743688aa9a6810cb89e0d10f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/12999193d09cdabfe7c38be149ea55455b086ad8743688aa9a6810cb89e0d10f-light.png" alt="supply \geq 0" width="79" height="19" align="middle"></picture>,
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/05081367ea26b60df8b33d108ec5cdff59e87be21ddf0e906ce3ea8a035e77a3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/05081367ea26b60df8b33d108ec5cdff59e87be21ddf0e906ce3ea8a035e77a3-light.png" alt="subsidy \geq 0" width="87" height="19" align="middle"></picture>, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/709a14bdfad030e1194ffef195722fc53b29d26cb658b7d9e11b7241f8a0ed73-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/709a14bdfad030e1194ffef195722fc53b29d26cb658b7d9e11b7241f8a0ed73-light.png" alt="supply \leq M_{max}" width="110" height="19" align="middle"></picture>, and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b5e9534b935db3a9d1e2755dee807894bab5713142ca924abaa37e6cd1bbc3b8-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b5e9534b935db3a9d1e2755dee807894bab5713142ca924abaa37e6cd1bbc3b8-light.png" alt="subsidy \leq M_{max}" width="118" height="19" align="middle"></picture>. The <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9e75e53f32c8582a6bc231ba5d813d29039128982e1870f6d7920ea0e1d4496a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9e75e53f32c8582a6bc231ba5d813d29039128982e1870f6d7920ea0e1d4496a-light.png" alt="\forall" width="15" height="15" align="middle"></picture> over
heights is this step plus **F_SubsidyPiecewise** (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/05081367ea26b60df8b33d108ec5cdff59e87be21ddf0e906ce3ea8a035e77a3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/05081367ea26b60df8b33d108ec5cdff59e87be21ddf0e906ce3ea8a035e77a3-light.png" alt="subsidy \geq 0" width="87" height="19" align="middle"></picture>).

---

*6.2 Total Supply*

**Formula** (**F_TotalSupplyBound**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9c035bbd8a101f283ca5793d07d2b8f268f5f41ab56393c9035a72d293e515ed-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9c035bbd8a101f283ca5793d07d2b8f268f5f41ab56393c9035a72d293e515ed-light.png" alt="result \leq \text{MAX\_MONEY}" width="174" height="18" align="middle"></picture>

Overflow-guard invariant: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5df28d3fc05a658eb0bdd093ae5dc8fa16795f7d0667dc63c6a34d283efa3bb0-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5df28d3fc05a658eb0bdd093ae5dc8fa16795f7d0667dc63c6a34d283efa3bb0-light.png" alt="result \leq \text{MAX\_MONEY}" width="174" height="18" align="middle"></picture>. Issued supply is strictly below this cap (Theorems 6.2.3 and 6.1.2).

---

*6.2 Total Supply*

**Formula** (**F_TotalSupplyExact**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9a38cf7e5f3462e4412ca2903cda80716a72a1a4d0b27c3ed494fc96c4fb42e3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9a38cf7e5f3462e4412ca2903cda80716a72a1a4d0b27c3ed494fc96c4fb42e3-light.png" alt="result == 2099999997690000" width="208" height="16" align="middle"></picture>

Issued supply after 33 halvings:
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/247210142011e5c01805283d83fab4702d98261ca8bb7e3b4ba0fff846c327bd-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/247210142011e5c01805283d83fab4702d98261ca8bb7e3b4ba0fff846c327bd-light.png" alt="H \sum_{k=0}^{32} (\text{INITIAL\_SUBSIDY} \gg k) = 2{,}099{,}999{,}997{,}690{,}000" width="245" height="44" align="middle"></picture>.

---

*6.2 Total Supply*

**Formula** (**F_IssuedSupplyBelowCap**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b8f03bdd96e56815e714db4a6664087490822a381ffde2f0830fa02108c210e1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b8f03bdd96e56815e714db4a6664087490822a381ffde2f0830fa02108c210e1-light.png" alt="result \leq MAX\_MONEY" width="183" height="18" align="middle"></picture>

Same unrolled sum as **F_TotalSupplyExact**. Issued supply is
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d930c08a74d7a9e14269a5c1cdf57d57a438d990b87ed205f12745870941cea1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d930c08a74d7a9e14269a5c1cdf57d57a438d990b87ed205f12745870941cea1-light.png" alt="2{,}310{,}000" width="69" height="18" align="middle"></picture> sat below the overflow cap. Does not rewrite **F_TotalSupplyBound**.

---

*6.5 Fee Market*

**Formula** (**F_FeeNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Non-negativity of transaction fees for valid transactions when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1a75f084a938dd7d73a95771f1727b2f04dffca43f3c10573b97aaaef800dfa4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1a75f084a938dd7d73a95771f1727b2f04dffca43f3c10573b97aaaef800dfa4-light.png" alt="total\_in \geq total\_out \geq 0" width="169" height="18" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/43eb1c059ee2c65b85fcac5c08ace3373c6624f24d8ff7abdbada1c2480aa4a9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/43eb1c059ee2c65b85fcac5c08ace3373c6624f24d8ff7abdbada1c2480aa4a9-light.png" alt="total\_in \leq M_{max}" width="118" height="18" align="middle"></picture>: total input value must be at least total output value, so the fee difference is always non-negative.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/36b475c7a4060f7a954439fd96a8b52582caf126cb6b03c0bea63e95176f1cc5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/36b475c7a4060f7a954439fd96a8b52582caf126cb6b03c0bea63e95176f1cc5-light.png" alt="\text{Fee}(tx, us) = \sum_{i \in tx.inputs} us(i.prevout).value - \sum_{o \in tx.outputs} o.value" width="254" height="80" align="middle"></picture>

## 7. Proof of Work

*7.1 Difficulty Adjustment*

**Formula** (**F_ExpandTargetDomain**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/cf5011654a5d1e0531f0050efdec9c39be88e4e96437be22e6b5b0300d99b2f0-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/cf5011654a5d1e0531f0050efdec9c39be88e4e96437be22e6b5b0300d99b2f0-light.png" alt="\text{requires}(bits &gt; 0)" width="127" height="20" align="middle"></picture>

A compact word of zero expands to zero. It is not proof of work.

Where:
- <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f1813bcc60155a85c3edfdfa82fb66be9d5abb3e96fd0282a54bbad46fec1dfb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f1813bcc60155a85c3edfdfa82fb66be9d5abb3e96fd0282a54bbad46fec1dfb-light.png" alt="\text{exponent} = (bits \gg 24) \land 0xff" width="221" height="20" align="middle"></picture>
- <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/765577c766304b7a280c245d15058bb1efa616b6d99f8566e48247fe3614af72-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/765577c766304b7a280c245d15058bb1efa616b6d99f8566e48247fe3614af72-light.png" alt="\text{mantissa} = bits \land 0x007fffff" width="216" height="19" align="middle"></picture> (23-bit mantissa; bit `0x00800000` of the compact word lies outside this field)

- **Domain (compact exponent):** Let <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/56595b9a1c68deefcccd1d557d3a38ff238edc69210da90556e26d31786b5997-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/56595b9a1c68deefcccd1d557d3a38ff238edc69210da90556e26d31786b5997-light.png" alt="e = \text{exponent}" width="97" height="17" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5e616b4c69d32df94aa6b5406f7b1e77933b77e3dfc40b8f732ac7ad2b57e0a0-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5e616b4c69d32df94aa6b5406f7b1e77933b77e3dfc40b8f732ac7ad2b57e0a0-light.png" alt="m = \text{mantissa}" width="101" height="15" align="middle"></picture>. <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/546aec4ed4e9789812b5152c7bd2295bc2f580e4cfe7e280ccf71da5c91f3792-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/546aec4ed4e9789812b5152c7bd2295bc2f580e4cfe7e280ccf71da5c91f3792-light.png" alt="m = 0" width="48" height="16" align="middle"></picture> expands to <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-light.png" alt="0" width="12" height="16" align="middle"></picture>. For <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/74d63db089612420d2795441963744c167ca4a305b6254520969f97f8d778446-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/74d63db089612420d2795441963744c167ca4a305b6254520969f97f8d778446-light.png" alt="e \le 3" width="41" height="17" align="middle"></picture> the mantissa shifts right by <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b17f01c2e2bef0a8912fb76e8b811c0135c874502442d1742bfce56bdc313875-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b17f01c2e2bef0a8912fb76e8b811c0135c874502442d1742bfce56bdc313875-light.png" alt="8(3-e)" width="60" height="20" align="middle"></picture> bits. For <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/13127b10a15cbef2dfe450274d9519c98cbacc69aa6289228e70a0341c570127-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/13127b10a15cbef2dfe450274d9519c98cbacc69aa6289228e70a0341c570127-light.png" alt="e &gt; 3" width="41" height="16" align="middle"></picture> it shifts left by <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1ae022a4d923d40f4af1aff0eddc9e827f0d485840d3b5ad1d781506cf82b264-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1ae022a4d923d40f4af1aff0eddc9e827f0d485840d3b5ad1d781506cf82b264-light.png" alt="8(e-3)" width="60" height="20" align="middle"></picture> bits. The encoding overflows when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/48d6ec5e75806cd30af0629f38c8eb91d96a22d5347f74bfd1afd0c63b773c03-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/48d6ec5e75806cd30af0629f38c8eb91d96a22d5347f74bfd1afd0c63b773c03-light.png" alt="m \neq 0" width="48" height="20" align="middle"></picture> and (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/054f2fec1551d1e5032d3a8c3066dd0c84a8c051c88a71088fc184ddab1ddb29-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/054f2fec1551d1e5032d3a8c3066dd0c84a8c051c88a71088fc184ddab1ddb29-light.png" alt="e &gt; 34" width="49" height="16" align="middle"></picture>, or <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/18201047f85fa95bb61fa82172458b140b830f723ae85d0e1a67ccaf0fbe86cd-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/18201047f85fa95bb61fa82172458b140b830f723ae85d0e1a67ccaf0fbe86cd-light.png" alt="m &gt; 255" width="64" height="16" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6524077d461399797ee710f43e6a226b44f9f3aef5cbb2a26daf9338d5a57e66-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6524077d461399797ee710f43e6a226b44f9f3aef5cbb2a26daf9338d5a57e66-light.png" alt="e &gt; 33" width="49" height="16" align="middle"></picture>, or <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8f001bd10f8aa3d0a713242465fa624d6fa844d784356551e29ce771bafcc842-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8f001bd10f8aa3d0a713242465fa624d6fa844d784356551e29ce771bafcc842-light.png" alt="m &gt; 65535" width="80" height="16" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/11cae2b80d778634527964a1adf34fc10c31e4d983874274b310b0b185fa1d21-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/11cae2b80d778634527964a1adf34fc10c31e4d983874274b310b0b185fa1d21-light.png" alt="e &gt; 32" width="49" height="16" align="middle"></picture>).

*Proof*: Compact encoding is one exponent byte (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3fb7c470c567ef055c0fc61e4726c00ac0fe5258ded7617f9fc473b4f81cfa70-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3fb7c470c567ef055c0fc61e4726c00ac0fe5258ded7617f9fc473b4f81cfa70-light.png" alt="e" width="12" height="12" align="middle"></picture>) and a 23-bit mantissa <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4409d29333fd9532a21c8457c8c6798909babfdbba0bb5a763eb0da10e02fef5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4409d29333fd9532a21c8457c8c6798909babfdbba0bb5a763eb0da10e02fef5-light.png" alt="m" width="19" height="12" align="middle"></picture>. The shift and overflow cases are Theorem 7.1.1.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_ExpandTargetZeroMantissa**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>

When the 23-bit mantissa of the compact bits word is zero (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0232f2457bae7fdff6a86b517f66ce0b3c8d445bf576dc441bfdc2b32082bf96-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0232f2457bae7fdff6a86b517f66ce0b3c8d445bf576dc441bfdc2b32082bf96-light.png" alt="bits \mathbin{\&amp;} \text{0x007FFFFF} = 0" width="172" height="16" align="middle"></picture>), the expanded target is zero.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_ExpandTargetNonZeroMantissa**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f3c3b4337391de378f1c6ead8d3bc2f3fb4807d3622db30e9ee7760b17398155-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f3c3b4337391de378f1c6ead8d3bc2f3fb4807d3622db30e9ee7760b17398155-light.png" alt="result \neq 0" width="76" height="20" align="middle"></picture>

A nonzero mantissa field has a nonzero sentinel. The expanded target is a separate value. It is zero when the right shift <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b17f01c2e2bef0a8912fb76e8b811c0135c874502442d1742bfce56bdc313875-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b17f01c2e2bef0a8912fb76e8b811c0135c874502442d1742bfce56bdc313875-light.png" alt="8(3-e)" width="60" height="20" align="middle"></picture> drops every bit: every exponent <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-light.png" alt="0" width="12" height="16" align="middle"></picture>, exponent <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/091fd854adee8dd6a3b370a578821f0c46ce53df8ed9d53c243eb366dc556af8-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/091fd854adee8dd6a3b370a578821f0c46ce53df8ed9d53c243eb366dc556af8-light.png" alt="1" width="12" height="15" align="middle"></picture> with mantissa below <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d4d1509d1886c4b2ac0fd41a7256e4495ac2195bce95b73313ab536b3cd7c201-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d4d1509d1886c4b2ac0fd41a7256e4495ac2195bce95b73313ab536b3cd7c201-light.png" alt="2^{16}" width="25" height="18" align="middle"></picture>, and exponent <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2130bc7f086740b3354a18ab828669abe82d50bfa981242faed89523893d9741-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2130bc7f086740b3354a18ab828669abe82d50bfa981242faed89523893d9741-light.png" alt="2" width="12" height="15" align="middle"></picture> with mantissa below <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/753939d93a64ec76ea0baae421eab89e03b8135b3829817d8d60fa69cf4da886-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/753939d93a64ec76ea0baae421eab89e03b8135b3829817d8d60fa69cf4da886-light.png" alt="256" width="28" height="16" align="middle"></picture>. A nonzero mantissa otherwise expands to a nonzero target when the encoding does not overflow.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_ExpandTargetExponent**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3ab7f3e824b2fc0e964a0fe6c14ec93d1f445f4a8afc109651638a90d64dfe4e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3ab7f3e824b2fc0e964a0fe6c14ec93d1f445f4a8afc109651638a90d64dfe4e-light.png" alt="result \leq 255" width="92" height="18" align="middle"></picture>

The exponent byte extracted from compact bits (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0ef775e3b71f6262f07222c40c4f6087a672f138a243f236a994a247b2729806-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0ef775e3b71f6262f07222c40c4f6087a672f138a243f236a994a247b2729806-light.png" alt="\text{exponent} = (bits \gg 24) \mathbin{\&amp;} \text{0xFF}" width="225" height="20" align="middle"></picture>) is always in the range <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1160d809961793187ea89368fa52967cdf42646a269976de8f1eb33c524164bb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1160d809961793187ea89368fa52967cdf42646a269976de8f1eb33c524164bb-light.png" alt="[0, 255]" width="53" height="20" align="middle"></picture>. The bitwise AND with <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/da9ffbd5b64903bc5f7129baa5280dfa97b4db5497268f9cd6b76fdc26f06ee2-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/da9ffbd5b64903bc5f7129baa5280dfa97b4db5497268f9cd6b76fdc26f06ee2-light.png" alt="\text{0xFF}" width="42" height="16" align="middle"></picture> masks to exactly 8 bits, bounding the result to at most 255.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_RetargetIntervalCount**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f3ec8b46340e3d9fe6e7eb87d8766877a16125c6f6683689283eaf53b945442c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f3ec8b46340e3d9fe6e7eb87d8766877a16125c6f6683689283eaf53b945442c-light.png" alt="result == 2015" width="112" height="16" align="middle"></picture>

A <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/de4944ec43988631f42460ece3dda5f1cdfe395391ca2f6bdfd86f59209ef7c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/de4944ec43988631f42460ece3dda5f1cdfe395391ca2f6bdfd86f59209ef7c1-light.png" alt="D = 2016" width="71" height="16" align="middle"></picture>-block window measures <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0d3623bf9a8ebba05aeda3297bf4be655eeacf31e4e9ee756cb0c60c3ba2df8a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0d3623bf9a8ebba05aeda3297bf4be655eeacf31e4e9ee756cb0c60c3ba2df8a-light.png" alt="D-1 = 2015" width="99" height="17" align="middle"></picture> inter-block intervals
(`prev_last.time - prev_first.time`).
This is the lockable integer claim. It does not lock a real-valued fixed point.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_NextWorkClamped**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3ab5b87628f74dcb3743e672692876d39bf66a73dbeb33205a17d4da1f8ffedb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3ab5b87628f74dcb3743e672692876d39bf66a73dbeb33205a17d4da1f8ffedb-light.png" alt="result \leq 486604799" width="140" height="18" align="middle"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7eda629a6f322b068ff56a2f37666c22ec2049b99e52836fd2bf0b335d76148d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7eda629a6f322b068ff56a2f37666c22ec2049b99e52836fd2bf0b335d76148d-light.png" alt="\text{GetNextWorkRequired}" width="166" height="19" align="middle"></picture> clamps compact bits to
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/86e906735c3bba43f0c374271ff20fc2b53cf9348081c63925d975716e87f000-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/86e906735c3bba43f0c374271ff20fc2b53cf9348081c63925d975716e87f000-light.png" alt="\text{MAX\_TARGET} = \text{0x1d00ffff} = 486604799" width="209" height="40" align="middle"></picture>. It does not reject <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-light.png" alt="0" width="12" height="16" align="middle"></picture>.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_Bip94BitsFromFirst**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7ebdbec88b66f846fdade5ab64b6381f00b5fe291be2a226c64a62fd08731046-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7ebdbec88b66f846fdade5ab64b6381f00b5fe291be2a226c64a62fd08731046-light.png" alt="result == first\_bits" width="146" height="19" align="middle"></picture>

When BIP94 is enforced, the retarget base is the first block of the period.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_Bip94BitsFromLast**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3b99ffaaca15e4bb09dc9f4d1bdc5b28c2b7e7185ba400729111c76b7e3a8cad-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/3b99ffaaca15e4bb09dc9f4d1bdc5b28c2b7e7185ba400729111c76b7e3a8cad-light.png" alt="result == last\_bits" width="138" height="18" align="middle"></picture>

When BIP94 is not enforced, the retarget base is the last block of the period.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_Bip94Timewarp**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/45eb352dcf307be1c5ef347ebb7d700aee855b4bdb718cd80d4efd11d48f984f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/45eb352dcf307be1c5ef347ebb7d700aee855b4bdb718cd80d4efd11d48f984f-light.png" alt="(timestamp + 600 &gt;= parent\_time) == result" width="256" height="40" align="middle"></picture>

For a parent at least 600 seconds old, the addition form is the same bound as <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/00f5d82e035a8cd289dfdd3f4d1917f9c44029bf44fcacadd76e183964cc1368-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/00f5d82e035a8cd289dfdd3f4d1917f9c44029bf44fcacadd76e183964cc1368-light.png" alt="\text{parent}.\text{time} - 600" width="129" height="18" align="middle"></picture>.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_Bip94TimewarpOffBoundary**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

The 600-second check applies on a difficulty-period boundary. Off that boundary the check does not reject.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_OffBoundaryParentBits**):
Off a difficulty boundary, testnet, testnet4, and regtest use the proof-of-work limit when the header timestamp is more than two target spacings after the parent, and otherwise walk back over minimum-difficulty headers to the last non-limit bits in the period. At a retarget the allowance does not apply. A network that does not allow the limit keeps the parent bits.

---

*7.1 Difficulty Adjustment*

**Formula** (**F_HeaderBitsMatchRequired**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd0ecee947db45de5a3509cc07eb92fd1337a5b969cac27761748cab3e9c1fa5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd0ecee947db45de5a3509cc07eb92fd1337a5b969cac27761748cab3e9c1fa5-light.png" alt="(header\_bits == required\_bits) == result" width="220" height="40" align="middle"></picture>

---

*7.2 Block Validation*

**Formula** (**F_ProofNegativeCompactRejected**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

Compact bit `0x00800000` makes CheckProofOfWork false before the hash is compared.

---

*7.2 Block Validation*

**Formula** (**F_ProofEqualHashAccepted**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

A header hash equal to a positive expanded target meets the proof-of-work check. A hash one unit above that target does not.

## 8. Security Properties

*8.4 Merkle Tree Security › 8.4.1 ComputeMerkleRoot*

**Formula** (**F_MerkleMutationRejected**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

If any adjacent pair on an unpadded level is equal, the merkle function reports the mutation. The copy appended for an odd level is not a mutation: when no unpadded pair is equal, the result is not the mutation error.

## 11. Advanced Features

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Formula** (**F_WeightEquiv**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e341c531e5ef23aef22f7c6b34c2f5a6cb68e586ae3404c422c7c1a03873e87-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8e341c531e5ef23aef22f7c6b34c2f5a6cb68e586ae3404c422c7c1a03873e87-light.png" alt="result == 4 * base + wit" width="176" height="17" align="middle"></picture>

Under <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/51b52bd5bec581b8fa890668cb71e6aaa1510ccea5a42fb5dd3389b006573f75-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/51b52bd5bec581b8fa890668cb71e6aaa1510ccea5a42fb5dd3389b006573f75-light.png" alt="total = base + wit" width="131" height="17" align="middle"></picture>, when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d705ba15f5d5600becde9d573430d8e07658ab91fbde4d56f3d0cb7193e076e3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d705ba15f5d5600becde9d573430d8e07658ab91fbde4d56f3d0cb7193e076e3-light.png" alt="0 \leq base \leq W_{max}" width="124" height="18" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7602e0e0bf348874a3d22234265e73e93005a82550dabb96e6f0f506a7a8f280-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7602e0e0bf348874a3d22234265e73e93005a82550dabb96e6f0f506a7a8f280-light.png" alt="0 \leq wit \leq W_{max}" width="117" height="18" align="middle"></picture>, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8410ae5c89e01130241b0de8f7c3fecee011cc88c1953fd8dd11335c71e06556-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8410ae5c89e01130241b0de8f7c3fecee011cc88c1953fd8dd11335c71e06556-light.png" alt="3 \times base + total = 4 \times base + wit" width="236" height="17" align="middle"></picture>. **F_WeightToVSizeFloor** / **F_WeightToVSizeCeiling**
are a different claim.

---

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Formula** (**F_StrippedSizeCountsScripts**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/434082f006a8f9f1f51ba14ec9b6a0d933acdf415e7577bedff69dc9b6142efc-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/434082f006a8f9f1f51ba14ec9b6a0d933acdf415e7577bedff69dc9b6142efc-light.png" alt="result \geq script\_sig + script\_pubkey" width="248" height="19" align="middle"></picture>

The stripped size counts every byte of `script_sig` and `script_pubkey`. A one-byte length placeholder with the script bytes omitted is not the stripped size, so a block of large scripts stays under the weight limit only when those bytes are actually absent.

---

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Formula** (**F_WeightToVSizeFloor**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2ef25cb78206c94769cfee9489e8e15823dd38c09acb46d5358576001331c5a7-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/2ef25cb78206c94769cfee9489e8e15823dd38c09acb46d5358576001331c5a7-light.png" alt="result \geq weight / 4" width="131" height="20" align="middle"></picture>

The virtual size (vsize) is at least the floor of weight divided by 4: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d7f76ffd8c590313f0ecc6b8f0ca0eebb99ade82fda9b1a36f4242f4a5ec84a9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d7f76ffd8c590313f0ecc6b8f0ca0eebb99ade82fda9b1a36f4242f4a5ec84a9-light.png" alt="\text{vsize} = \lceil weight/4 \rceil \geq \lfloor weight/4 \rfloor" width="235" height="20" align="middle"></picture>. Ceiling division is always ≥ floor division.

---

*11.1 Segregated Witness (SegWit) › 11.1.1 Weight and Size Calculations*

**Formula** (**F_WeightToVSizeCeiling**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9dbc38a6d2e046acecb9689e5fd1dc3ae123db04a05ffc18de747cdb9fbb9174-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9dbc38a6d2e046acecb9689e5fd1dc3ae123db04a05ffc18de747cdb9fbb9174-light.png" alt="result \leq weight / 4 + 1" width="158" height="20" align="middle"></picture>

The virtual size is at most one more than the floor of weight divided by 4: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/cf671700f1e5eecb21808d1f8bf05ac33c1129c91400e1fd6d0b1888bff7aa80-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/cf671700f1e5eecb21808d1f8bf05ac33c1129c91400e1fd6d0b1888bff7aa80-light.png" alt="\lceil weight/4 \rceil \leq \lfloor weight/4 \rfloor + 1" width="208" height="20" align="middle"></picture>. This bounds the ceiling to within 1 of the floor. Together with F_WeightToVSizeFloor, this characterizes ceiling division exactly.

---

*11.1 Segregated Witness (SegWit) › 11.1.2 Witness Structure Validation*

**Formula** (**F_WitnessEmptyByLength**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When the witness stack has zero elements (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6de43f7179b25feb8a8069832aa6b6dfb1e8d5b76c48ccb4b1bfae45927a10c3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/6de43f7179b25feb8a8069832aa6b6dfb1e8d5b76c48ccb4b1bfae45927a10c3-light.png" alt="|w| = 0" width="54" height="20" align="middle"></picture>), IsWitnessEmpty always returns true. The outer emptiness check `is_empty()` returns true immediately.

---

*11.1 Segregated Witness (SegWit) › 11.1.2 Witness Structure Validation*

**Formula** (**F_WitnessStackNullByLength**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/64356f47762a9192cc1d5e4369072d2d77d61f0db70699d4721ad486698b81db-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/64356f47762a9192cc1d5e4369072d2d77d61f0db70699d4721ad486698b81db-light.png" alt="(len == 0) == result" width="156" height="20" align="middle"></picture>

A witness stack is absent exactly when it has no items. One empty item is still present.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessProgramLength20Valid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When the witness program length is exactly 20 bytes, ValidateWitnessProgramLength returns true (P2WPKH).

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessProgramLength32Valid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When the witness program length is exactly 32 bytes, ValidateWitnessProgramLength returns true (P2WSH or P2TR).

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessProgramLengthInvalid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the witness program length is neither 20 nor 32 bytes, ValidateWitnessProgramLength returns false (invalid length).

A witness program version byte is `OP_0` (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fd681401f4a978ad039c384466f416990f68fed477a80e2b1925799a6b6aab5b-light.png" alt="0" width="12" height="16" align="middle"></picture>) or `OP_1` through `OP_16` (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b99cd21a8bdcd41a15583ebc097e445fa6c5b55fc63537ec4126a0733b16e916-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b99cd21a8bdcd41a15583ebc097e445fa6c5b55fc63537ec4126a0733b16e916-light.png" alt="81" width="20" height="16" align="middle"></picture> through <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c63803fa6e0591e126a3987f06902323ab0a7fabdbc2305ce9a06d201ceab30c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c63803fa6e0591e126a3987f06902323ab0a7fabdbc2305ce9a06d201ceab30c-light.png" alt="96" width="20" height="16" align="middle"></picture>). `OP_1NEGATE` (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/92dc522b88291c78c02b3a318c488290298df8a3a893896c76b4126a6c8e189d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/92dc522b88291c78c02b3a318c488290298df8a3a893896c76b4126a6c8e189d-light.png" alt="79" width="20" height="16" align="middle"></picture>) and `OP_RESERVED` (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1aa2e1b0baf68ff8253365fd82f1839e52c12a09ba46f58be2ca3fe63fb84a2d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1aa2e1b0baf68ff8253365fd82f1839e52c12a09ba46f58be2ca3fe63fb84a2d-light.png" alt="80" width="20" height="16" align="middle"></picture>) are ordinary opcodes. A native version-1 32-byte program is spent under the block script mask, including before height 709,632. That height is not the spending gate.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessVersionRejected**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When `op` is 79 (`OP_1NEGATE`) or 80 (`OP_RESERVED`), the opcode is not a witness version.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessVersionAccepted**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

When `op` is 0 (`OP_0`), 81 (`OP_1`), or 96 (`OP_16`), the opcode is a witness version.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessPayloadByte**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/839c13ddf207b177a3d7ab6102a30c323b4100965fcbfb378517d3915c681a91-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/839c13ddf207b177a3d7ab6102a30c323b4100965fcbfb378517d3915c681a91-light.png" alt="result == (byte * (byte - 128) != 0)" width="253" height="20" align="middle"></picture>

A one-byte payload, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e4759092363434af1afbce09642e7a252cddb1db7179ac5a40454e7ef6c81ef1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e4759092363434af1afbce09642e7a252cddb1db7179ac5a40454e7ef6c81ef1-light.png" alt="0 \leq byte &lt; 2^{8}" width="98" height="21" align="middle"></picture>, is a true program exactly when that byte is neither `0x00` nor `0x80`.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_WitnessPayloadEmpty**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/dda8f7f3c60a0d6678e8638853ed801560ef4c2f0df9f94257cbad07e49911c5-light.png" alt="result = 0" width="76" height="16" align="middle"></picture>

An empty payload is not a true program.

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_CastToBoolSummary**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4909648e311f2190e2c342ba4c3e6f414ba0bbaa80a286771b8ff4ca3aaee180-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4909648e311f2190e2c342ba4c3e6f414ba0bbaa80a286771b8ff4ca3aaee180-light.png" alt="result == (len &gt;= 1 \&amp;\&amp; (prefix\_nonzero != 0 || (last != 0 \&amp;\&amp; last != 128)))" width="240" height="59" align="middle"></picture>

---

*11.1 Segregated Witness (SegWit) › 11.1.3 Witness Program Extraction*

**Formula** (**F_UpgradableProgramShape**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/bddbafc3021d5573a1310396cd221bc7690931270430b590003944e1dc05e9e3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/bddbafc3021d5573a1310396cd221bc7690931270430b590003944e1dc05e9e3-light.png" alt="result == (script\_sig\_len == 0 \&amp;\&amp; witness\_flag != 0 \&amp;\&amp; discourage == 0 \&amp;\&amp; len &gt;= 1 \&amp;\&amp; (prefix\_nonzero != 0 || (last != 0 \&amp;\&amp; last != 128)))" width="256" height="97" align="middle"></picture>

The program accepts exactly when those gates are open and the payload summary is true.

---

*11.1 Segregated Witness (SegWit) › 11.1.5 Witness Commitment Validation*

**Formula** (**F_WitnessCommitmentShape**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f09ad51ed247e08ce601b2fd4fb62e621f1b1e435800c1001d8a74c41da8dff3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f09ad51ed247e08ce601b2fd4fb62e621f1b1e435800c1001d8a74c41da8dff3-light.png" alt="result == ((has\_commitment == 0 \&amp;\&amp; any\_witness == 0) || (has\_commitment != 0 \&amp;\&amp; reserved\_len == 32 \&amp;\&amp; stored == implied\_hash(root, nonce)))" width="265" height="97" align="middle"></picture>

---

*11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)*

**Formula** (**F_NestedRedeemPushCanonical**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

The scriptSig of a nested witness spend is the canonical push of the redeem script and nothing else. A 22-byte or 34-byte redeem uses a direct push. `OP_PUSHDATA1` of that redeem fails.

---

*11.1 Segregated Witness (SegWit) › 11.1.8 Nested SegWit (P2WSH-in-P2SH, P2WPKH-in-P2SH)*

**Formula** (**F_P2shUnknownWitnessSucceeds**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

A P2SH redeem that is a witness program, but not a 20-byte or 32-byte version-0 program, is not taproot. With the discourage-upgradable flag clear and a canonical redeem push, the spend succeeds and the witness bytes are ignored. An invalid version-0 length still fails.

---

*11.2 Taproot*

**Formula** (**F_TaprootActivationMainnet**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/269afedbdb933667cd7d6a434eaf4086e017dfb195b19007fbd9b0e5a3916258-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/269afedbdb933667cd7d6a434eaf4086e017dfb195b19007fbd9b0e5a3916258-light.png" alt="result == 709632" width="128" height="16" align="middle"></picture>

On mainnet (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a05305b9061da2a8799d447c1a04322cf68ec0e2f7f37f445a01d0cac2ff53d6-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a05305b9061da2a8799d447c1a04322cf68ec0e2f7f37f445a01d0cac2ff53d6-light.png" alt="\text{network} = 0" width="90" height="16" align="middle"></picture>), TaprootActivationHeight returns 709,632 exactly.

---

*11.2 Taproot*

**Formula** (**F_TaprootActivationTestnet**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/451acf823a5933841bde191d27daed84f82d750095b432c346efcf475f7b1cb4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/451acf823a5933841bde191d27daed84f82d750095b432c346efcf475f7b1cb4-light.png" alt="result == 2011968" width="136" height="16" align="middle"></picture>

On testnet (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/57ce94392907c33d84aa7448805768e65dc36a12f4962b69d6846638135c80e7-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/57ce94392907c33d84aa7448805768e65dc36a12f4962b69d6846638135c80e7-light.png" alt="\text{network} = 1" width="90" height="16" align="middle"></picture>), TaprootActivationHeight returns 2,011,968 exactly.

---

*11.2 Taproot*

**Formula** (**F_TaprootActivationRegtest**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

On regtest (<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7f791c0d86d6fa852e5429af912cf337bf2d8c6d062454dbfd44b7634d60f718-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7f791c0d86d6fa852e5429af912cf337bf2d8c6d062454dbfd44b7634d60f718-light.png" alt="\text{network} = 2" width="90" height="16" align="middle"></picture>), TaprootActivationHeight returns 0 (immediate activation).

---

*11.2 Taproot › 11.2.1 Taproot Script Validation*

**Formula** (**F_TaprootOutputScriptLengthInvalid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the scriptPubKey is not exactly 34 bytes, IsTaprootOutput always returns false. The P2TR format requires <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4108da5a7a679c5454107806ce63e34cc393d6faceb9e2b7fa041a4b3052a120-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/4108da5a7a679c5454107806ce63e34cc393d6faceb9e2b7fa041a4b3052a120-light.png" alt="|spk| = 34" width="75" height="20" align="middle"></picture> (1 byte OP_1 + 1 byte push + 32 bytes key).

---

*11.2 Taproot › 11.2.6 Taproot Signature Hash*

**Formula** (**F_TaprootSighashSingleMissingOutput**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f671a6bf4f5eae8717ba4a4ab5cec09a1dda2f88214b895722482b0162ed7484-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f671a6bf4f5eae8717ba4a4ab5cec09a1dda2f88214b895722482b0162ed7484-light.png" alt="output\_type = 3" width="114" height="18" align="middle"></picture>, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9ba0aa19fc551f36b561924ae067b9ddb8f0c72c45c683881a674ebfcd20df8f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9ba0aa19fc551f36b561924ae067b9ddb8f0c72c45c683881a674ebfcd20df8f-light.png" alt="n\_outputs \geq 0" width="102" height="18" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a4523da9594683dfdbd7a67fc4f5729250c6482afdcc0c510b40854e4705e9fc-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a4523da9594683dfdbd7a67fc4f5729250c6482afdcc0c510b40854e4705e9fc-light.png" alt="input\_index \geq n\_outputs" width="177" height="19" align="middle"></picture>, no Taproot signature hash is produced.

---

*11.2 Taproot › 11.2.7 Tapscript Signature Hash (BIP 342)*

**Formula** (**F_TapscriptSighashSingleMissingOutput**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f671a6bf4f5eae8717ba4a4ab5cec09a1dda2f88214b895722482b0162ed7484-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f671a6bf4f5eae8717ba4a4ab5cec09a1dda2f88214b895722482b0162ed7484-light.png" alt="output\_type = 3" width="114" height="18" align="middle"></picture>, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9ba0aa19fc551f36b561924ae067b9ddb8f0c72c45c683881a674ebfcd20df8f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9ba0aa19fc551f36b561924ae067b9ddb8f0c72c45c683881a674ebfcd20df8f-light.png" alt="n\_outputs \geq 0" width="102" height="18" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a4523da9594683dfdbd7a67fc4f5729250c6482afdcc0c510b40854e4705e9fc-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a4523da9594683dfdbd7a67fc4f5729250c6482afdcc0c510b40854e4705e9fc-light.png" alt="input\_index \geq n\_outputs" width="177" height="19" align="middle"></picture>, no tapscript signature hash is produced.

---

*11.2 Taproot › 11.2.8 Tapscript Opcodes and SigOp Counting (BIP 342)*

**Formula** (**F_TapscriptTruncatedPushNotSuccess**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

The tapscript success-opcode scan uses the same push rule. A direct push or `OP_PUSHDATA1`/`OP_PUSHDATA2`/`OP_PUSHDATA4` whose length header or payload does not fit is not an opcode. The scan stops. Leftover length bytes are not success opcodes, so the script does not succeed.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.1 P2MR Output Script and Control Block (BIP 360)*

**Formula** (**F_P2mrOutputScriptLengthInvalid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the scriptPubKey length is not exactly 34 bytes, `ValidateP2mrScript` returns `false`.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.1 P2MR Output Script and Control Block (BIP 360)*

**Formula** (**F_P2mrControlBlockSizeValid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c8fc406b9da18c15ec5c177b462e7a8b51ef24d9796eab255f02cb13c45f6a4-light.png" alt="result == true" width="110" height="16" align="middle"></picture>

Any control block length `len` satisfying `len >= 1`, `len <= 4097`, and `(len - 1) % 32 == 0` corresponds to a valid Merkle proof depth <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c6361475ba4e7b55885875c2dbea52e55648ce44d2c6a1fc8dcd48c84f4ae2ed-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c6361475ba4e7b55885875c2dbea52e55648ce44d2c6a1fc8dcd48c84f4ae2ed-light.png" alt="m \in [0, 128]" width="86" height="20" align="middle"></picture>.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.1 P2MR Output Script and Control Block (BIP 360)*

**Formula** (**F_P2mrControlBlockDepthExceedsMax**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

Any control block length `len` with `len > 4097` (exceeding the maximum 128-node Merkle proof) is unconditionally rejected.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.1 P2MR Output Script and Control Block (BIP 360)*

**Formula** (**F_P2mrControlBlockParityZeroInvalid**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

A P2MR control block whose first byte has parity bit <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a2f5e8d3f74ff4e4e71cfc6a89d768f42f8ac130d74aaf1e7ab61c3757b12327-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/a2f5e8d3f74ff4e4e71cfc6a89d768f42f8ac130d74aaf1e7ab61c3757b12327-light.png" alt="cb[0] \bmod 2 = 0" width="112" height="20" align="middle"></picture> is unconditionally rejected.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.2 SHRINCS Signature Format and Sizing (Draft v0.2.0)*

**Formula** (**F_ShrincsStatelessSignatureSize**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b1230ff1ad92b523a8d0e4fcf8a23427de2a710f1d903972eaf126aac0dba48e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b1230ff1ad92b523a8d0e4fcf8a23427de2a710f1d903972eaf126aac0dba48e-light.png" alt="result == 5777" width="112" height="16" align="middle"></picture>

When the indicator byte is `255` (`0xff`), the exact SHRINCS stateless signature length is 5,777 bytes.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.2 SHRINCS Signature Format and Sizing (Draft v0.2.0)*

**Formula** (**F_ShrincsStatefulDepthFromIndicator**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fab47c7c840f2cd31a0a0068c5d9c37ed858f25a046842b6cdceacbc0b94f96f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/fab47c7c840f2cd31a0a0068c5d9c37ed858f25a046842b6cdceacbc0b94f96f-light.png" alt="result == 255 - indicator" width="189" height="17" align="middle"></picture>

For any stateful indicator byte <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e19c58ddcfe4e6bf530c18ebb49a3cd048d3ef347592c8b85c49654314141a73-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/e19c58ddcfe4e6bf530c18ebb49a3cd048d3ef347592c8b85c49654314141a73-light.png" alt="0 \leq indicator \leq 254" width="144" height="18" align="middle"></picture>, the FXMSS subtree depth is <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/53949dbc29f6e2672cb1555d4312810cf1908dda1940510036df7d436f3fabb0-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/53949dbc29f6e2672cb1555d4312810cf1908dda1940510036df7d436f3fabb0-light.png" alt="D = 255 - indicator \in [1, 255]" width="215" height="20" align="middle"></picture>.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.2 SHRINCS Signature Format and Sizing (Draft v0.2.0)*

**Formula** (**F_ShrincsStatefulLeafIndexOutOfRange**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When the stateful subtree depth <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ab3ffd1b5cf1bb9144e489546bfcd7a1947155b9ff0442177a982da9867ea748-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ab3ffd1b5cf1bb9144e489546bfcd7a1947155b9ff0442177a982da9867ea748-light.png" alt="D &lt; 64" width="55" height="16" align="middle"></picture> and the decoded leaf index satisfies <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f3a9aba40f3f9e503b87b4efdb90b55a169303499da8a87ebdca4dd12e697f5-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0f3a9aba40f3f9e503b87b4efdb90b55a169303499da8a87ebdca4dd12e697f5-light.png" alt="\text{idx} \geq 2^D" width="66" height="20" align="middle"></picture>, verification rejects the signature.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.3 OP_CHECKSHRINCS Opcodes, Validation Weight, and Element Limits*

**Formula** (**F_CheckShrincsValidationWeightCost**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/306810d8135054d26cd7592a4de477d9519c179e6b5a935cbd6be804f097d92f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/306810d8135054d26cd7592a4de477d9519c179e6b5a935cbd6be804f097d92f-light.png" alt="result == 750" width="104" height="16" align="middle"></picture>

For a 48-byte SHRINCS public key and a non-empty signature with stateless indicator `255`, `OP_CHECKSHRINCS*` subtracts exactly 750 units from the tapscript validation weight budget (versus 75 units for stateful indicators `0..=254`, and 0 for unknown pubkey lengths).

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.3 OP_CHECKSHRINCS Opcodes, Validation Weight, and Element Limits*

**Formula** (**F_CheckShrincsElementLimitUniform**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1d13b7bd63fa046b4b84400827c6330c4bca32307eebf0f00c3a30e50f4e57c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1d13b7bd63fa046b4b84400827c6330c4bca32307eebf0f00c3a30e50f4e57c-light.png" alt="result == 6000" width="112" height="16" align="middle"></picture>

When a Tapscript leaf contains `OP_CHECKSHRINCS`, `OP_CHECKSHRINCSVERIFY`, or `OP_CHECKSHRINCSADD` and `SCRIPT_VERIFY_CHECKSHRINCS` is set, the uniform maximum script element size is 6,000 bytes (520 bytes otherwise).

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.3 OP_CHECKSHRINCS Opcodes, Validation Weight, and Element Limits*

**Formula** (**F_CheckShrincsExplicitZeroHashTypeRejected**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When a SHRINCS signature has length <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5fb118c32b6a21f7c51535f6bf5c3121d99f71ec176d7f50bf433df088f9a6b3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5fb118c32b6a21f7c51535f6bf5c3121d99f71ec176d7f50bf433df088f9a6b3-light.png" alt="S + 1" width="42" height="17" align="middle"></picture> and trailing hash type byte `0x00`, hash-type validation rejects it (`SIGHASH_DEFAULT` must be encoded implicitly via length <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8f3a6b5e739c78edc99f147ed2fdf5878e09d4bb7f96a2f97b294be28560b4d7-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8f3a6b5e739c78edc99f147ed2fdf5878e09d4bb7f96a2f97b294be28560b4d7-light.png" alt="S" width="15" height="16" align="middle"></picture>).

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*

**Formula** (**F_P521Packed66PubkeySize**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d7864d5f5fc386b6f300c7d5aa9493f08591bc584bb1b3127b3b62cd4158a396-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/d7864d5f5fc386b6f300c7d5aa9493f08591bc584bb1b3127b3b62cd4158a396-light.png" alt="result == 66" width="96" height="16" align="middle"></picture>

A Hashstone P-521 public key is exactly 66 bytes.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*

**Formula** (**F_P521SignatureSizeWithoutHashType**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8b03832a3e0232bcf0d6e1ea1826f60ab710f28fefb0a00ac3d4fc39f753a7b9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8b03832a3e0232bcf0d6e1ea1826f60ab710f28fefb0a00ac3d4fc39f753a7b9-light.png" alt="result == 132" width="104" height="16" align="middle"></picture>

A Hashstone P-521 signature without an appended hash-type byte is exactly 132 bytes.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*

**Formula** (**F_P521KeyVersion**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/748470c6978a95be95430477c65e903b07d86c3691313d3054d2299c55a794de-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/748470c6978a95be95430477c65e903b07d86c3691313d3054d2299c55a794de-light.png" alt="result == 4" width="88" height="16" align="middle"></picture>

Hashstone packed66 Schnorr signatures commit to BIP 342 `key_version` `0x04`.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*

**Formula** (**F_P521ValidationWeightCost**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/545f53c231e41fafcd044d2c7589e22d5eb09ddca13e7e8d12a418fefa77afe2-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/545f53c231e41fafcd044d2c7589e22d5eb09ddca13e7e8d12a418fefa77afe2-light.png" alt="result == 201" width="104" height="16" align="middle"></picture>

A non-empty signature against a 66-byte Hashstone key subtracts exactly 201 units from the tapscript validation weight budget.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.5 Hashstone Tapscript Leaf `0xc2` (SHRINCS and packed66 P-521)*

**Formula** (**F_P521ExplicitZeroHashTypeRejected**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

When a Hashstone P-521 signature has length 133 and trailing hash type byte `0x00`, hash-type validation rejects it (`SIGHASH_DEFAULT` must be encoded implicitly via length 132).

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_CsmuxLeafVersion**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b867621ab0ad77a454ed1adff0cb01873b3db4ce6bfbecab759e468920719c68-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/b867621ab0ad77a454ed1adff0cb01873b3db4ce6bfbecab759e468920719c68-light.png" alt="result == 194" width="104" height="16" align="middle"></picture>

CHECKSIGMUX leaf version `0xc2` is decimal 194.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_CsmuxSchnorrFlag**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c61093c02d1b04f37544d37756fea950c5bce00c660b9bba7c6da1f93335441-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/8c61093c02d1b04f37544d37756fea950c5bce00c660b9bba7c6da1f93335441-light.png" alt="result == 2" width="88" height="16" align="middle"></picture>

CHECKSIGMUX flag `0x02` is BIP340 Schnorr.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_CsmuxBip340SignatureSize**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f3fd08930602abf42fa6d37757637e4a60a90c0db8a6bec30993c1ca1c248aac-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/f3fd08930602abf42fa6d37757637e4a60a90c0db8a6bec30993c1ca1c248aac-light.png" alt="result == 65" width="96" height="16" align="middle"></picture>

A CHECKSIGMUX BIP340 signature is exactly 65 bytes: 64 bytes of signature data and one nonzero `hash_type` byte. A 64-byte signature is invalid.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_CsmuxSchnorrCost**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c3c824f05030fd1675f489fbe0b312cc3cbff6c34bbf15315f6452fb107836fc-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c3c824f05030fd1675f489fbe0b312cc3cbff6c34bbf15315f6452fb107836fc-light.png" alt="result == 50" width="96" height="16" align="middle"></picture>

A defined flag `0x02` verification costs 50 validation-weight units, including when verification fails.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_PanicShrincsFlag**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/84b5806cd17a535e7fa6cf4464c10890ccee0acad66f7d833c964916582132f7-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/84b5806cd17a535e7fa6cf4464c10890ccee0acad66f7d833c964916582132f7-light.png" alt="result == 3" width="88" height="16" align="middle"></picture>

PANIC CHECKSIGMUX flag `0x03` is SHRINCS.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_PanicShrincsStatefulCost**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/36b902918a764f25997c329713f7f8904c024c6cfbe37a341e80fe91d0776af2-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/36b902918a764f25997c329713f7f8904c024c6cfbe37a341e80fe91d0776af2-light.png" alt="result == 75" width="96" height="16" align="middle"></picture>

A defined flag `0x03` verification whose `signature_data` does not start with indicator 255 costs 75 validation-weight units.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_PanicShrincsStatelessCost**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/306810d8135054d26cd7592a4de477d9519c179e6b5a935cbd6be804f097d92f-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/306810d8135054d26cd7592a4de477d9519c179e6b5a935cbd6be804f097d92f-light.png" alt="result == 750" width="104" height="16" align="middle"></picture>

A defined flag `0x03` verification whose `signature_data` starts with indicator 255 costs 750 validation-weight units.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_CsmuxElementLimit**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1d13b7bd63fa046b4b84400827c6330c4bca32307eebf0f00c3a30e50f4e57c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/c1d13b7bd63fa046b4b84400827c6330c4bca32307eebf0f00c3a30e50f4e57c-light.png" alt="result == 6000" width="112" height="16" align="middle"></picture>

When CHECKSIGMUX leaf `0xc2` is executed, the uniform maximum script element size is 6,000 bytes.

---

*11.6 Post-Quantum Extensions: P2MR (BIP 360), Hashcover (SHRINCS), Hashstone (P-521), and PANIC (CHECKSIGMUX) › 11.6.6 PANIC and CHECKSIGMUX Leaf `0xc2`*

**Formula** (**F_CsmuxDefaultSighashRejected**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/99bc44e677900780d5952a96e6f9573a29973d400aa00c2d4cc3af7e67cca253-light.png" alt="result == false" width="117" height="19" align="middle"></picture>

A CHECKSIGMUX signature whose trailing `hash_type` byte is `0x00` is rejected.

## 13. Engineering-Specific Edge Cases

*13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*

**Formula** (**F_OutputSumBounded**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9331e2e6a2da2f10d83e4370280079147e038957fc7e550abc98005711598838-light.png" alt="result == 0" width="88" height="16" align="middle"></picture>

The output sum is a signed 64-bit `bvadd`. CheckTransaction returns the overflow error exactly when that addition overflows. A valid result implies every output value is non-negative, no output exceeds `MAX_MONEY`, and a value equal to `MAX_MONEY` is still in range.

---

*13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*

**Formula** (**F_FeeArithmeticNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

For valid transactions with <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1a75f084a938dd7d73a95771f1727b2f04dffca43f3c10573b97aaaef800dfa4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1a75f084a938dd7d73a95771f1727b2f04dffca43f3c10573b97aaaef800dfa4-light.png" alt="total\_in \geq total\_out \geq 0" width="169" height="18" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/43eb1c059ee2c65b85fcac5c08ace3373c6624f24d8ff7abdbada1c2480aa4a9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/43eb1c059ee2c65b85fcac5c08ace3373c6624f24d8ff7abdbada1c2480aa4a9-light.png" alt="total\_in \leq M_{max}" width="118" height="18" align="middle"></picture>: fee <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0c5539d84364abe2272056615235d29e6151c3cb39450e511a525318c9a0270e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0c5539d84364abe2272056615235d29e6151c3cb39450e511a525318c9a0270e-light.png" alt="= total\_in - total\_out \geq 0" width="184" height="18" align="middle"></picture>.

---

*13.3 Engineering Invariants › 13.3.1 Integer Arithmetic Overflow/Underflow*

**Formula** (**F_FeeArithmeticBounded**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/eaadad5c18c06abe2c4e98f5c3b5c14ce787e82154a0f271c9d90553661041cb-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/eaadad5c18c06abe2c4e98f5c3b5c14ce787e82154a0f271c9d90553661041cb-light.png" alt="result \leq total\_in" width="121" height="18" align="middle"></picture>

The computed fee is always bounded above by the total input value when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1a75f084a938dd7d73a95771f1727b2f04dffca43f3c10573b97aaaef800dfa4-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1a75f084a938dd7d73a95771f1727b2f04dffca43f3c10573b97aaaef800dfa4-light.png" alt="total\_in \geq total\_out \geq 0" width="169" height="18" align="middle"></picture> and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/43eb1c059ee2c65b85fcac5c08ace3373c6624f24d8ff7abdbada1c2480aa4a9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/43eb1c059ee2c65b85fcac5c08ace3373c6624f24d8ff7abdbada1c2480aa4a9-light.png" alt="total\_in \leq M_{max}" width="118" height="18" align="middle"></picture>.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_CoinbaseScriptSigMin**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Headroom above the 2-byte minimum for a valid coinbase scriptSig: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7512017dda00ce093ec2e335adbad111fcf9443440379ec25e04ded43f7529d3-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7512017dda00ce093ec2e335adbad111fcf9443440379ec25e04ded43f7529d3-light.png" alt="result = len - 2 \geq 0" width="146" height="18" align="middle"></picture> when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/48d8957af6e712b3c84d8c29c522eaa57f69e61404e867b585985a60d76bc199-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/48d8957af6e712b3c84d8c29c522eaa57f69e61404e867b585985a60d76bc199-light.png" alt="len \geq 2" width="56" height="18" align="middle"></picture>.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_CoinbaseScriptSigMax**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Distance below the 100-byte maximum for a valid coinbase scriptSig: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/31b9a18a55ca816019dd9bec5ffa506d338f7d68ae77d2a31598d715ac2933af-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/31b9a18a55ca816019dd9bec5ffa506d338f7d68ae77d2a31598d715ac2933af-light.png" alt="result = 100 - len \geq 0" width="162" height="18" align="middle"></picture> when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7db69b603551f3de8b9357f62b86f1a6950c5536003ad50cf160aad4f0cffbdd-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7db69b603551f3de8b9357f62b86f1a6950c5536003ad50cf160aad4f0cffbdd-light.png" alt="2 \leq len \leq 100" width="101" height="18" align="middle"></picture>.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_StackSizeSafe**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Stack headroom before the 1000-item limit: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0d7d116425969ec41fbeb8b00bfa31f0494c649cb89ad6c0d39a0420c8de99af-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/0d7d116425969ec41fbeb8b00bfa31f0494c649cb89ad6c0d39a0420c8de99af-light.png" alt="result = 999 - depth \geq 0" width="179" height="19" align="middle"></picture> when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9f001ca02586e7f42ad9d84557b05cbb314a3dbbd2ba0ff4d022eb3f7cf21d0b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/9f001ca02586e7f42ad9d84557b05cbb314a3dbbd2ba0ff4d022eb3f7cf21d0b-light.png" alt="0 \leq depth &lt; 1000" width="126" height="19" align="middle"></picture>.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_StackCombinedSafe**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Combined-stack headroom: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/19983f5b2e342dcde990500bdaaf182448928b1a4fb714179bc98951411d0ea2-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/19983f5b2e342dcde990500bdaaf182448928b1a4fb714179bc98951411d0ea2-light.png" alt="result = 1000 - (stack + alt) \geq 0" width="237" height="20" align="middle"></picture> when
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/57488424d677009b036682eecc463b80ce3c5c1206614fa1fda7460257f9002a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/57488424d677009b036682eecc463b80ce3c5c1206614fa1fda7460257f9002a-light.png" alt="0 \leq stack \leq L_{stack}" width="131" height="18" align="middle"></picture>, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/33286daf86ddb4cc608220c9ce31d3c77c06727e18e9c91dc52a243aa2da154d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/33286daf86ddb4cc608220c9ce31d3c77c06727e18e9c91dc52a243aa2da154d-light.png" alt="0 \leq alt \leq L_{stack}" width="113" height="18" align="middle"></picture>, and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ba27d6fb1d800b270473f27d88c45dcb4cbde78ad4d984be945686540b6dd04e-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ba27d6fb1d800b270473f27d88c45dcb4cbde78ad4d984be945686540b6dd04e-light.png" alt="stack + alt \leq L_{stack}" width="140" height="18" align="middle"></picture>. **F_StackSizeSafe** is one stack only.

---

*13.3 Engineering Invariants › 13.3.3 Resource Limit Enforcement*

**Formula** (**F_StackCombinedFail**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Overflow past the combined limit: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5580ca6d68853f59a6080f74dfe082fead0d2dd882d6a8005e2c0caa53faf961-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/5580ca6d68853f59a6080f74dfe082fead0d2dd882d6a8005e2c0caa53faf961-light.png" alt="result = (stack + alt) - 1001 \geq 0" width="237" height="20" align="middle"></picture> when
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/57488424d677009b036682eecc463b80ce3c5c1206614fa1fda7460257f9002a-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/57488424d677009b036682eecc463b80ce3c5c1206614fa1fda7460257f9002a-light.png" alt="0 \leq stack \leq L_{stack}" width="131" height="18" align="middle"></picture>, <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/33286daf86ddb4cc608220c9ce31d3c77c06727e18e9c91dc52a243aa2da154d-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/33286daf86ddb4cc608220c9ce31d3c77c06727e18e9c91dc52a243aa2da154d-light.png" alt="0 \leq alt \leq L_{stack}" width="113" height="18" align="middle"></picture>, and <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/812c5a6972248af217b7de7244aed1a7dd77e1c1ff99cd71a31d2dd671658416-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/812c5a6972248af217b7de7244aed1a7dd77e1c1ff99cd71a31d2dd671658416-light.png" alt="stack + alt \geq 1001" width="133" height="18" align="middle"></picture>.
1000 combined items pass; 1001 fail.

---

*13.3 Engineering Invariants › 13.3.5 Integration Proofs*

**Formula** (**F_LocktimeTypeIsHeight**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Headroom below the block-height/timestamp boundary: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/06ae67d0f54eff526229f1fef8591074745c494703c50b4e26d993f1e7296d70-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/06ae67d0f54eff526229f1fef8591074745c494703c50b4e26d993f1e7296d70-light.png" alt="result = 500{,}000{,}000 - lt \geq 0" width="208" height="19" align="middle"></picture> when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ab5c4fde5b4942b5cc8bd86a7f94f36a146ce19ece5233990120297ad7f013c9-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/ab5c4fde5b4942b5cc8bd86a7f94f36a146ce19ece5233990120297ad7f013c9-light.png" alt="0 \leq lt &lt; 500{,}000{,}000" width="147" height="19" align="middle"></picture>. Establishes that a locktime value in the block-height range has non-negative distance from the threshold.

---

*13.3 Engineering Invariants › 13.3.5 Integration Proofs*

**Formula** (**F_LocktimeTypeIsTimestamp**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

Excess above the block-height/timestamp boundary: <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/61161b0a99f9ee5c9a6fc47c06909e2180aae563c53f77f52d829f462ce25523-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/61161b0a99f9ee5c9a6fc47c06909e2180aae563c53f77f52d829f462ce25523-light.png" alt="result = lt - 500{,}000{,}000 \geq 0" width="208" height="19" align="middle"></picture> when <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/02bf6bdb197e0226d745111e5e86b2fc2f381111f2f5cdadef53fdc29bbc3e4c-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/02bf6bdb197e0226d745111e5e86b2fc2f381111f2f5cdadef53fdc29bbc3e4c-light.png" alt="500{,}000{,}000 \leq lt &lt; 2^{32}" width="159" height="21" align="middle"></picture>. Establishes that a locktime value in the timestamp range has non-negative distance above the threshold.

---

*13.3 Engineering Invariants › 13.3.6 Spec-lock Formula Anchor Witness*

**Formula** (**F_SpecLockWitness**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7c3f47625db92c95b0db63e25832debbd88be0f0f07dbd256e5e32792e732b4b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/7c3f47625db92c95b0db63e25832debbd88be0f0f07dbd256e5e32792e732b4b-light.png" alt="true" width="34" height="15" align="middle"></picture>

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

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

This is a type-level axiom: every Rust `bool`-returning function always produces
either `true` or `false`. No proof obligation beyond the return type.

**Formula** (**F_CheckTxBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_SighashBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_ScriptExecBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_P2SHBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_ScriptFlagExceptBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_ConnectBlockBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_HeaderValidationBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_ApplyTxBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_BIP66BoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_BIP90BoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_BIP147BoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_CTVTemplateBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_CTVScriptBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_BIP65BoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_BIP348BoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_BIP54BoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_SequenceTypeFlagBit**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_SequenceDisabledBit**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_IsCoinbaseBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_CheckPoWBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_MempoolAcceptBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_FinalTxBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_IsStandardTxBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_RBFChecksBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_IsWitnessEmptyBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_WitnessProgramBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_WitnessMerkleBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_WitnessCommitmentBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_IsSegWitTxBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_SegWitBlockBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_BIP143SighashBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_TaprootScriptBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_TaprootOutputBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_TaprootKeyAggBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_TaprootScriptPathBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_TaprootWitnessStructBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_TaprootTxBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_TaprootSighashBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_TapscriptSighashBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_CreateCoinbaseBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

**Formula** (**F_BlockTemplateBoolResult**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/244e83f4b4a49c6258af024c09d8dec7da4fe0c9f0d044e401e852ff7b3a00c1-light.png" alt="result \in \{\text{true}, \text{false}\}" width="148" height="20" align="middle"></picture>

---

## 13.7 Non-Negative Natural Number Results

**Shared body** — all IDs in this section carry:

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

This is a type-level axiom: Rust's `u64`, `u32`, and `usize` types are unsigned;
no negative value is representable.

**Formula** (**F_TxSizeNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

**Formula** (**F_SigOpCountNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

**Formula** (**F_ScriptFlagsNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

**Formula** (**F_DifficultyNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

**Formula** (**F_WitnessSigOpNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

**Formula** (**F_WeightNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

**Formula** (**F_VsizeNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

**Formula** (**F_TapscriptSigOpNonNeg**):

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-dark.png"><img src="https://raw.githubusercontent.com/RandyMcMillan/orange-paper-proofs/master/formula-images/1b554c9d43a7dc21dec4d9571016d19d1fc6c4703899f3f213e799613cbdf88b-light.png" alt="result \geq 0" width="76" height="18" align="middle"></picture>

---

## About this registry

All `F_*` formula blocks extracted from [`BTCDecoded/blvm-spec`](https://github.com/BTCDecoded/blvm-spec): `PROTOCOL.md` (**149 behavioral formulas**, grouped by spec section) plus the [`VERIFIED_FORMULAS.md`](https://github.com/BTCDecoded/blvm-spec/blob/main/VERIFIED_FORMULAS.md) sidecar (type-level tautologies kept out of the paper proper).

These are the discrete-math obligations that `blvm-spec-lock` verifies against the Rust implementation (Z3) and that the [`lean/`](lean/) model proves as theorems.

Equations are generated images so they also display in Markdown viewers without math support, including GitHub Mobile. Their TeX source is retained in each image's alternative text.

