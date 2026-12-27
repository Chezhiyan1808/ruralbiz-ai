import os
import sqlite3
from typing import Dict, Any, List
from database import db_manager

def get_benchmarks_by_category(category: str) -> List[Dict[str, Any]]:
    cat = category.lower()
    
    if "two-wheeler" in cat or "vehicle" in cat or "service" in cat or "mechanic" in cat:
        return [
            {"product": "Engine Oil (Mineral 4T)", "market_price": 380, "unit": "litre"},
            {"product": "Synthetic Oil (Premium)", "market_price": 750, "unit": "litre"},
            {"product": "General Water Wash & Lube", "market_price": 150, "unit": "service"},
            {"product": "Brake Shoe Set", "market_price": 280, "unit": "set"},
            {"product": "Chain & Sprocket Kit", "market_price": 1150, "unit": "kit"},
            {"product": "Tubeless Puncture Repair", "market_price": 80, "unit": "fix"},
            {"product": "Full Engine General Overhaul", "market_price": 650, "unit": "job"},
            {"product": "Battery Charging & Check", "market_price": 100, "unit": "unit"}
        ]
    elif "grocery" in cat or "kirana" in cat or "provision" in cat:
        return [
            {"product": "Ponni Rice (A-Grade)", "market_price": 56, "unit": "kg"},
            {"product": "Toor Dal (Premium)", "market_price": 165, "unit": "kg"},
            {"product": "Sunflower Cooking Oil", "market_price": 135, "unit": "litre"},
            {"product": "Refined Sugar", "market_price": 42, "unit": "kg"},
            {"product": "Atta Wheat Flour", "market_price": 45, "unit": "kg"},
            {"product": "Mustard & Spices Combo", "market_price": 60, "unit": "100g"},
            {"product": "Detergent Washing Powder", "market_price": 95, "unit": "kg"},
            {"product": "Dust Tea Pack", "market_price": 240, "unit": "kg"}
        ]
    elif "healthcare" in cat or "medical" in cat:
        return [
            {"product": "Paracetamol & Analgesics", "market_price": 25, "unit": "strip"},
            {"product": "Antiseptic Solution & Dettol", "market_price": 90, "unit": "bottle"},
            {"product": "First Aid Bandages & Gauze", "market_price": 45, "unit": "roll"},
            {"product": "Digital BP Monitor Check", "market_price": 20, "unit": "check"},
            {"product": "Blood Glucose Test Strip", "market_price": 30, "unit": "test"},
            {"product": "Pulse Oximeter", "market_price": 650, "unit": "device"},
            {"product": "Baby Nutritional Formula", "market_price": 380, "unit": "tin"},
            {"product": "Surgical Gloves & Masks", "market_price": 15, "unit": "pair"}
        ]
    elif "textile" in cat or "garment" in cat:
        return [
            {"product": "Cotton Sarees (Daily Wear)", "market_price": 450, "unit": "piece"},
            {"product": "Dhotis & Traditional Sets", "market_price": 320, "unit": "piece"},
            {"product": "Readymade Kids Wear", "market_price": 280, "unit": "set"},
            {"product": "Men's Casual Shirts", "market_price": 350, "unit": "piece"},
            {"product": "Nighties & Home Wear", "market_price": 220, "unit": "piece"},
            {"product": "School Uniform Fabrics", "market_price": 180, "unit": "meter"},
            {"product": "Bedsheets & Pillow Covers", "market_price": 390, "unit": "set"},
            {"product": "Innerwear & Hosiery Items", "market_price": 110, "unit": "piece"}
        ]
    elif "mobile" in cat or "service centre" in cat or "csc" in cat:
        return [
            {"product": "Tempered Screen Protector", "market_price": 120, "unit": "piece"},
            {"product": "Fast Charging Adapter (20W)", "market_price": 350, "unit": "unit"},
            {"product": "Type-C Braided Cable", "market_price": 150, "unit": "piece"},
            {"product": "Display Replacement Fitting", "market_price": 1400, "unit": "job"},
            {"product": "Aadhaar / Certificate Print", "market_price": 30, "unit": "page"},
            {"product": "PAN Card Application", "market_price": 150, "unit": "service"},
            {"product": "Mobile Battery Replacement", "market_price": 750, "unit": "piece"},
            {"product": "Software Flashing & OS Reset", "market_price": 300, "unit": "job"}
        ]
    else:
        return [
            {"product": "Raw Cashew Nuts", "market_price": 135, "unit": "kg"},
            {"product": "Cashew W320 (Processed)", "market_price": 720, "unit": "kg"},
            {"product": "Raw Jackfruit (Mandi)", "market_price": 35, "unit": "kg"},
            {"product": "Jackfruit Chips (Retail)", "market_price": 320, "unit": "kg"},
            {"product": "Jackfruit Jam / Halwa", "market_price": 180, "unit": "500g"},
            {"product": "Groundnut Pods", "market_price": 85, "unit": "kg"},
            {"product": "Cold Pressed Gingelly Oil", "market_price": 260, "unit": "litre"},
            {"product": "Nitrogen Packaging Pouches", "market_price": 15, "unit": "10-pack"}
        ]

def get_scarcity_and_success_metrics(category: str, taluk: str, households: int, is_tamil: bool = False):
    cat = category.lower()

    if "two-wheeler" in cat or "service" in cat:
        scarcity = "High (82% Gap)" if not is_tamil else "அதிக தட்டுப்பாடு (82% இடைவெளி)"
        success_rate = 88
        reason = (
            f"Most riders travel to {taluk} town for service; doorstep village repair has immediate captive demand."
            if not is_tamil else
            f"{taluk} நகரத்திற்கு செல்லாமல் கிராமத்திலேயே பழுதுநீக்கும் சேவை கிடைப்பதால் நேரடி நுகர்வோர் ஆதரவு உறுதி."
        )
    elif "grocery" in cat or "kirana" in cat:
        scarcity = "Moderate (48% Gap)" if not is_tamil else "மிதமான தட்டுப்பாடு (48% இடைவெளி)"
        success_rate = 81
        reason = (
            "Essential daily staple demand; high survival rate if inventory credit lines are properly managed."
            if not is_tamil else
            "அத்தியாவசிய நுகர்வுப் பொருட்கள் என்பதால் நிலையான சுழற்சி; கடன் பாக்கிகளை கட்டுப்படுத்தினால் அதிக வெற்றி."
        )
    elif "healthcare" in cat or "medical" in cat:
        scarcity = "Critical (89% Gap)" if not is_tamil else "மிக அதிக தட்டுப்பாடு (89% இடைவெளி)"
        success_rate = 92
        reason = (
            "Severe shortage of retail medical stores in interior village panchayats."
            if not is_tamil else
            "உள்ளூர் கிராம ஊராட்சிகளில் மருந்தகங்கள் இல்லாததால் நேரடித் தேவை மிக அதிகம்."
        )
    elif "textile" in cat or "garment" in cat:
        scarcity = "Moderate (54% Gap)" if not is_tamil else "மிதமான தட்டுப்பாடு (54% இடைவெளி)"
        success_rate = 74
        reason = (
            "Festive and seasonal wedding demand; inventory must adapt to harvest cycles."
            if not is_tamil else
            "திருவிழா மற்றும் அறுவடை காலங்களில் அதிக விற்பனை; ஆடை ரகங்களை சீராக மாற்ற வேண்டும்."
        )
    elif "mobile" in cat or "csc" in cat:
        scarcity = "High (76% Gap)" if not is_tamil else "அதிக தட்டுப்பாடு (76% இடைவெளி)"
        success_rate = 85
        reason = (
            "Strong rural demand for online government certificate applications and smartphone repairs."
            if not is_tamil else
            "அரசு சான்றிதழ் விண்ணப்பங்கள் மற்றும் மொபைல் ரீசார்ஜ் தேவைகள் கிராமப்புறங்களில் தொடர்ந்து அதிகம்."
        )
    else:
        scarcity = "Very High (86% Gap)" if not is_tamil else "மிக அதிக தட்டுப்பாடு (86% இடைவெளி)"
        success_rate = 89
        reason = (
            f"Panruti/Cuddalore cashew & jackfruit hub offers direct raw material with high margin on value addition."
            if not is_tamil else
            "பலா மற்றும் முந்திரி நேரடி மூலப்பொருள் கிடைப்பதால் மதிப்புக்கூட்டல் மூலம் அதிக லாப விகிதம் சாத்தியம்."
        )

    return {
        "scarcity_level": scarcity,
        "success_rate": f"{success_rate}%",
        "success_percentage": success_rate,
        "viability_reason": reason
    }

def calculate_feasibility(district: str, taluk: str, village: str, category: str, language: str = "en") -> Dict[str, Any]:
    census = {}
    try:
        if hasattr(db_manager, "get_village_census"):
            census = db_manager.get_village_census(taluk, village) or {}
        elif hasattr(db_manager, "get_census"):
            census = db_manager.get_census(taluk, village) or {}
        elif hasattr(db_manager, "get_census_data"):
            census = db_manager.get_census_data(taluk, village) or {}
        elif hasattr(db_manager, "census_data"):
            census_dict = getattr(db_manager, "census_data", {})
            if isinstance(census_dict, dict):
                census = census_dict.get(taluk, {}).get(village, {})
    except Exception as e:
        print("Census safe lookup notice:", e)

    pop = int(census.get("population") or census.get("tot_p") or 3104)
    hh = int(census.get("households") or census.get("no_hh") or 660)
    workers = int(census.get("workers") or census.get("tot_work_p") or int(pop * 0.45))
    
    cat_lower = category.lower()
    if "service" in cat_lower or "two-wheeler" in cat_lower:
        reach = int(hh * 0.75)
        monthly_spend = reach * 1500
    elif "grocery" in cat_lower or "kirana" in cat_lower:
        reach = int(hh * 0.90)
        monthly_spend = reach * 3500
    else:
        reach = int(hh * 0.65)
        monthly_spend = reach * 2800

    is_tamil = language.lower() in ["ta", "tamil"]
    
    if "two-wheeler" in cat_lower or "service" in cat_lower:
        swot = {
            "strengths": [
                f"நேரடி நுகர்வு: {village} கிராமத்தில் உள்ள இருசக்கர வாகனங்களுக்கு உடனடி பழுதுநீக்கும் சேவை வாய்ப்பு." if is_tamil else f"Captive local customer base across {hh:,} households in {village} needing regular two-wheeler maintenance.",
                f"{taluk} வர்த்தக மையத்துடன் போக்குவரத்து இணைப்பு மற்றும் குறைந்த கடை வாடகை செலவு." if is_tamil else f"Low store overheads compared to {taluk} town center with door-to-door village pickup advantage.",
                f"அருகிலுள்ள கிராமங்களுக்கும் சேர்த்து பிக்கப் & டிராப் சேவை வழங்கும் தனித்துவம்." if is_tamil else f"Grassroots trust with repeat servicing for local commuter bikes and scooters."
            ],
            "weaknesses": [
                f"அசல் உதிரிபாகங்கள் (Genuine Spares) வாங்க {taluk} நகரை சார்ந்திருக்க வேண்டிய சூழல்." if is_tamil else f"Inventory sourcing of OEM spare parts reliant on regional distributors in {taluk}.",
                f"தொடக்க கால ஹைட்ராலிக் லிப்ட், ஏர் கம்ப்ரஸர் மற்றும் டூல்ஸ் வாங்குவதற்கான மூலதன ஒதுக்கீடு தேவை." if is_tamil else f"Initial tooling and pressure washing equipment setup requires upfront capital discipline.",
                f"விவசாய அறுவடை காலங்களில் உள்ளூர் மக்களின் கடன் பாக்கி சவால்கள்." if is_tamil else f"Short-term customer credit requests during pre-harvest agricultural phases."
            ],
            "opportunities": [
                f"MUDRA மற்றும் TN UYEGP மூலம் 25% மூலதன மானியம் பெற்று உதிரிபாக விற்பனையையும் விரிவுபடுத்துதல்." if is_tamil else f"Government subsidy linkage via TN UYEGP / MUDRA (up to 25% capital grant).",
                f"விவசாய பவர் டில்லர்கள் மற்றும் ஸ்ப்ரேயர் பழுதுபார்க்கும் சேவையை இணைப்பது கூடுதல் வருவாய் தரும்." if is_tamil else f"Expansion into agrarian sprayer and micro-machinery mechanical servicing.",
                f"வாட்ஸ்அப் மூலமாக சர்வீஸ் முடித்த வாகன டெலிவரி அறிவிப்புகள் மற்றும் இன்சூரன்ஸ் புதுப்பித்தல்." if is_tamil else f"WhatsApp reminder system for periodic oil changes and two-wheeler insurance renewals."
            ],
            "threats": [
                f"உள்ளூர் அங்கீகரிக்கப்படாத சிறு மெக்கானிக்குகளின் குறைந்த கட்டண முறை." if is_tamil else f"Price competition from informal roadside mechanics operating without tax overheads.",
                f"பருவமழை காலங்களில் சேற்றுப் பாதைகளால் வழக்கமான பைக் சர்வீஸ் எண்ணிக்கை குறைதல்." if is_tamil else f"Monsoon slowdowns temporarily reducing daily vehicle turnaround frequency.",
                f"உதிரிபாகங்கள் மற்றும் என்ஜின் ஆயில் விலை ஏற்ற இறக்கங்கள்." if is_tamil else f"Volatile wholesale procurement pricing on engine lubricants and rubber tires."
            ]
        }
    elif "grocery" in cat_lower or "kirana" in cat_lower:
        swot = {
            "strengths": [
                f"{village} பகுதியில் உள்ள {hh:,} குடும்பங்களின் தினசரி மளிகைத் தேவைகளுக்கான நேரடி சந்தை." if is_tamil else f"Direct recurring retail daily demand across {hh:,} households in {village}.",
                f"அத்தியாவசியப் பொருட்கள் என்பதால் நிலையான தினசரி பணப்புழக்கம்." if is_tamil else f"Consistent daily cash inflow with inelastic demand for essential commodities.",
                f"கிராம வாரியான நேரடி நுகர்வோர் நம்பிக்கை மற்றும் சுலபமான அணுகல்." if is_tamil else f"High brand loyalty and personalized doorstep delivery for elder residents."
            ],
            "weaknesses": [
                f"தொடக்க 45 நாட்களுக்கான மளிகை சரக்கு இருப்பு வைக்க சுழற்சி நிதி தேவை." if is_tamil else f"Working capital lockup in high-volume, low-margin inventory items.",
                f"அழுகக்கூடிய காய்கறிகள் மற்றும் பால் பொருட்களுக்கான குளிரூட்டும் வசதி இல்லாமை." if is_tamil else f"Spoilage risks for perishables, dairy, and bakery items without dedicated chilling.",
                f"உள்ளூர் வாரக்கடன் வழக்கம் லாப வரம்பை பாதிக்கும் வாய்ப்பு." if is_tamil else f"Informal village customer ledger credit cycles eating into weekly liquidity."
            ],
            "opportunities": [
                f"உள்ளூர் அரிசி ஆலைகள் மற்றும் ஒழுங்குமுறை சந்தையுடன் நேரடி கொள்முதல் இணைப்பு." if is_tamil else f"Direct farmgate sourcing of grains and pulses from Panruti/Cuddalore regulated shandies.",
                f"TN UYEGP மற்றும் PMEGP திட்டங்கள் மூலம் மானியத்துடன் கூடிய விரிவாக்கம்." if is_tamil else f"Capital subsidy linkage under TN UYEGP with institutional working capital credit.",
                f"மொபைல் ரீசார்ஜ் மற்றும் சிறு பணப்பரிவர்த்தனை சேவைகளை கடையிலேயே வழங்குதல்." if is_tamil else f"Addition of micro-ATM and digital bill payments to drive daily store footfalls."
            ],
            "threats": [
                f"அருகிலுள்ள நகரத்து சூப்பர் மார்க்கெட்டுகள் மற்றும் வாரச்சந்தை வியாபாரிகளின் போட்டி." if is_tamil else f"Aggressive pricing from regional weekly shandies and town wholesale centers.",
                f"பருப்பு மற்றும் சமையல் எண்ணெய் மொத்த விலைகளில் ஏற்படும் திடீர் உயர்வு." if is_tamil else f"Margin squeeze due to commodity wholesale inflation on edible oils and pulses.",
                f"விவசாய வருமான ஏற்றத்தாழ்வுகளால் நுகர்வு குறைவு." if is_tamil else f"Drop in consumption baskets during prolonged rural drought or seasonal lulls."
            ]
        }
    else:
        swot = {
            "strengths": [
                f"{village} பகுதியில் உள்ள {hh:,} குடும்பங்கள் மற்றும் {workers:,} உழைப்பாளர்களைக் கொண்ட நேரடி சந்தை." if is_tamil else f"Direct catchment of {hh:,} households and {workers:,} active agrarian producers in {village}.",
                f"{taluk} முந்திரி மற்றும் பலாப்பழ மண்டிகளுடன் நேரடி போக்குவரத்து இணைப்பு." if is_tamil else f"Direct logistic proximity to {taluk} cashew processing belt and jackfruit markets.",
                f"குறைந்த கடை வாடகை மற்றும் உள்ளூர் மூலப்பொருள் கொள்முதல் வசதி." if is_tamil else f"Minimal storage rentals and abundant seasonal raw agricultural supplies."
            ],
            "weaknesses": [
                f"தொடக்க முதல் 60 நாட்களுக்கு அறுவடை சுழற்சியை சமாளிக்க நடைமுறை மூலதன பாதுகாப்பு தேவை." if is_tamil else f"Initial operating liquidity buffer required during the first 60 days in {village}.",
                f"{taluk} சந்தை மொத்த விலை ஏற்ற இறக்கங்களை சார்ந்திருக்க வேண்டிய நிலை." if is_tamil else f"Procurement prices exposed to wholesale price swings in {taluk} shandies.",
                f"குளிரூட்டும் உலர் சேமிப்பு கிடங்கு இல்லாத பட்சத்தில் சேதாரம் ஏற்பட வாய்ப்பு." if is_tamil else f"Lack of humidity-controlled dry warehousing causing seasonal storage degradation."
            ],
            "opportunities": [
                f"PMFME திட்டத்தின் கீழ் 35% வரை அரசு மூலதன மானியம் பெரும் வசதி." if is_tamil else f"Government capital subsidy linkage via PMFME (35%) and TN UYEGP (25%).",
                f"மதிப்புக்கூட்டப்பட்ட பலா சிப்ஸ், முந்திரி பாக்கெட்கள் தயாரித்து வாட்ஸ்அப் மூலம் நேரடி விற்பனை." if is_tamil else f"Value-addition into branded vacuum-sealed packs for district-wide retail distribution.",
                f"மாவட்டத்தின் முக்கிய நெடுஞ்சாலைகள் மற்றும் சுற்றுலா பயணிகளுக்கு நேரடி சப்ளை." if is_tamil else f"Supply tie-ups with roadside motels and bus-stop retail outlets across Cuddalore routes."
            ],
            "threats": [
                f"விவசாய அறுவடை பருவ நிலைகளை சார்ந்த பணப்புழக்க சுழற்சி." if is_tamil else f"Agricultural seasonality directly impacting rural household discretionary spending.",
                f"ஒழுங்கமைக்கப்படாத இடைத்தரகர்களின் விலை ஆதிக்கம்." if is_tamil else f"Intermediary price cartels dictating farmgate purchase prices in peak season.",
                f"கோடைக்காலத்தில் குளிரூட்டல் இல்லாத சேமிப்பினால் ஏற்படும் பூச்சி மற்றும் தர இழப்பு." if is_tamil else f"Perishable inventory spoilage during hot summer peaks without solar cold backup."
            ]
        }

    viability = get_scarcity_and_success_metrics(category, taluk, hh, is_tamil)

    return {
        "status": "success",
        "market_reach": {
            "population": pop,
            "households": hh,
            "estimated_potential_customers": reach
        },
        "market_demand": {
            "estimated_monthly_demand_value": monthly_spend
        },
        "viability": viability,
        "prices": get_benchmarks_by_category(category),
        "swot": swot,
        "vetted_opportunities": [
            "Value-Added Packaging & Processing",
            "Door-to-Door Rural Retail Channel",
            "Mandi Aggregation Point"
        ]
    }