# 05 — Blockchain & Web3

## Scope
Applied cryptography, transaction models, blockchain architecture, smart contracts, decentralized storage, contract testing, and security review.

## Reference resources
- [Ethereum developer documentation](https://ethereum.org/developers/docs/)
- [Solidity documentation](https://docs.soliditylang.org/)
- [OpenZeppelin Contracts](https://docs.openzeppelin.com/contracts/5.x/)
- [Foundry Book](https://book.getfoundry.sh/)
- [IPFS documentation](https://docs.ipfs.tech/)
- [Practical Cryptography](https://cryptobook.nakov.com/)

## Practice resources
- [Ethernaut smart-contract challenges](https://ethernaut.openzeppelin.com/)
- [Remix IDE](https://remix.ethereum.org/)
- [Foundry](https://book.getfoundry.sh/)
- Local development chains; do not begin with real funds or mainnet deployment.

## Case exercises
1. Hash a file and verify that a one-byte change produces a different digest.
2. Generate a keypair and sign/verify a message.
3. Write and test a minimal registry contract locally.
4. Test access control, invalid inputs, reverts, and event emission.
5. Review common vulnerabilities before considering deployment.

## Project direction
See [Document Integrity Verification](../06-cross-domain-projects/ai-document-intelligence/README.md#optional-integrity-extension).

## Safety
Never commit private keys, seed phrases, wallet files, or real user documents. Smart contracts are difficult to change after deployment; test thoroughly and seek independent review before handling value.
