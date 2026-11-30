# Document Integrity Registry

## Goal
Verify whether a document matches a previously registered cryptographic digest.

## MVP
Hash a local file, register only its digest on a local EVM chain, emit an event, and verify a later file.

## Milestones
Define canonical hashing; write registry and access rules; test duplicates/invalid/unauthorized calls; deploy locally; build verifier UI; document key custody and threat model.

## Privacy
Never publish document content, personal data, or confidential filenames on-chain.

## Acceptance
Changed file fails verification; same bytes produce same digest; tests cover access control; deployment is reproducible.