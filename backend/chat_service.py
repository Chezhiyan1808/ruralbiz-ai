import os
import asyncio
from pydantic import BaseModel
from starlette.concurrency import run_in_threadpool
import ollama

class ChatMessageRequest(BaseModel):
    message: str
    taluk: str = "Panruti"
    village: str = "Panruti"
    category: str = "Food & Agro-Processing (Jackfruit, Cashew, Snacks)"
    margin: float = 100000.0
    language: str = "en"

groq_client = None
groq_key = os.environ.get("GROQ_API_KEY", "").strip()
if groq_key:
    try:
        from groq import Groq
        groq_client = Groq(api_key=groq_key)
    except Exception as e:
        print("Groq Init Notice:", e)

def query_groq_chat(system_prompt: str, user_prompt: str) -> str:
    if not groq_client:
        return ""
    try:
        completion = groq_client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=650,
            temperature=0.3,
            timeout=5.0
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        print("Chat Groq Notice:", e)
        return ""

def query_ollama_chat(system_prompt: str, user_prompt: str) -> str:
    try:
        res = ollama.chat(
            model="llama3.1:8b",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            options={"temperature": 0.3, "num_predict": 500}
        )
        if res and "message" in res and "content" in res["message"]:
            return res["message"]["content"].strip()
    except Exception as e:
        print("Chat Ollama Notice:", e)
    return ""

def get_end_to_end_fallback(user_msg: str, taluk: str, village: str, is_tamil: bool) -> str:
    q = user_msg.lower()

    if any(k in q for k in ["two wheeler", "bike", "vehicle", "mechanic", "இருசக்கர", "பைக்", "வாகனம்"]):
        if is_tamil:
            return (
                f"🔧 **{village} ({taluk}) இருசக்கர வாகன சேவை மையம் - முழு தொழில் திட்டம்:**\n\n"
                f"1. **இயந்திரங்கள் & முதலீடு**: ஹைட்ராலிக் வாஷிங் லிப்ட், ஏர் கம்ப்ரஸர், டூல் கிட் மற்றும் பேட்டரி சார்ஜர் (மதிப்பீடு: ₹2.5 - ₹4 லட்சம்).\n"
                f"2. **அரசு மானிய கடன்**: TN UYEGP மூலம் 25% மானியம் அல்லது PMMY (MUDRA - Kishore) மூலம் ₹5 லட்சம் வரை பிணையில்லா கடன் பெறலாம்.\n"
                f"3. **அனுமதிகள்**: உத்யம் பதிவு (Udyam MSME) மற்றும் உள்ளூர் ஊராட்சி தொழில் உரிமம் (Trade License) போதுமானது.\n"
                f"4. **வருவாய் உத்தி**: கிராமப்புறங்களில் வீடுகளுக்கே சென்று பிக்கப் & டிராப் சேவை தருவதுடன், ஆயில் சேஞ்ச் மற்றும் டயர் பஞ்சர் சர்வீஸ் மூலம் மாத வருமானம் ₹35,000 - ₹50,000 ஈட்ட முடியும்."
            )
        else:
            return (
                f"🔧 **End-to-End Two-Wheeler Service Enterprise Plan for {village}, {taluk}:**\n\n"
                f"1. **Machinery & Setup**: Hydraulic service ramp, air compressor, diagnostic scan kit, and battery charger (Est. Outlay: INR 2.5L - 4.0L).\n"
                f"2. **Concessional Financing**: Eligible under TN UYEGP (25% capital subsidy) or PMMY MUDRA (Kishore - up to INR 5 Lakhs collateral-free).\n"
                f"3. **Licensing**: Udyam MSME registration and local Panchayat Trade License.\n"
                f"4. **Operating Strategy**: Offer doorstep village pickup/drop, fast-moving lubricants retail, and seasonal pump-motor mechanical repairs for recurring monthly cash flow."
            )
    elif any(k in q for k in ["jackfruit", "cashew", "chips", "food", "agro", "பலா", "முந்திரி", "சிப்ஸ்", "உணவு"]):
        if is_tamil:
            return (
                f"🍈 **{village} ({taluk}) உணவு & மதிப்புக்கூட்டல் தொழில் திட்டம்:**\n\n"
                f"1. **இயந்திரங்கள் & கட்டமைப்பு**: சிப்ஸ் ஸ்லைசர், டீஹைட்ரேட்டர், வேக்யூம் நைட்ரஜன் சீலிங் மெஷின் (திட்ட மதிப்பு: ₹3 - ₹6 லட்சம்).\n"
                f"2. **அரசு மானியம்**: PMFME திட்டத்தின் கீழ் 35% வரை (அதிகபட்சம் ₹10 லட்சம்) மத்திய/மாநில மூலதன மானியம் கிடைக்கும்.\n"
                f"3. **அனுமதிகள்**: FSSAI உணவு பாதுகாப்பு உரிமம், Udyam ஆதார் மற்றும் ஜிஎஸ்டி (தேவைப்பட்டால்).\n"
                f"4. **லாப உத்தி**: பண்ருட்டி சந்தையிலிருந்து நேரடியாக கொள்முதல் செய்து, பிராண்டட் 100g/250g பாக்கெட்டுகளாக மாவட்ட நெடுஞ்சாலை கடைகள் மற்றும் வாட்ஸ்அப் மூலம் விற்பனை செய்யலாம்."
            )
        else:
            return (
                f"🍈 **End-to-End Agro & Food Processing Plan for {village}, {taluk}:**\n\n"
                f"1. **Machinery Setup**: Continuous fryer, automated slicer, industrial dehydrator, and nitrogen band sealer (Outlay: INR 3L - 6L).\n"
                f"2. **Subsidy Routing**: PMFME scheme provides 35% credit-linked capital subsidy up to INR 10 Lakhs.\n"
                f"3. **Mandatory Compliances**: FSSAI Registration/License, Udyam Portal registration, and GSTIN.\n"
                f"4. **Route to Market**: Sourcing raw materials from Panruti regulated market and supplying branded retail packs to highway stalls and rural grocery chains."
            )
    elif any(k in q for k in ["grocery", "kirana", "provision", "shop", "மளிகை", "கடை"]):
        if is_tamil:
            return (
                f"🏪 **{village} மளிகை & அத்தியாவசிய பொருட்கள் அங்காடி திட்டம்:**\n\n"
                f"1. **சரக்கு இருப்பு & முதலீடு**: அரிசி, பருப்பு, எண்ணெய் மொத்த இருப்பு மற்றும் ஸ்டோரேஜ் ரேக்குகள் (மதிப்பீடு: ₹2 - ₹5 லட்சம்).\n"
                f"2. **கடன் வசதி**: PMMY MUDRA (Shishu/Kishore) மற்றும் MoSJE 8% சலுகைக் கடன்.\n"
                f"3. **அனுமதிகள்**: Udyam MSME, FSSAI Registration மற்றும் உள்ளூர் ஊராட்சி அனுமதி.\n"
                f"4. **விற்பனை உயர்வு**: அத்தியாவசிய பொருட்களுடன் மைக்ரோ-ஏடிஎம், மொபைல் ரீசார்ஜ் போன்ற சேவைகளை இணைத்தால் தினசரி கடைக்கு வரும் மக்களின் எண்ணிக்கை அதிகரிக்கும்."
            )
        else:
            return (
                f"🏪 **End-to-End Kirana & Provisions Store Plan for {village}, {taluk}:**\n\n"
                f"1. **Capital Allocation**: 70% in high-rotation grocery inventory (rice, oil, pulses) and 30% in racks and digital billing POS (INR 2L - 5L).\n"
                f"2. **Bank Financing**: PMMY MUDRA with low interest and working capital overdraft facilities.\n"
                f"3. **Licenses**: FSSAI Basic Registration, Shop & Establishment Act, and Udyam MSME.\n"
                f"4. **Footfall Strategy**: Combine staples with micro-ATM, Aadhaar cash withdrawal, and utility bill collection to maximize daily transactions."
            )
    elif any(k in q for k in ["medical", "health", "pharmacy", "மருந்தகம்", "மருந்து"]):
        if is_tamil:
            return (
                f"💊 **{village} கிராமப்புற மருந்தகம் & முதலுதவி மையம் திட்டம்:**\n\n"
                f"1. **முதலீடு**: குளிர்சாதன பெட்டி (மருந்துகள் கெடாமல் இருக்க), அலமாரிகள் மற்றும் தொடக்க மருந்துகள் இருப்பு (மதிப்பீடு: ₹3 - ₹5 லட்சம்).\n"
                f"2. **அரசு ஆதரவு**: TN UYEGP திட்டத்தின் கீழ் 25% மானிய கடன் பெறலாம்.\n"
                f"3. **கட்டாய தகுதி**: தமிழ்நாடு பார்மசி கவுன்சில் பதிவு பெற்ற டி.பார்ம்/பி.பார்ம் சான்றிதழ் மற்றும் Drug License (Form 20/21).\n"
                f"4. **சேவை விரிவாக்கம்**: BP, சுகர் பரிசோதனை மற்றும் முதலுதவி பொருட்களை விற்பனை செய்வதன் மூலம் உடனடி நன்மதிப்பும் நிலையான வருமானமும் பெறலாம்."
            )
        else:
            return (
                f"💊 **End-to-End Rural Pharmacy Plan for {village}, {taluk}:**\n\n"
                f"1. **Outlay**: Cold storage refrigerator for vaccines/insulin, display racks, and opening pharma inventory (INR 3L - 5L).\n"
                f"2. **Subsidies & Debt**: TN UYEGP 25% capital subsidy with 90% bank loan sanction.\n"
                f"3. **Statutory Requirements**: Valid D.Pharm/B.Pharm registered with TN State Pharmacy Council and Drug License (Form 20/21).\n"
                f"4. **Value-Add Services**: Basic vital monitoring (BP/Glucose tests) and OTC emergency first-aid supplies to establish rural footfall."
            )
    else:
        if is_tamil:
            return (
                f"💼 **{village} ({taluk}) தொழில் முனைவோருக்கான நேரடி வழிகாட்டுதல்:**\n\n"
                f"நீங்கள் கேட்ட கேள்விக்குரிய முழு விவரங்கள்:\n"
                f"• **அரசு மானிய கடன்**: இத்திட்டத்திற்கு 90% வரை சலுகைக் கடன் (வட்டி 8.0% p.a.) மற்றும் TN UYEGP / PMEGP மூலம் 25% - 35% வரை மூலதன மானியம் பெறலாம்.\n"
                f"• **அசல் தவணை சலுகை**: முதல் 6 மாதங்களுக்கு Moratorium சலுகை உள்ளதால் வட்டி மட்டும் செலுத்தினால் போதுமானது.\n"
                f"• **பதிவு வழிமுறை**: உத்யம் போர்ட்டலில் (udyamregistration.gov.in) இலவசமாக பதிவு செய்து மாவட்ட தொழில் மையம் (DIC Cuddalore) வழியாக விண்ணப்பிக்கலாம்.\n\n"
                f"💡 குறிப்பிட்ட இயந்திரங்கள், லைசென்ஸ்கள் அல்லது மூலப்பொருள் விலைகள் பற்றி மேலும் அறிய எந்த தொழிலை பற்றியும் தாராளமாக கேளுங்கள்!"
            )
        else:
            return (
                f"💼 **Actionable MSME Advisory for {village}, {taluk}:**\n\n"
                f"Regarding your query:\n"
                f"• **Financial Structuring**: Up to 90% concessional credit at 8.0% p.a. interest, with capital subsidies of 25% to 35% via TN UYEGP or PMEGP.\n"
                f"• **Moratorium Protection**: 6 months grace period on principal repayment to ensure initial cash flow stabilization.\n"
                f"• **Registration Pipeline**: Direct zero-fee registration on the Udyam portal routed through District Industries Centre (DIC) Cuddalore.\n\n"
                f"💡 Feel free to ask about specific machinery costs, supplier hubs, or licensing for ANY business idea!"
            )

def handle_ai_chat(req: ChatMessageRequest) -> dict:
    is_tamil = req.language.lower() in ["ta", "tamil"]

    system_prompt = f"""
You are the lead MSME Banking and Enterprise Setup Consultant for Cuddalore District, Tamil Nadu.
Current Location Context: Village: {req.village}, Taluk: {req.taluk}, Cuddalore District.
Promoter Capital Margin: INR {req.margin:,.0f}.

CRITICAL INSTRUCTION:
1. FOCUS STRICTLY ON THE USER'S QUESTION. If the user asks about two-wheelers, mechanics, electronics, grocery, or ANY other topic, answer THOROUGHLY FOR THAT EXACT TOPIC. DO NOT default to Food or Jackfruit unless the user explicitly asks about it!
2. Provide an ACTIONABLE, END-TO-END solution covering:
   - ⚙️ Machinery / Setup & Estimated Investment
   - 🏛️ Eligible Government Subsidy (PMEGP / UYEGP / PMFME / MUDRA)
   - 📋 Key Licenses & Registrations (Udyam, Trade, FSSAI/Drug if applicable)
   - 📈 Local Revenue & Customer Strategy
3. Language: {"Respond purely in professional, clear Tamil script (தமிழ்)." if is_tamil else "Respond in crisp, professional English with bullet points."}
4. Keep the total response structured, practical, and under 150 words.
"""
    user_prompt = f"User asks: {req.message}"

    if groq_client:
        reply = query_groq_chat(system_prompt, user_prompt)
        if reply and len(reply) > 40:
            return {"status": "success", "reply": reply}

    try:
        reply = query_ollama_chat(system_prompt, user_prompt)
        if reply and len(reply) > 40:
            return {"status": "success", "reply": reply}
    except Exception:
        pass

    smart_reply = get_end_to_end_fallback(req.message, req.taluk, req.village, is_tamil)
    return {"status": "success", "reply": smart_reply}