# GenAI Prompt Engineering

A small, runnable prompt-engineering lab. The examples demonstrate reusable prompt construction and validation without requiring an API key; connect the rendered prompts to your preferred model provider separately.

## Run

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m src.demo
pytest
```

## Included patterns

- Structured extraction with an explicit JSON schema and refusal instruction.
- Few-shot classification with clearly labeled examples.
- Constrained summarization with audience, length, and grounding requirements.
- Lightweight validation that catches missing required prompt fields.

No model call is made by default, so the demo is deterministic and safe to run offline. Treat prompt templates as inputs to a tested application, not as a substitute for output validation. Never put API keys or personal data in prompts or logs.
