# Case — AI Document Intelligence

## Problem hypothesis
Teams may spend significant time locating information in recurring documents. Identify one document type and one high-value workflow before building a general-purpose platform.

## MVP outcome
Upload a small set of non-sensitive sample PDFs, extract text, classify documents, search their contents, and answer questions with references to source pages or passages.

## Build sequence
1. Select a document type and define the user task.
2. Create a small, legally usable evaluation set with expected answers.
3. Extract text; add OCR only for scanned documents.
4. Implement metadata and full-text search.
5. Add semantic retrieval and grounded question answering.
6. Evaluate extraction accuracy, retrieval relevance, answer faithfulness, latency, and cost.
7. Add authentication, access control, retention rules, and audit logs before real documents.

## Candidate stack
Python, FastAPI, PostgreSQL, object storage, an OCR engine, an embedding model, and a local or hosted LLM behind a replaceable interface.

## Evaluation
Maintain a test set of representative questions and expected evidence. Measure whether the system retrieves the right passage and whether generated answers are supported by it. Include an abstain behavior when evidence is insufficient.

## Privacy and security
Use synthetic or public documents during development. Treat uploaded files as untrusted input; enforce file-size/type limits, malware scanning where appropriate, tenant isolation, access controls, and deletion/retention policies.

## Optional integrity extension
For tamper-evidence, calculate a cryptographic hash and register only the hash and minimal metadata in a local smart-contract demo. Do not put document contents or personal data on-chain.
