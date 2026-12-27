from typing import Dict, Any

def generate_business_advice(location: str, business_category: str, financial_plan: Dict[str, Any], market_feasibility: Dict[str, Any]) -> Dict[str, Any]:
    pop = market_feasibility.get("market_reach", {}).get("population", 5000)
    comp_level = market_feasibility.get("market_demand", {}).get("competition_level", "Medium")
    emi = financial_plan.get("monthly_emi", 0)
    scheme = financial_plan.get("scheme_name", "MoSJE Concessional Scheme")
    vetted = market_feasibility.get("vetted_opportunities", [])

    niche_text = f"Priority enterprise recommendation: {vetted[0].get('Opportunity')}" if vetted else "Targeting unmet local micro demand"

    opportunity_text = (
        f"In {location} (Census population catchment: {pop:,}), the {business_category} sector shows strong potential. "
        f"With competition indexed as '{comp_level}', the enterprise should capitalize on {niche_text}."
    )

    pricing_text = (
        "Adopt a Value-Plus Penetration Pricing approach: Benchmark daily essential commodities at transparent mandi rates "
        "to guarantee consistent footfall, while capturing 25-40% gross margins on specialized or packaged goods."
    )

    differentiation_ideas = [
        "Direct morning and evening delivery via WhatsApp broadcasts to regular village families.",
        "Sourcing raw commodities directly from local farmers to protect margins against wholesale inflation.",
        "Custom staple bundle discounts for regular local households."
    ]

    working_capital_text = (
        f"Estimated monthly equivalent installment under {scheme} is INR {emi:,.2f}. "
        f"Maintain an emergency operating buffer equivalent to 60-90 days of inventory to navigate crop seasonality."
    )

    return {
        "status": "Cuddalore Domain Rule Engine Active",
        "business_opportunity": opportunity_text,
        "customer_segment": "Local agricultural families, daily wage earners, commuters, and village institutions",
        "pricing_guidance": pricing_text,
        "differentiation_ideas": differentiation_ideas,
        "working_capital_advice": working_capital_text
    }