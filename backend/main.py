import os
import io
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"))
import asyncio
from typing import Optional
from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from starlette.concurrency import run_in_threadpool
from pydantic import BaseModel
import ollama

from database import db_manager
from calculator import route_government_schemes
from feasibility import calculate_feasibility
from ai_advisor import generate_business_advice
from dpr_generator import generate_pdf_dpr
from chat_service import handle_ai_chat, ChatMessageRequest
from recommendation import recommend_businesses

groq_client = None
groq_key = os.environ.get("GROQ_API_KEY", "").strip()
if groq_key:
    try:
        from groq import Groq
        groq_client = Groq(api_key=groq_key)
    except Exception as e:
        print("Groq SDK load notice:", e)

app = FastAPI(title="RuralBiz AI - Cuddalore District Platform (Resilient Edition)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_URL = os.getenv("DATABASE_URL")

def init_db():
    try:
        conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id SERIAL PRIMARY KEY,
                taluk TEXT,
                village TEXT,
                category TEXT,
                margin REAL,
                total_outlay REAL,
                loan REAL,
                response TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()
        print(f"[DB READY] Connected to Supabase PostgreSQL")
    except Exception as e:
        print("[DB INIT ERROR]:", e)

init_db()

class AnalyzeRequest(BaseModel):
    district: Optional[str] = "Cuddalore"
    taluk: str = "Panruti"
    town: Optional[str] = None
    village: Optional[str] = None
    category: str = "Food & Agro-Processing (Jackfruit, Cashew, Snacks)"
    margin: float = 100000.0
    language: str = "en"

class RecommendRequest(BaseModel):
    location: str = "Panruti"
    investment: float = 100000.0
    category: Optional[str] = "Food & Agro-Processing (Jackfruit, Cashew, Snacks)"

@app.get("/locations")
def get_locations():
    return {
        "taluks": db_manager.get_taluks(),
        "categories": [
            "Food & Agro-Processing (Jackfruit, Cashew, Snacks)",
            "Grocery & Daily Provisions (Kirana)",
            "Agri-Inputs, Organic Fertilizer & Nursery",
            "Two-Wheeler Service & Village Pickup",
            "Rural Healthcare & Medical Supplies",
            "Textiles & Garment Retail",
            "Mobile Repair, Sales & Common Service Centre"
        ]
    }

@app.get("/villages/{taluk}")
def get_villages(taluk: str):
    return {"villages": db_manager.get_villages_by_taluk(taluk)}

@app.get("/history")
def get_history():
    try:
        conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor, connect_timeout=10)
        cursor = conn.cursor()
        cursor.execute("SELECT id, taluk, village, category, margin, total_outlay, loan, timestamp FROM analyses ORDER BY id DESC LIMIT 10")
        rows = cursor.fetchall()
        conn.close()
        
        history_list = []
        for r in rows:
            history_list.append({
                "id": r["id"],
                "taluk": r["taluk"] or "Cuddalore",
                "village": r["village"] or "Town Area",
                "category": r["category"] or "General MSME",
                "margin": float(r["margin"]) if r["margin"] else 100000.0,
                "total_outlay": float(r["total_outlay"]) if r["total_outlay"] else 1000000.0,
                "loan": float(r["loan"]) if r["loan"] else 900000.0,
                "timestamp": r["timestamp"]
            })
        return {"status": "success", "history": history_list}
    except Exception as e:
        print("[DB FETCH ERROR]:", e)
        return {"status": "success", "history": []}

@app.get("/market-prices")
def get_market_prices(taluk: str = ""):
    return {"status": "success", "data": db_manager.get_market_prices(taluk)}

@app.post("/recommend")
def get_recommendations(req: RecommendRequest):
    return recommend_businesses(req.location, req.investment, req.category or "food")

# --- TIER 1: GROQ WORKER ---
def query_groq_sync(prompt: str) -> str:
    if not groq_client:
        return ""
    try:
        completion = groq_client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": "You are an expert rural banking and MSME consultant for Tamil Nadu."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1000,
            temperature=0.2,
            timeout=4.0
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        print("Groq Tier Notice:", e)
        return ""

# --- TIER 2: OLLAMA LOCAL WORKER ---
def query_ollama_sync(prompt: str) -> str:
    try:
        res = ollama.chat(
            model="llama3.1:8b",
            messages=[
                {"role": "system", "content": "You are an expert rural banking and MSME consultant for Tamil Nadu."},
                {"role": "user", "content": prompt}
            ],
            options={"temperature": 0.2, "num_predict": 800}
        )
        if res and "message" in res and "content" in res["message"]:
            return res["message"]["content"].strip()
    except Exception as e:
        print("Ollama Tier Notice:", e)
    return ""

# --- RESILIENT MULTI-TIER ENGINE ---
async def generate_resilient_advisory(prompt: str, village: str, taluk: str, category: str, margin: float, cost: float, loan: float, scheme: str, hh_count: int, is_tamil: bool) -> str:
    if groq_client:
        try:
            res = await run_in_threadpool(query_groq_sync, prompt)
            if res:
                return res
        except Exception:
            pass

    try:
        res = await asyncio.wait_for(run_in_threadpool(query_ollama_sync, prompt), timeout=6.0)
        if res:
            return res
    except Exception:
        pass

    if is_tamil:
        return (
            f"**{village} à®•à®¿à®°à®¾à®®à®¤à¯à®¤à®¿à®±à¯à®•à®¾à®© à®¤à¯Šà®´à®¿à®²à¯ à®¤à®¿à®Ÿà¯à®Ÿ à®µà®´à®¿à®•à®¾à®Ÿà¯à®Ÿà¯à®¤à®²à¯ ({taluk} à®µà®Ÿà¯à®Ÿà®®à¯)**\n\n"
            f"1. **à®šà®¨à¯à®¤à¯ˆ à®¤à¯‡à®µà¯ˆ & à®µà®¾à®¯à¯à®ªà¯à®ªà¯**: {village} à®•à®¿à®°à®¾à®®à®¤à¯à®¤à®¿à®²à¯ à®‰à®³à¯à®³ à®šà¯à®®à®¾à®°à¯ {hh_count:,} à®•à¯à®Ÿà¯à®®à¯à®ªà®™à¯à®•à®³à®¿à®©à¯ à®¤à®¿à®©à®šà®°à®¿ à®¨à¯à®•à®°à¯à®µà¯à®¤à¯ à®¤à¯‡à®µà¯ˆà®¯à¯ˆ à®‡à®²à®•à¯à®•à®¾à®•à®•à¯ à®•à¯Šà®£à¯à®Ÿà¯ {category} à®šà®¾à®°à¯à®¨à¯à®¤ à®¤à¯Šà®´à®¿à®²à¯ˆ à®¤à¯Šà®Ÿà®™à¯à®•à¯à®µà®¤à¯ à®¨à®¿à®²à¯ˆà®¯à®¾à®© à®µà®°à¯à®µà®¾à®¯à¯ à®¤à®°à¯à®®à¯.\n\n"
            f"2. **à®®à¯‚à®²à®¤à®© à®•à®Ÿà¯à®Ÿà®®à¯ˆà®ªà¯à®ªà¯**: à®¤à¯Šà®´à®¿à®²à¯ à®®à¯à®©à¯ˆà®µà¯‹à®°à¯ à®šà¯Šà®¨à¯à®¤ à®®à¯à®¤à®²à¯€à®Ÿà¯ (10%): â‚¹{margin:,.0f} | à®®à¯Šà®¤à¯à®¤ à®¤à®¿à®Ÿà¯à®Ÿ à®®à®¤à®¿à®ªà¯à®ªà¯: â‚¹{cost:,.0f} | à®…à®™à¯à®•à¯€à®•à®°à®¿à®•à¯à®•à®ªà¯à®ªà®Ÿà¯à®Ÿ à®…à®°à®šà¯ à®šà®²à¯à®•à¯ˆà®•à¯ à®•à®Ÿà®©à¯ (90%): â‚¹{loan:,.0f}.\n\n"
            f"3. **à®…à®°à®šà¯ à®®à®¾à®©à®¿à®¯ à®‡à®£à¯ˆà®ªà¯à®ªà¯**: à®‡à®¤à¯à®¤à¯Šà®´à®¿à®²à¯à®•à¯à®•à¯ {scheme} à®®à®±à¯à®±à¯à®®à¯ TN UYEGP à®¤à®¿à®Ÿà¯à®Ÿà®¤à¯à®¤à®¿à®©à¯ à®•à¯€à®´à¯ 25% à®®à¯à®¤à®²à¯ 35% à®µà®°à¯ˆ à®®à¯‚à®²à®¤à®© à®®à®¾à®©à®¿à®¯à®®à¯ à®ªà¯†à®± à®¤à®•à¯à®¤à®¿ à®‰à®³à¯à®³à®¤à¯. à®†à®°à®®à¯à®ª à®•à®Ÿà¯à®Ÿà®¤à¯à®¤à®¿à®²à¯ 6 à®®à®¾à®¤ à®¤à®µà®£à¯ˆ à®šà®²à¯à®•à¯ˆ à®•à®¾à®²à®®à¯ (Moratorium Grace Period) à®ªà¯Šà®°à¯à®¨à¯à®¤à¯à®®à¯.\n\n"
            f"4. **à®¨à®Ÿà¯ˆà®®à¯à®±à¯ˆ à®®à¯‚à®²à®¤à®©à®®à¯**: à®‰à®³à¯à®³à¯‚à®°à¯ à®…à®±à¯à®µà®Ÿà¯ˆ à®•à®¾à®² à®ªà®£à®ªà¯à®ªà¯à®´à®•à¯à®• à®šà¯à®´à®±à¯à®šà®¿à®•à®³à¯ˆ à®šà®®à®¾à®³à®¿à®•à¯à®• 45 à®®à¯à®¤à®²à¯ 60 à®¨à®¾à®Ÿà¯à®•à®³à¯à®•à¯à®•à®¾à®© à®®à¯‚à®²à®ªà¯à®ªà¯Šà®°à¯à®³à¯ à®®à®±à¯à®±à¯à®®à¯ à®…à®µà®šà®° à®•à¯ˆà®¯à®¿à®°à¯à®ªà¯à®ªà¯ à®¨à®¿à®¤à®¿ à®ªà®°à®¾à®®à®°à®¿à®•à¯à®•à®ªà¯à®ªà®Ÿ à®µà¯‡à®£à¯à®Ÿà¯à®®à¯."
        )
    else:
        return (
            f"**Enterprise Strategic Blueprint for {village}, {taluk} Taluk**\n\n"
            f"1. **Market Opportunity & Catchment Demand**: Optimized for {category} serving approximately {hh_count:,} households in {village} with direct linkage to local weekly shandies.\n\n"
            f"2. **Capital Structuring & Debt Allocation**: Promoter Margin (10%): INR {margin:,.0f} | Total Approved Project Outlay: INR {cost:,.0f} | Concessional Loan Facility (90%): INR {loan:,.0f}.\n\n"
            f"3. **Subsidy Routing & Linkages**: Eligible under {scheme} and TN UYEGP with up to 35% capital subsidy credited to the Subsidy Reserve Fund. Includes a 6-month principal moratorium grace phase.\n\n"
            f"4. **Working Capital Controls**: Maintain a 45-to-60 day operating cash reserve buffer to protect against regional agricultural harvest payment schedules."
        )

@app.post("/analyze")
async def analyze_business(req: AnalyzeRequest):
    margin = float(req.margin) if req.margin and req.margin > 0 else 50000.0
    cost = margin / 0.10
    tentative_loan = cost * 0.90
    
    village = req.village or req.town or req.taluk
    category_short = req.category.split("&")[0].split("/")[0].strip()
    is_tamil = req.language.lower() in ["ta", "tamil"]

    schemes_data = db_manager.get_schemes_data()
    feasibility = calculate_feasibility(
        req.district or "Cuddalore",
        req.taluk,
        village,
        category_short,
        language=req.language
    )
    financial = route_government_schemes(cost, tentative_loan, category_short, schemes_data)
    financial["project_cost"] = cost
    financial["margin"] = margin

    recom_result = recommend_businesses(village, margin, req.category)

    hh_count = feasibility.get('market_reach', {}).get('households', 1000)
    pop_count = feasibility.get('market_reach', {}).get('population', 4500)

    prompt = f"""
You are the MoSJE Rural Business and Concessional Scheme Advisory Engine for Cuddalore District, Tamil Nadu.
Location: {village} Village, {req.taluk} Taluk, Cuddalore District.
Enterprise Sector: {req.category}
Financial Setup: Promoter Margin = INR {margin:,.0f} (10%), Project Outlay = INR {cost:,.0f}, Concessional Loan = INR {financial['eligible_loan']:,.0f} ({financial['scheme_name']}).
Local Census Profile for {village}: Population = {pop_count:,}, Households = {hh_count:,}.

Language Instruction: {"Strictly respond in fluent, professional Tamil script (à®¤à®®à®¿à®´à¯) only. All headings and sentences must be in pure Tamil." if is_tamil else "Respond in clear professional English."}

Provide a bankable business plan breakdown tailored specifically for {village}:
1. ðŸŽ¯ Market Opportunity & Catchment Demand in {village}
2. âš™ï¸ Machinery, Local Sourcing & Facility Setup
3. ðŸ›ï¸ Applicable Subsidies ({financial['scheme_name']} / TN UYEGP / PMFME)
4. ðŸ“ˆ Working Capital Controls & Risk Mitigation
"""

    analysis_text = await generate_resilient_advisory(
        prompt=prompt,
        village=village,
        taluk=req.taluk,
        category=req.category,
        margin=margin,
        cost=cost,
        loan=financial['eligible_loan'],
        scheme=financial['scheme_name'],
        hh_count=hh_count,
        is_tamil=is_tamil
    )

    try:
        conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor, connect_timeout=10)
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO analyses (taluk, village, category, margin, total_outlay, loan, response) 
               VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (req.taluk, village, req.category, float(margin), float(cost), float(financial['eligible_loan']), str(analysis_text))
        )
        conn.commit()
        conn.close()
        print(f"[DB SUCCESS] Simulation recorded for {village}, {req.taluk} (Loan: INR {financial['eligible_loan']:,})")
    except Exception as e:
        print("[DB INSERT ERROR]:", e)

    return {
        "status": "success",
        "taluk": req.taluk,
        "village": village,
        "category": req.category,
        "margin": margin,
        "cost": cost,
        "loan": financial["eligible_loan"],
        "monthly_emi": financial["monthly_emi"],
        "quarterly_emi": financial["quarterly_installment"],
        "scheme_name": financial["scheme_name"],
        "interest_rate": f"{financial['interest_rate']}% p.a.",
        "tenure": f"{financial['tenure_years']} Years ({int(financial['tenure_years']*12)} Months)",
        "moratorium": f"{financial['moratorium_months']} Months",
        "total_repayment": financial["total_repayment"],
        "total_interest": financial["total_interest"],
        "schedule": financial["quarterly_schedule"],
        "analysis": analysis_text,
        "swot": feasibility["swot"],
        "viability": feasibility.get("viability", {}),
        "census": {
            "population": f"{feasibility['market_reach']['population']:,}",
            "households": f"{feasibility['market_reach']['households']:,}",
            "potential_reach": f"{feasibility['market_reach']['estimated_potential_customers']:,}",
            "monthly_spend": f"INR {feasibility['market_demand']['estimated_monthly_demand_value']:,}"
        },
        "prices": feasibility.get("prices", []),
        "vetted_opportunities": feasibility.get("vetted_opportunities", []),
        "matched_schemes": financial.get("matched_official_schemes", []),
        "recommended_businesses": recom_result.get("recommendations", [])
    }

@app.post("/chat")
async def handle_chat_endpoint(req: ChatMessageRequest):
    return await run_in_threadpool(handle_ai_chat, req)

@app.post("/dpr/download")
def download_dpr(req: AnalyzeRequest):
    margin = float(req.margin) if req.margin and req.margin > 0 else 50000.0
    cost = margin / 0.10
    tentative_loan = cost * 0.90
    village = req.village or req.town or req.taluk
    category_short = req.category.split("&")[0].split("/")[0].strip()

    schemes_data = db_manager.get_schemes_data()
    feasibility = calculate_feasibility(
        req.district or "Cuddalore",
        req.taluk,
        village,
        category_short,
        language=req.language
    )
    financial = route_government_schemes(cost, tentative_loan, category_short, schemes_data)
    financial["project_cost"] = cost
    financial["margin"] = margin
    advisor = generate_business_advice(f"{village}, {req.taluk}", req.category, financial, feasibility)

    pdf_buffer = generate_pdf_dpr(
        query={"taluk": req.taluk, "village": village, "category": req.category},
        financial=financial,
        feasibility=feasibility,
        advisor=advisor
    )

    return Response(
        content=pdf_buffer.getvalue(),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=DPR_{req.taluk}_{village}.pdf"}
    )




