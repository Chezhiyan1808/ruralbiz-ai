import math
from typing import Dict, Any, List

def match_sector_schemes(category: str, cost: float, external_schemes: List[Dict] = None) -> List[Dict]:
    cat = category.lower()
    matched = []

    # Map from external CSV if provided
    if external_schemes:
        for s in external_schemes:
            s_name = str(s.get("Scheme_Name", ""))
            s_biz = str(s.get("Suitable_Businesses", "")).lower()
            s_id = str(s.get("Scheme_ID", ""))

            # Food & Agro -> PMFME priority
            if any(k in cat for k in ["food", "agro", "jackfruit", "cashew", "snacks"]) and ("pmfme" in s_name.lower() or "food" in s_biz):
                matched.append(s)
            # Service, Retail, Mobile, Two Wheeler -> UYEGP, TWEES, MUDRA
            elif any(k in cat for k in ["grocery", "kirana", "retail", "mobile", "service", "two-wheeler", "vehicle"]):
                if any(x in s_name.lower() for x in ["uyegp", "mudra", "cgtmse"]):
                    matched.append(s)
            # Textile / Garments -> NEEDS, UYEGP
            elif "textile" in cat or "garment" in cat:
                if any(x in s_name.lower() for x in ["needs", "uyegp", "capital subsidy"]):
                    matched.append(s)
            # Agriculture inputs & fertilizer -> UYEGP, MUDRA
            elif "agri" in cat or "fertilizer" in cat:
                if any(x in s_name.lower() for x in ["pmegp", "uyegp", "mudra"]):
                    matched.append(s)

    return matched

def route_government_schemes(project_cost: float, loan_amount: float, category: str, external_schemes: List[Dict] = None) -> Dict[str, Any]:
    cat = category.lower()
    
    # 1. Dynamic Scheme Identification based on Category & Project Cost
    if any(k in cat for k in ["food", "agro", "jackfruit", "cashew"]):
        primary_scheme = "PMFME + MoSJE Concessional Credit"
        subsidy_info = "35% Credit-Linked Capital Subsidy (PMFME) up to ₹10 Lakhs"
        interest_rate = 8.0
        tenure_years = 3.5
        moratorium_months = 6
        description = "PMFME Special Scheme for Food Processing Clusters in Cuddalore with 8% concessional interest."
    
    elif any(k in cat for k in ["two-wheeler", "mobile", "repair", "service"]):
        primary_scheme = "TN UYEGP + MUDRA Service Assistance"
        subsidy_info = "25% State Capital Subsidy (max ₹3.75 Lakhs) via TN MSME Dept"
        interest_rate = 7.5
        tenure_years = 3.0
        moratorium_months = 3
        description = "Targeted service sector financing for rural technicians and repair workshops."

    elif any(k in cat for k in ["grocery", "kirana", "daily"]):
        primary_scheme = "TN UYEGP (Retail & Trading Scheme)"
        subsidy_info = "25% Capital Subsidy on Project Cost (Govt of Tamil Nadu)"
        interest_rate = 8.0
        tenure_years = 3.0
        moratorium_months = 3
        description = "Micro-trading and retail kirana concessional financing for village provisions."

    elif any(k in cat for k in ["textile", "garment"]):
        primary_scheme = "TN NEEDS / PMEGP Garment Retail Cluster"
        subsidy_info = "25% Margin Money / Capital Subsidy linkage"
        interest_rate = 8.0
        tenure_years = 3.5
        moratorium_months = 6
        description = "Textile and garment retail promotion credit with DIC subsidy tie-up."

    elif project_cost <= 140000.0:
        primary_scheme = "MoSJE Micro Finance Scheme (SCA)"
        subsidy_info = "90% Concessional Lending at 6.5% interest"
        interest_rate = 6.5
        tenure_years = 3.0
        moratorium_months = 3
        description = "Grassroots micro-credit up to ₹1.40 Lakh via State Channelizing Agencies."
    else:
        primary_scheme = "MoSJE Enterprise Term Loan (SCA)"
        subsidy_info = "Concessional 8% rate with 6 months initial grace period"
        interest_rate = 8.0
        tenure_years = 3.5
        moratorium_months = 6
        description = "Large-scale rural enterprise loan with initial principal holiday."

    # 2. Capped loan
    max_loan = 4500000.0 if project_cost > 140000.0 else 125000.0
    capped_loan = min(loan_amount, max_loan)

    # 3. Quarterly Amortization
    total_quarters = 14
    moratorium_quarters = 2 if moratorium_months >= 6 else 1
    repayment_quarters = total_quarters - moratorium_quarters

    q_rate = (interest_rate / 100.0) / 4.0
    if q_rate > 0 and repayment_quarters > 0:
        eqi = capped_loan * q_rate * ((1 + q_rate)**repayment_quarters) / (((1 + q_rate)**repayment_quarters) - 1)
    else:
        eqi = capped_loan / max(1, repayment_quarters)

    monthly_emi = eqi / 3.0
    total_repayment = round((eqi * repayment_quarters) + (capped_loan * q_rate * moratorium_quarters), 2)
    total_interest = round(total_repayment - capped_loan, 2)

    # 4. Repayment Schedule
    quarterly_schedule = []
    balance = capped_loan

    for mq in range(1, moratorium_quarters + 1):
        quarterly_schedule.append({
            "quarter": f"Q{mq} (Grace)",
            "opening_balance": round(balance, 2),
            "principal_repayment": 0.0,
            "interest_payment": round(balance * q_rate, 2),
            "installment": round(balance * q_rate, 2),
            "closing_balance": round(balance, 2),
            "status": "Moratorium Active"
        })

    for rq in range(1, repayment_quarters + 1):
        q_num = moratorium_quarters + rq
        interest_charge = balance * q_rate
        principal_charge = eqi - interest_charge
        closing = max(0.0, balance - principal_charge)
        quarterly_schedule.append({
            "quarter": f"Q{q_num}",
            "opening_balance": round(balance, 2),
            "principal_repayment": round(principal_charge, 2),
            "interest_payment": round(interest_charge, 2),
            "installment": round(eqi, 2),
            "closing_balance": round(closing, 2),
            "status": "Active Repayment"
        })
        balance = closing

    # Dynamic matched schemes from CSV
    dynamic_csv_matches = match_sector_schemes(category, project_cost, external_schemes)
    matched_official_schemes = []

    for s in dynamic_csv_matches[:3]:
        matched_official_schemes.append({
            "name": s.get("Scheme_Name"),
            "govt": s.get("Government", "Tamil Nadu / Central"),
            "benefit": s.get("Key_Benefit", subsidy_info),
            "eligibility": s.get("Key_Eligibility", "Eligible entrepreneur")
        })

    if not matched_official_schemes:
        matched_official_schemes = [
            {"name": primary_scheme, "govt": "MoSJE / MSME TN", "benefit": subsidy_info, "eligibility": "10% Margin contribution"},
            {"name": "MUDRA (PMMY)", "govt": "Govt of India", "benefit": "Collateral-free credit", "eligibility": "Non-farm micro units"}
        ]

    return {
        "scheme_name": primary_scheme,
        "scheme_description": description,
        "subsidy_summary": subsidy_info,
        "interest_rate": interest_rate,
        "tenure_years": tenure_years,
        "moratorium_months": moratorium_months,
        "eligible_loan": round(capped_loan, 2),
        "monthly_emi": round(monthly_emi, 2),
        "quarterly_installment": round(eqi, 2),
        "total_quarters": total_quarters,
        "repayment_quarters": repayment_quarters,
        "total_repayment": total_repayment,
        "total_interest": total_interest,
        "quarterly_schedule": quarterly_schedule,
        "matched_official_schemes": matched_official_schemes
    }