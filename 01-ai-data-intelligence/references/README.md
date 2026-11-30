# Reference Library — AI & Data Intelligence

A curated index of authoritative resources. Use these as lookup references while implementing a case; this is not a reading checklist.

## Data analysis and scientific Python
- [Python documentation](https://docs.python.org/3/)
- [NumPy user guide](https://numpy.org/doc/stable/user/)
- [Pandas user guide](https://pandas.pydata.org/docs/user_guide/)
- [Matplotlib tutorials](https://matplotlib.org/stable/tutorials/)
- [Jupyter documentation](https://docs.jupyter.org/)
- [DuckDB documentation](https://duckdb.org/docs/)

**Use when:** profiling data, transforming tables, exploring distributions, validating assumptions, and building reproducible analytical workflows.

## Statistics and machine learning
- [An Introduction to Statistical Learning (free editions)](https://www.statlearning.com/)
- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [XGBoost documentation](https://xgboost.readthedocs.io/)
- [LightGBM documentation](https://lightgbm.readthedocs.io/)
- [Evidently documentation](https://docs.evidentlyai.com/)

**Use when:** building baselines, choosing metrics, validating models, diagnosing overfitting, and monitoring data/model quality.

## Deep learning
- [PyTorch tutorials](https://pytorch.org/tutorials/)
- [Dive into Deep Learning](https://d2l.ai/)
- [fast.ai Practical Deep Learning](https://course.fast.ai/)
- [Papers with Code](https://paperswithcode.com/)

**Use when:** classical ML is insufficient or the task benefits from representation learning, vision, audio, or deep sequence models.

## NLP, LLMs, and retrieval
- [Hugging Face Learn](https://huggingface.co/learn)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [Sentence Transformers](https://www.sbert.net/)
- [Hugging Face Evaluate](https://huggingface.co/docs/evaluate/)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/)
- [OpenAI Cookbook](https://cookbook.openai.com/) (provider-specific examples; keep application code provider-agnostic where practical)

**Use when:** embeddings, semantic search, reranking, RAG, structured extraction, evaluation, and model integration are needed.

## Computer vision and OCR
- [OpenCV documentation](https://docs.opencv.org/)
- [Torchvision](https://pytorch.org/vision/stable/index.html)
- [Ultralytics documentation](https://docs.ultralytics.com/)
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
- [Tesseract OCR](https://tesseract-ocr.github.io/)

**Use when:** image preprocessing, classification, detection, segmentation, and scanned-document text extraction are required. Check model and dataset licenses before use.

## Data engineering
- [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)
- [dbt documentation](https://docs.getdbt.com/)
- [Apache Airflow documentation](https://airflow.apache.org/docs/)
- [Prefect documentation](https://docs.prefect.io/)
- [Apache Kafka documentation](https://kafka.apache.org/documentation/)
- [Great Expectations](https://docs.greatexpectations.io/)

**Use when:** data must be ingested, validated, transformed, scheduled, and delivered reliably.

## MLOps and production
- [MLflow documentation](https://mlflow.org/docs/latest/)
- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [BentoML documentation](https://docs.bentoml.com/)
- [DVC documentation](https://dvc.org/doc)
- [Prometheus documentation](https://prometheus.io/docs/introduction/overview/)
- [Evidently AI](https://docs.evidentlyai.com/)

**Use when:** experiments need tracking, datasets/models need versioning, inference needs deployment, or production behavior needs monitoring.

## Responsible AI, privacy, and governance
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST Generative AI Profile](https://www.nist.gov/itl/ai-risk-management-framework/generative-artificial-intelligence)
- [Google People + AI Guidebook](https://pair.withgoogle.com/guidebook/)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

**Use when:** defining human oversight, privacy controls, evaluation, abuse resistance, and risk documentation.

## Books — selective reference
- *Designing Machine Learning Systems* — Chip Huyen.
- *Fundamentals of Data Engineering* — Joe Reis and Matt Housley.
- *Hands-On Machine Learning* — Aurélien Géron.
- *An Introduction to Statistical Learning* — James et al.
- *Build a Large Language Model (From Scratch)* — Sebastian Raschka.

## Selection rule
Prefer official docs for APIs and behavior, textbooks for concepts that block implementation, and practice labs for learning by doing. Record the exact version or access date for resources that change frequently.
