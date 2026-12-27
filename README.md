# RuralBiz AI

An AI-powered rural entrepreneurship advisor and feasibility platform built by **Team codezen** for the **Smart India Hackathon**. It combines Cuddalore district & Panruti block village-level datasets with a FastAPI backend, SQLite database, micro-finance calculator, and Groq LLM integration.

## Features

* **Village & Opportunity Indexing:** Uses Cuddalore district location, market product, and business opportunity datasets to recommend locally viable ventures.
* **AI Advisor & Chat Service:** Powered by Groq LLM endpoints to answer business questions and guide rural entrepreneurs.
* **Micro-Finance & Feasibility Calculator:** Evaluates project viability, costs, and financial projections.
* **DPR Generator:** Generates Detailed Project Reports (DPR) for business planning.
* **Government Schemes Reference:** Maps relevant government schemes to recommended businesses.

## Project Structure

- `backend/` — FastAPI app (`main.py`), AI advisor (`ai_advisor.py`), calculator (`calculator.py`), chat service (`chat_service.py`), SQLite database (`database.py`), DPR generator (`dpr_generator.py`), feasibility scoring (`feasibility.py`), and recommendation engine (`recommendation.py`).
- `data/` — Cuddalore CSV datasets (`cuddalore_50_opportunities.csv`, `cuddalore_locations.csv`, `cuddalore_market_products.csv`, `DDW_PCA3316_2011_MDDS with UI.csv`, `Government_Schemes.csv`).
- `frontend/` — `index.html`, `script.js`, and `style.css`.

## Tech Stack

* **Backend:** Python, FastAPI
* **Database:** SQLite (`ruralbiz.db`, generated locally)
* **AI / LLM:** Groq API
* **Frontend:** HTML, CSS, JavaScript
* **Data:** CSV datasets

## Getting Started

1. Clone the repository:
   `git clone https://github.com/Chezhiyan1808/ruralbiz-ai.git`
2. Install dependencies:
   `pip install fastapi uvicorn groq python-dotenv pandas`
3. Create a `.env` file in the root folder and add:
   `GROQ_API_KEY=your_groq_api_key_here`
4. Run the backend:
   `cd backend && uvicorn main:app --reload`
5. Open `frontend/index.html` in your browser (or use VS Code Live Server).

## Team

Built by **Team codezen**.
