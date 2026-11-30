# Lab — Semantic Search

## Objective
Build a minimal semantic search prototype and compare it with keyword search before attempting RAG.

## Suggested implementation steps
1. Gather 30–100 public or synthetic text documents and record their source/license.
2. Normalize and chunk the text; preserve document IDs and source offsets.
3. Implement a keyword baseline (SQLite FTS or simple BM25).
4. Add sentence embeddings with Sentence Transformers.
5. Create 10–20 test queries with expected relevant documents.
6. Compare precision@k/recall@k and inspect failure cases.

## Resources
[Sentence Transformers](https://www.sbert.net/) · [Hugging Face Datasets](https://huggingface.co/datasets) · [SQLite FTS5](https://www.sqlite.org/fts5.html)

Do not embed confidential user documents in external services without authorization.