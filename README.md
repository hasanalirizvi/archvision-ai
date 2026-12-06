# ArchVision AI

An open-source architectural visualization auditing and Bill of Quantities (BOQ) extraction tool built with FastAPI and Claude Vision. ArchVision AI helps 3D visualizers, interior designers, and architects inspect renders for lighting/shader realism and automatically extract structured material specifications.

## Features
- **Material & Lighting BOQ Extraction:** Identifies flooring, wall cladding, ceiling treatments, and fixture types directly from interior or exterior renders.
- **3D Render Technical Critique:** Evaluates exposure balance, shadow roll-off, and PBR shader realism with actionable fixes for 3ds Max / V-Ray / Corona workflows.
- **Modular Python Architecture:** Clean separation between prompt engineering (`analyzer/prompt_engine.py`), JSON response validation (`analyzer/estimator.py`), and FastAPI endpoints (`main.py`).
- **Lightweight Web UI:** Includes a zero-dependency dark-mode dashboard (`static/index.html`) alongside REST API endpoints.

## Project Structure
```text
archvision-ai/
├── main.py                  # FastAPI server & image preprocessing
├── analyzer/
│   ├── __init__.py          # Package exports
│   ├── prompt_engine.py     # Domain-specific architectural prompt templates
│   └── estimator.py         # Structured JSON parsing & validation
├── static/
│   └── index.html           # Interactive browser dashboard
├── requirements.txt
└── .env.example

Clone the repository:

git clone [https://github.com/hasanalirizvi/archvision-ai.git](https://github.com/hasanalirizvi/archvision-ai.git)
cd archvision-ai

Install dependencies:

pip install -r requirements.txt

Configure environment:

cp .env.example .env
# Add your ANTHROPIC_API_KEY in .env

Start the server:

uvicorn main:app --reload
