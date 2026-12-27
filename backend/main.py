import os
import io
import sqlite3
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
DB_PATH = os.path.join(BASE_DIR, "ruralbiz.db")

def init_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                taluk TEXT,
                village TEXT,
                category TEXT,
                margin REAL,
                total_outlay REAL,
                loan REAL,
                response TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()
        print(f"[DB READY] Connected to database at: {DB_PATH}")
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
        conn = sqlite3.connect(DB_PATH, timeout=10.0)
        conn.row_factory = sqlite3.Row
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
            model="llama3-8b-8192",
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
            f"**{village} கிராமத்திற்கான தொழில் திட்ட வழிகாட்டுதல் ({taluk} வட்டம்)**\n\n"
            f"1. **சந்தை தேவை & வாய்ப்பு**: {village} கிராமத்தில் உள்ள சுமார் {hh_count:,} குடும்பங்களின் தினசரி நுகர்வுத் தேவையை இலக்காகக் கொண்டு {category} சார்ந்த தொழிலை தொடங்குவது நிலையான வருவாய் தரும்.\n\n"
            f"2. **மூலதன கட்டமைப்பு**: தொழில் முனைவோர் சொந்த முதலீடு (10%): ₹{margin:,.0f} | மொத்த திட்ட மதிப்பு: ₹{cost:,.0f} | அங்கீகரிக்கப்பட்ட அரசு சலுகைக் கடன் (90%): ₹{loan:,.0f}.\n\n"
            f"3. **அரசு மானிய இணைப்பு**: இத்தொழிலுக்கு {scheme} மற்றும் TN UYEGP திட்டத்தின் கீழ் 25% முதல் 35% வரை மூலதன மானியம் பெற தகுதி உள்ளது. ஆரம்ப கட்டத்தில் 6 மாத தவணை சலுகை காலம் (Moratorium Grace Period) பொருந்தும்.\n\n"
            f"4. **நடைமுறை மூலதனம்**: உள்ளூர் அறுவடை கால பணப்புழக்க சுழற்சிகளை சமாளிக்க 45 முதல் 60 நாட்களுக்கான மூலப்பொருள் மற்றும் அவசர கையிருப்பு நிதி பராமரிக்கப்பட வேண்டும்."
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

Language Instruction: {"Strictly respond in fluent, professional Tamil script (தமிழ்) only. All headings and sentences must be in pure Tamil." if is_tamil else "Respond in clear professional English."}

Provide a bankable business plan breakdown tailored specifically for {village}:
1. 🎯 Market Opportunity & Catchment Demand in {village}
2. ⚙️ Machinery, Local Sourcing & Facility Setup
3. 🏛️ Applicable Subsidies ({financial['scheme_name']} / TN UYEGP / PMFME)
4. 📈 Working Capital Controls & Risk Mitigation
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
        conn = sqlite3.connect(DB_PATH, timeout=10.0)
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO analyses (taluk, village, category, margin, total_outlay, loan, response) 
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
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