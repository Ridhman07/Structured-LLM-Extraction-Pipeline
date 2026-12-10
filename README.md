# Structured LLM Extraction & Validation Pipeline

A type-safe Generative AI workflow enforcing deterministic JSON outputs, Pydantic schema validation, and automated retry guardrails across unstructured text inputs.

## Core Capabilities
- **Schema-First Extraction:** Eliminates brittle regex/JSON parsing by binding LLM responses directly to Python `BaseModel` schemas.
- **Self-Healing Validation Loops:** Automatically feeds Pydantic `ValidationError` tracebacks back to the model (`max_retries=3`) until output constraints are satisfied.
- **Custom NLP Review Auditor (`structured_nlp_extractor.py`):** Demonstrates typed classification, bounded confidence scoring (`0.0–1.0`), and field-level validators for review anomaly detection.

## Quickstart
```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
python structured_nlp_extractor.py