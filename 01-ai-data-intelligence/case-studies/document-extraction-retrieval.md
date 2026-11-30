# Case Pattern — Document Extraction & Retrieval

## Decision
Help a user locate facts in a defined class of documents and produce answers supported by source passages.

## Pipeline
Document intake → type/quality checks → text extraction/OCR → segmentation → metadata → keyword/vector retrieval → answer with evidence → human verification.

## Baselines
Manual search and keyword/full-text search. Measure whether semantic retrieval adds value.

## Evaluation
Create representative questions with expected supporting passages. Score extraction quality, retrieval recall@k, answer correctness, citation support, abstention on unanswerable questions, latency, and cost.

## Failure modes
Scanned or rotated pages, tables, handwriting, low-resolution images, chunk boundaries, ambiguous terms, outdated versions, and prompt injection in document content.

## Controls
Treat files and retrieved text as untrusted. Apply access control before retrieval, preserve document/page references, and do not send confidential documents to external services without authorization.
