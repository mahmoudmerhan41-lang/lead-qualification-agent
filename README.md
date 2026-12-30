# Lead Qualification Agent

An AI-style sales agent that scores inbound leads, explains every point, routes them to the right next step, and drafts a personalised follow-up.

Built by **Merhan Mahmoud** — Agentic AI Engineer (Python, LangChain, RAG, n8n, OpenAI API), based in 6th of October, Egypt.

## Features
- Transparent, explainable scoring (budget, urgency, company size, need fit)
- Hot / warm / nurture routing with SLA-style next actions
- Personalised follow-up draft generation
- CSV batch scoring for CRM imports
- No black box: every score ships with its reasons

## Run the demo
```bash
python3 app.py
```

## Run the tests
```bash
python3 -m pytest tests/ -q
# or, without pytest installed:
python3 -c "import tests.test_app"  # import check
```

## Design notes
- **Offline-first:** the demo runs with the Python standard library only, so anyone can clone and run it in seconds. Production swaps (vector DB, LLM, search/CRM APIs) are isolated behind small classes/functions.
- **Explainable:** outputs carry citations, scores, or reasons instead of opaque answers.
- **Human in the loop:** low-confidence or risky cases are flagged for a person rather than silently automated.

## Tech
Python 3.10+ · standard library · pytest-compatible tests
