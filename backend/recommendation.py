from typing import Dict, Any, List

CATEGORY_ENTERPRISES = {
    "food": [
        {
            "name": "Jackfruit Vacuum Chips & Value-Add Unit",
            "min_investment": 40000,
            "max_investment": 350000,
            "demand": "High",
            "locations": ["agro corridor", "mandi vicinity", "main road"],
            "customers": ["transit travellers", "retail marts", "local families"],
            "reason": "Direct farmgate sourcing with 45%+ value addition margins.",
            "location_reason": "High accessibility to wholesale fruit shandies and highways."
        },
        {
            "name": "Cashew Kernel Grading & Nitrogen Packing",
            "min_investment": 50000,
            "max_investment": 500000,
            "demand": "High",
            "locations": ["processing belt", "market junction", "panchayat road"],
            "customers": ["bakeries", "sweet stalls", "district wholesalers"],
            "reason": "Panruti/Cuddalore cashew belt gives immediate competitive procurement.",
            "location_reason": "Proximity to dry warehousing and logistics links."
        },
        {
            "name": "Traditional Cold-Pressed Oil Extraction (Chekku)",
            "min_investment": 35000,
            "max_investment": 250000,
            "demand": "High",
            "locations": ["village market", "residential clusters", "bus stop"],
            "customers": ["health-conscious households", "local grocers"],
            "reason": "High recurring village demand for groundnut and gingelly cooking oil.",
            "location_reason": "Central village gathering spot builds doorstep trust."
        }
    ],
    "two-wheeler": [
        {
            "name": "Two-Wheeler Quick-Lube & Water Wash Ramp",
            "min_investment": 30000,
            "max_investment": 200000,
            "demand": "High",
            "locations": ["main road", "village entrance", "petrol bunk stretch"],
            "customers": ["commuter bike owners", "daily workers", "farmers"],
            "reason": "Every rural household operates 1-2 bikes needing regular wash and oil top-ups.",
            "location_reason": "Roadside entry points capture passing village traffic."
        },
        {
            "name": "Multi-Brand Two-Wheeler Repair & Spares Depot",
            "min_investment": 50000,
            "max_investment": 400000,
            "demand": "High",
            "locations": ["bus route", "bazaar street", "near panchayat office"],
            "customers": ["motorcycle riders", "milk vendors", "auto operators"],
            "reason": "Eliminates village travel to taluk headquarters for minor overhauls.",
            "location_reason": "Central commercial hubs allow convenient vehicle drop-offs."
        },
        {
            "name": "Agro-Sprayer & Bike Electrical Diagnostics",
            "min_investment": 20000,
            "max_investment": 150000,
            "demand": "Medium",
            "locations": ["market hub", "village centre"],
            "customers": ["farmers", "electric bike users", "youth"],
            "reason": "Dual-service model catering to agricultural pumps and motorcycle batteries.",
            "location_reason": "Proximity to agrarian hamlets provides steady service bookings."
        }
    ],
    "grocery": [
        {
            "name": "Daily Provisions & Farm-Fresh Staples Store",
            "min_investment": 25000,
            "max_investment": 300000,
            "demand": "High",
            "locations": ["residential clusters", "temple street", "village junction"],
            "customers": ["resident families", "daily-wage workers"],
            "reason": "Inelastic daily demand for rice, lentils, spices, and cleaning supplies.",
            "location_reason": "High residential density ensures walk-in footfalls."
        },
        {
            "name": "Micro-Wholesale Kirana & Bulk Supply Depot",
            "min_investment": 60000,
            "max_investment": 500000,
            "demand": "High",
            "locations": ["bus stand road", "weekly market edge"],
            "customers": ["tea stalls", "petty shop owners", "catering cooks"],
            "reason": "Supplies lower-tier street vendors who cannot travel daily to town mandis.",
            "location_reason": "Easy vehicle loading and delivery turnaround."
        },
        {
            "name": "Mini Departmental Store with Doorstep Delivery",
            "min_investment": 40000,
            "max_investment": 350000,
            "demand": "High",
            "locations": ["main village approach", "panchayat road"],
            "customers": ["working households", "senior citizens"],
            "reason": "Higher average bill value through packaged FMCG goods and WhatsApp orders.",
            "location_reason": "Visible frontage attracts recurring family baskets."
        }
    ],
    "healthcare": [
        {
            "name": "Village Pharmacy & Essential First-Aid Centre",
            "min_investment": 50000,
            "max_investment": 450000,
            "demand": "High",
            "locations": ["near primary health centre", "bus stop", "bazaar"],
            "customers": ["patients", "elderly residents", "mothers"],
            "reason": "Interior hamlets face severe scarcity of OTC drugs and cold-chain medicine.",
            "location_reason": "Proximity to clinics or central stops ensures vital accessibility."
        },
        {
            "name": "Generic Medicine Depot & Diagnostic Test Point",
            "min_investment": 40000,
            "max_investment": 300000,
            "demand": "High",
            "locations": ["main junction", "residential road"],
            "customers": ["chronic care patients (diabetes/BP)", "families"],
            "reason": "50-70% lower prices on generic medications drive high rural prescription shifts.",
            "location_reason": "High-footfall common streets encourage repeat monthly refills."
        },
        {
            "name": "Surgical Goods & Baby Nutrition Outpost",
            "min_investment": 30000,
            "max_investment": 250000,
            "demand": "Medium",
            "locations": ["commercial street", "near hospital road"],
            "customers": ["young parents", "post-op patients", "elders"],
            "reason": "Specialty supplies like adult diapers, supplements, and sanitizers.",
            "location_reason": "Easy road access for emergency purchases."
        }
    ],
    "mobile": [
        {
            "name": "E-Sevai Common Service Centre (CSC) & Citizen Desk",
            "min_investment": 20000,
            "max_investment": 150000,
            "demand": "High",
            "locations": ["panchayat office vicinity", "bus stop", "school road"],
            "customers": ["farmers", "students", "pensioners"],
            "reason": "High demand for Aadhaar printouts, Patta-Chitta, certificates, and welfare applications.",
            "location_reason": "Official administrative hubs foster government service footfalls."
        },
        {
            "name": "Smartphone Display, Battery & Micro-Soldering Lab",
            "min_investment": 35000,
            "max_investment": 250000,
            "demand": "High",
            "locations": ["market hub", "youth hangout street"],
            "customers": ["smartphone users", "students", "commuters"],
            "reason": "Quick turnaround on cracked screens and charging ports without sending devices to city.",
            "location_reason": "Central commercial spots with high youngster footfalls."
        },
        {
            "name": "Mobile Accessories & Micro-ATM Cash Point",
            "min_investment": 25000,
            "max_investment": 200000,
            "demand": "High",
            "locations": ["main road junction", "grocery strip"],
            "customers": ["villagers needing urgent cash", "commuters"],
            "reason": "Bank ATM shortages in hamlets make AePS biometric cash withdrawal highly lucrative.",
            "location_reason": "High visibility encourages routine cash-out and recharge visits."
        }
    ],
    "textile": [
        {
            "name": "Rural Readymade Garments & School Uniforms",
            "min_investment": 35000,
            "max_investment": 300000,
            "demand": "High",
            "locations": ["school road", "bazaar street"],
            "customers": ["school students", "parents", "children"],
            "reason": "Seasonal uniform bulk peaks combined with regular daily-wear children garments.",
            "location_reason": "Near educational institutions and main shopping lanes."
        },
        {
            "name": "Traditional Sarees, Dhotis & Festival Apparel",
            "min_investment": 45000,
            "max_investment": 400000,
            "demand": "Medium",
            "locations": ["temple bazaar", "residential market"],
            "customers": ["women", "elderly residents", "festival shoppers"],
            "reason": "High spike in sales during Pongal, Deepavali, and wedding muhurtham seasons.",
            "location_reason": "Township or central village hub for family shopping."
        },
        {
            "name": "Tailoring Unit & Custom Fit Boutique",
            "min_investment": 20000,
            "max_investment": 150000,
            "demand": "High",
            "locations": ["residential interior", "near bus shelter"],
            "customers": ["women", "brides", "students"],
            "reason": "Consistent bespoke blouse, lining, and alteration demand with high service margins.",
            "location_reason": "Accessible safe street for residential walk-ins."
        }
    ]
}


def get_category_key(category_name: str) -> str:
    cat = category_name.lower()
    if "two-wheeler" in cat or "service" in cat or "mechanic" in cat:
        return "two-wheeler"
    elif "grocery" in cat or "kirana" in cat or "provision" in cat:
        return "grocery"
    elif "healthcare" in cat or "medical" in cat:
        return "healthcare"
    elif "mobile" in cat or "csc" in cat:
        return "mobile"
    elif "textile" in cat or "garment" in cat:
        return "textile"
    else:
        return "food"


def calculate_match(business: Dict[str, Any], investment: float, village: str) -> int:
    score = 0

    # 1. Investment Suitability (up to 40 pts)
    if business["min_investment"] <= investment <= business["max_investment"]:
        score += 40
    elif investment >= business["min_investment"] * 0.70:
        score += 28
    else:
        score += 15

    # 2. Demand Factor (up to 30 pts)
    if business["demand"] == "High":
        score += 30
    else:
        score += 22

    # 3. Capital Buffer Safety (up to 20 pts)
    if investment >= business["min_investment"] * 1.3:
        score += 20
    elif investment >= business["min_investment"]:
        score += 15
    else:
        score += 5

    # 4. Village Specific Localization (up to 10 pts)
    v_clean = village.lower()
    if any(k in v_clean for k in ["(m)", "(tp)", "town", "bazaar"]):
        score += 10
    else:
        score += 8

    return min(score, 98)


def recommend_businesses(location: str, investment: float, category: str = "food") -> Dict[str, Any]:
    cat_key = get_category_key(category)
    candidate_list = CATEGORY_ENTERPRISES.get(cat_key, CATEGORY_ENTERPRISES["food"])

    recommendations: List[Dict[str, Any]] = []

    for b in candidate_list:
        score = calculate_match(b, investment, location)
        recommendations.append({
            "business_name": b["name"],
            "match_score": score,
            "estimated_starting_investment": f"₹{b['min_investment']:,} - ₹{b['max_investment']:,}",
            "demand": b["demand"],
            "why_recommended": f"Tailored for {location}: {b['reason']}",
            "best_place_types": b["locations"],
            "target_customers": b["customers"],
            "location_reason": f"In {location}, {b['location_reason'].lower()}",
            "location": location
        })

    recommendations.sort(key=lambda x: x["match_score"], reverse=True)

    return {
        "status": "success",
        "category_used": cat_key,
        "location": location,
        "investment": investment,
        "recommendations": recommendations[:3]
    }