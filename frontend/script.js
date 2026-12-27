/* ==================== GLOBAL CONFIG & I18N ==================== */
const API_BASE = "http://127.0.0.1:8000";
let currentLang = "en";
let currentAnalysisData = null;

const translations = {
    en: {
        appTitle: "RuralBiz AI",
        appSubtitle: "Hyper-Local Rural Business Intelligence & Concessional Scheme Structuring",
        plannerTitle: "🎯 Enterprise Configurator",
        engineSubtitle: "MoSJE & TN State Channelizing Pipeline",
        lblTaluk: "Select Taluk (வட்டம்)",
        lblVillage: "Select Town / Village (கிராமம் / நகரம்)",
        lblMargin: "Available Promoter Margin Capital (INR)",
        marginHint: "10% Margin Rule: Project Cost = Margin / 0.10",
        lblCategory: "Target Business Category",
        btnAnalyze: "⚡ Analyze Business & Structure Loan",
        btnDpr: "📄 Download Bankable DPR (PDF)",
        aiNote: "Powered by MoSJE Amortization Engine & Census 2011 Data",
        cardMargin: "Promoter Margin (10%)",
        cardCost: "Total Project Cost",
        cardLoan: "Sanctionable Loan (90%)",
        cardEmi: "Estimated Monthly EMI",
        secRecom: "💡 Best Matched Businesses for Your Margin (பரிந்துரைக்கப்படும் தொழில்கள்)",
        recomEmpty: "Run analysis or change margin capital to see top matching enterprises.",
        lblScarcity: "Market Scarcity",
        lblSuccess: "Success Probability",
        secFin: "💰 Financial Structuring & Scheme Details",
        metaScheme: "Scheme Route",
        metaRate: "Interest Rate",
        metaTenure: "Tenure",
        metaMoratorium: "Moratorium Grace",
        metaEqi: "Quarterly EQI",
        metaRepay: "Total Repayment",
        metaInterest: "Total Interest Payable",
        matchedSchemesTitle: "🏛️ Linked Government Subsidies & Benefits",
        schemesEmpty: "Run analysis to view specific government subsidies.",
        secCensus: "📊 Village Census & Market Demand (Census 2011)",
        lblPop: "Census Population",
        lblHouse: "Village Households",
        lblReach: "Potential Reach",
        lblSpend: "Monthly Catchment Spend",
        secPrices: "🏷️ Local Market Benchmarks (cuddalore_market_products)",
        pricesEmpty: "Run analysis to load benchmark prices",
        secAi: "🤖 AI Strategic Advisory & Operational Blueprint",
        swotS: "💪 Strengths (பலங்கள்)",
        swotW: "⚠️ Weaknesses (பலவீனங்கள்)",
        swotO: "🚀 Opportunities (வாய்ப்புகள்)",
        swotT: "🛡️ Threats (சவால்கள்)",
        secSched: "📅 14-Quarter Repayment Schedule (Including Moratorium Grace Phase)",
        thQ: "Quarter",
        thOpen: "Opening Balance",
        thPrinc: "Principal",
        thInt: "Interest",
        thTot: "Installment",
        thClose: "Closing Balance",
        thStat: "Status",
        schedEmpty: "No schedule generated yet.",
        secHist: "📜 Recent Saved Simulations (Database)",
        chatTitle: "RuralBiz Assistant",
        chatStatus: "Online & Ready (Ollama)",
        chatWelcome: "Hello! Ask me about cashew processing, two-wheeler workshops, kirana stores, or your 90% MoSJE loan structuring for Cuddalore.",
        chatBtnText: "Ask AI Assistant",
        chatInputPlaceholder: "Type your question..."
    },
    ta: {
        appTitle: "ரூரல்பீஸ் AI (RuralBiz AI)",
        appSubtitle: "கடலூர் மாவட்ட கிராமப்புற தொழில் வழிகாட்டி & அரசு சலுகைக் கடன் அமைப்பு",
        plannerTitle: "🎯 தொழில் திட்ட உள்ளீடு",
        engineSubtitle: "MoSJE & தமிழ்நாடு அரசு திட்ட கட்டமைப்பு",
        lblTaluk: "வட்டம் தேர்வு செய்க (Taluk)",
        lblVillage: "கிராமம் / நகரம் தேர்வு செய்க (Village)",
        lblMargin: "தொழில்முனைவோர் சொந்த மூலதனம் (₹)",
        marginHint: "10% மூலதன விதி: மொத்த திட்ட மதிப்பு = சொந்த முதலீடு / 0.10",
        lblCategory: "தொழில் பிரிவு",
        btnAnalyze: "⚡ திட்டத்தை ஆய்வு செய்து கடன் பெறுக",
        btnDpr: "📄 வங்கி DPR அறிக்கை பதிவிறக்கு (PDF)",
        aiNote: "MoSJE கடன் கட்டமைப்பு & 2011 மக்கள் தொகை கணக்கெடுப்பு தரவு",
        cardMargin: "சொந்த முதலீடு (10%)",
        cardCost: "மொத்த திட்ட மதிப்பு",
        cardLoan: "அரசு சலுகைக் கடன் (90%)",
        cardEmi: "மாதாந்திர தவணை (EMI)",
        secRecom: "💡 சிறந்த பரிந்துரைக்கப்படும் தொழில்கள் (Best Matched Businesses)",
        recomEmpty: "பரிந்துரைக்கப்படும் தொழில்களைக் காண ஆய்வை இயக்கவும்.",
        lblScarcity: "சந்தைத் தட்டுப்பாடு",
        lblSuccess: "வெற்றி வாய்ப்பு %",
        secFin: "💰 கடன் கட்டமைப்பு & திட்ட விவரங்கள்",
        metaScheme: "பொருந்தும் திட்டம்",
        metaRate: "வட்டி விகிதம்",
        metaTenure: "தவணை காலம்",
        metaMoratorium: "தவணை சலுகை காலம்",
        metaEqi: "காலாண்டு தவணை (EQI)",
        metaRepay: "மொத்த திருப்பிச் செலுத்துதல்",
        metaInterest: "மொத்த வட்டித் தொகை",
        matchedSchemesTitle: "🏛️ பொருந்தும் அரசு மானியங்கள் & சலுகைகள்",
        schemesEmpty: "அரசு மானிய விபரங்களைக் காண ஆய்வை இயக்கவும்.",
        secCensus: "📊 கிராம மக்கள் தொகை & நுகர்வுத் தேவை (2011 கணக்கெடுப்பு)",
        lblPop: "கிராம மக்கள் தொகை",
        lblHouse: "மொத்த குடும்பங்கள்",
        lblReach: "சாத்தியமான நுகர்வோர்",
        lblSpend: "மாத நுகர்வு மதிப்பீடு",
        secPrices: "🏷️ உள்ளூர் சந்தை விலை நிலவரம் (கடலூர் பகுதிகள்)",
        pricesEmpty: "விலை நிலவரத்தை ஏற்ற ஆய்வை இயக்கவும்",
        secAi: "🤖 AI தொழில் ஆலோசனை & வழிகாட்டுதல்",
        swotS: "💪 பலங்கள் (Strengths)",
        swotW: "⚠️ பலவீனங்கள் (Weaknesses)",
        swotO: "🚀 வாய்ப்புகள் (Opportunities)",
        swotT: "🛡️ சவால்கள் (Threats)",
        secSched: "📅 14-காலாண்டு கடன் திருப்பிச் செலுத்தும் அட்டவணை (சலுகைக் காலம் உட்பட)",
        thQ: "காலாண்டு",
        thOpen: "தொடக்க இருப்பு",
        thPrinc: "அசல் தொகை",
        thInt: "வட்டித் தொகை",
        thTot: "மொத்த தவணை",
        thClose: "முடிவு இருப்பு",
        thStat: "நிலை",
        schedEmpty: "அட்டவணை இன்னும் உருவாக்கப்படவில்லை.",
        secHist: "📜 சமீபத்திய சேமிக்கப்பட்ட திட்டங்கள் (Database)",
        chatTitle: "ரூரல்பீஸ் உதவியாளர்",
        chatStatus: "இணைப்பில் உள்ளது (Ollama)",
        chatWelcome: "வணக்கம்! பண்ருட்டி முந்திரி, இருசக்கர வாகன சர்வீஸ் மையம், மளிகை அல்லது 90% சலுகைக் கடன் பற்றி கேளுங்கள்.",
        chatBtnText: "AI உதவியாளரிடம் கேளுங்கள்",
        chatInputPlaceholder: "உங்கள் கேள்வியை தட்டச்சு செய்யவும்..."
    }
};

function setText(id, text) {
    const el = document.getElementById(id);
    if (el) el.innerText = text;
}

// Live typing calculator for margin input
function handleMarginInputLive() {
    const marginInput = document.getElementById("margin-input");
    const liveCostBadge = document.getElementById("margin-live-cost");
    if (!marginInput) return;

    let margin = parseFloat(marginInput.value);
    if (isNaN(margin) || margin <= 0) {
        margin = 0;
    }

    const projectCost = margin > 0 ? margin / 0.10 : 0;
    const loanAmount = projectCost * 0.90;

    const r = 0.08 / 12;
    const n = 42;
    let approxEmi = 0;
    if (loanAmount > 0) {
        approxEmi = (loanAmount * r * Math.pow(1 + r, n)) / (Math.pow(1 + r, n) - 1);
    }

    setText("card-margin", `₹${Math.round(margin).toLocaleString("en-IN")}`);
    setText("card-cost", `₹${Math.round(projectCost).toLocaleString("en-IN")}`);
    setText("card-loan", `₹${Math.round(loanAmount).toLocaleString("en-IN")}`);
    setText("card-emi", `₹${Math.round(approxEmi).toLocaleString("en-IN")}`);

    if (liveCostBadge) {
        liveCostBadge.innerText = `Cost: ₹${Math.round(projectCost).toLocaleString("en-IN")}`;
    }
}

function renderSwot(swotData, lang) {
    const sEl = document.getElementById("swot-s");
    const wEl = document.getElementById("swot-w");
    const oEl = document.getElementById("swot-o");
    const tEl = document.getElementById("swot-t");
    if (!sEl || !wEl || !oEl || !tEl) return;

    const village = document.getElementById("town-select")?.value || "Village";
    const taluk = document.getElementById("taluk-select")?.value || "Taluk";
    const category = document.getElementById("category-select")?.value || "Agro";
    const isService = category.toLowerCase().includes("two-wheeler") || category.toLowerCase().includes("service");
    const isKirana = category.toLowerCase().includes("grocery") || category.toLowerCase().includes("kirana");

    if (lang === "ta") {
        if (isService) {
            sEl.innerHTML = `<li>${village} பகுதியில் உள்ள இருசக்கர வாகனங்களுக்கு உடனடி பழுதுநீக்கும் சேவை வசதி.</li><li>குறைந்த கடை வாடகை மற்றும் கிராம வாரியான பிக்கப்/டிராப் வாய்ப்பு.</li><li>வழக்கமான பயணிகளிடம் உடனடி நுகர்வோர் நம்பிக்கை மற்றும் மறுமுறை வருகை.</li>`;
            wEl.innerHTML = `<li>உதிரிபாகங்கள் (Spare Parts) வாங்க ${taluk} நகரை சார்ந்திருக்க வேண்டிய நிலை.</li><li>தொடக்க கால டூல்ஸ் மற்றும் வாஷிங் மெஷினரி வாங்குவதற்கான மூலதன ஒதுக்கீடு.</li><li>அறுவடைக்கு முந்தைய காலங்களில் வாடிக்கையாளர் கடன் பாக்கி சுழற்சி.</li>`;
            oEl.innerHTML = `<li>MUDRA / TN UYEGP மூலம் 25% மூலதன மானியம் மற்றும் உதிரிபாக விற்பனை விரிவாக்கம்.</li><li>விவசாய காலங்களில் பவர் ஸ்ப்ரேயர் மற்றும் சிறு மோட்டார் சர்வீஸ் இணைப்பு.</li><li>வாட்ஸ்அப் மூலமாக சர்வீஸ் முடித்த வாகன டெலிவரி அறிவிப்புகள்.</li>`;
            tEl.innerHTML = `<li>உள்ளூர் அங்கீகரிக்கப்படாத மெக்கானிக்குகளின் குறைந்த கட்டண போட்டி.</li><li>பருவமழை காலங்களில் சேற்றுப் பாதைகளால் வழக்கமான பைக் சர்வீஸ் எண்ணிக்கை குறைதல்.</li><li>என்ஜின் ஆயில் மற்றும் டயர் மொத்த விலைகளில் ஏற்படும் மாற்றங்கள்.</li>`;
        } else if (isKirana) {
            sEl.innerHTML = `<li>${village} கிராமத்தில் உள்ள குடும்பங்களின் தினசரி மளிகைத் தேவைகளுக்கான நேரடி சந்தை.</li><li>அத்தியாவசியப் பொருட்கள் என்பதால் நிலையான தினசரி பணப்புழக்கம்.</li><li>முதியோர்கள் மற்றும் குடும்பங்களுக்கு உடனடி வீட்டு விநியோக நன்மை.</li>`;
            wEl.innerHTML = `<li>தொடக்க 45 நாட்களுக்கான மளிகை சரக்கு இருப்பு வைக்க சுழற்சி நிதி தேவை.</li><li>அழுகக்கூடிய பொருட்களுக்கான குளிரூட்டும் வசதி இல்லாமை.</li><li>உள்ளூர் வாரக்கடன் வழக்கம் லாப வரம்பை பாதிக்கும் வாய்ப்பு.</li>`;
            oEl.innerHTML = `<li>${taluk} ஒழுங்குமுறை சந்தையுடன் நேரடி மொத்த கொள்முதல் இணைப்பு.</li><li>TN UYEGP திட்டங்கள் மூலம் அரசு மானியத்துடன் கூடிய விரிவாக்கம்.</li><li>மொபைல் ரீசார்ஜ் மற்றும் மைக்ரோ ஏடிஎம் சேவைகளை கடையிலேயே வழங்குதல்.</li>`;
            tEl.innerHTML = `<li>அருகிலுள்ள வாரச்சந்தை வியாபாரிகளின் தள்ளுபடி விலை போட்டி.</li><li>பருப்பு மற்றும் சமையல் எண்ணெய் மொத்த விலைகளில் ஏற்படும் உயர்வு.</li><li>விவசாய விளைச்சல் குறையும் காலங்களில் நுகர்வு சுருக்கம்.</li>`;
        } else {
            sEl.innerHTML = `<li>${village} பகுதியில் நேரடி விவசாய விளைபொருட்கள் மற்றும் உழைப்பாளர்களின் பலம்.</li><li>${taluk} முந்திரி மற்றும் பலாப்பழ மண்டிகளுடன் நேரடி போக்குவரத்து இணைப்பு.</li><li>குறைந்த கடை வாடகை மற்றும் உள்ளூர் மூலப்பொருள் கொள்முதல் வசதி.</li>`;
            wEl.innerHTML = `<li>தொடக்க முதல் 60 நாட்களுக்கு அறுவடை சுழற்சியை சமாளிக்க நடைமுறை மூலதன பாதுகாப்பு தேவை.</li><li>${taluk} சந்தை மொத்த விலை ஏற்ற இறக்கங்களை சார்ந்திருக்க வேண்டிய நிலை.</li><li>குளிரூட்டும் உலர் சேமிப்பு கிடங்கு இல்லாத பட்சத்தில் சேதாரம் ஏற்பட வாய்ப்பு.</li>`;
            oEl.innerHTML = `<li>PMFME திட்டத்தின் கீழ் 35% வரை அரசு மூலதன மானியம் பெரும் வசதி.</li><li>மதிப்புக்கூட்டப்பட்ட பலா சிப்ஸ், முந்திரி பாக்கெட்கள் தயாரித்து நேரடி விற்பனை.</li><li>மாவட்ட நெடுஞ்சாலை கடைகளுக்கு பிராண்டட் பாக்கெட்கள் சப்ளை செய்தல்.</li>`;
            tEl.innerHTML = `<li>விவசாய அறுவடை பருவ நிலைகளை சார்ந்த பணப்புழக்க சுழற்சி.</li><li>ஒழுங்கமைக்கப்படாத இடைத்தரகர்களின் விலை ஆதிக்கம்.</li><li>கோடைக்காலத்தில் குளிரூட்டல் இல்லாத சேமிப்பினால் ஏற்படும் தரம் குறைவு.</li>`;
        }
    } else {
        if (swotData && swotData.strengths && swotData.strengths.length > 0) {
            sEl.innerHTML = swotData.strengths.map(i => `<li>${i}</li>`).join("");
            wEl.innerHTML = swotData.weaknesses.map(i => `<li>${i}</li>`).join("");
            oEl.innerHTML = swotData.opportunities.map(i => `<li>${i}</li>`).join("");
            tEl.innerHTML = swotData.threats.map(i => `<li>${i}</li>`).join("");
        } else {
            if (isService) {
                sEl.innerHTML = `<li>Direct demand for two-wheeler servicing across households in ${village}.</li><li>Low shop rental overhead with door-step vehicle pickup advantage.</li><li>High consumer trust and recurring maintenance visits.</li>`;
                wEl.innerHTML = `<li>Inventory sourcing of genuine spare parts reliant on ${taluk} town.</li><li>Initial capital allocation needed for diagnostic tools and pressure wash machinery.</li><li>Short-term customer credit requests during off-seasons.</li>`;
                oEl.innerHTML = `<li>Government credit routing via MUDRA / TN UYEGP with up to 25% subsidy.</li><li>Expansion into seasonal agro-machinery and sprayer repairs.</li><li>WhatsApp reminder system for periodic oil changes and service alerts.</li>`;
                tEl.innerHTML = `<li>Informal village mechanics operating with zero overheads.</li><li>Monsoon mobility slow-downs temporarily reducing daily service visits.</li><li>Procurement price inflation on engine lubricants and parts.</li>`;
            } else {
                sEl.innerHTML = `<li>Direct catchment demand and proximity to ${village} rural hamlets.</li><li>Logistic connectivity to ${taluk} commercial trading shandies.</li><li>Low fixed infrastructure costs.</li>`;
                wEl.innerHTML = `<li>Working capital buffer needed during the initial 60 operational days.</li><li>Reliance on regional wholesale price changes from ${taluk}.</li><li>Customer credit lines customary during sowing seasons.</li>`;
                oEl.innerHTML = `<li>Subsidies linked via TN UYEGP (25%) / PMFME (35%).</li><li>WhatsApp broadcast packaging & delivery to households.</li><li>Tie-ups with district shandies and retail stores.</li>`;
                tEl.innerHTML = `<li>Agricultural harvest dependency on localized cash flows.</li><li>Unorganized micro-retail price undercutting.</li><li>Perishable inventory losses without cold chain storage.</li>`;
            }
        }
    }
}

function setLanguage(lang) {
    currentLang = lang;
    const t = translations[lang] || translations["en"];

    setText("i18n-app-title", t.appTitle);
    setText("i18n-app-subtitle", t.appSubtitle);
    setText("i18n-planner-title", t.plannerTitle);
    setText("i18n-engine-subtitle", t.engineSubtitle);
    setText("i18n-lbl-taluk", t.lblTaluk);
    setText("i18n-lbl-village", t.lblVillage);
    setText("i18n-lbl-margin", t.lblMargin);
    setText("i18n-margin-hint", t.marginHint);
    setText("i18n-lbl-category", t.lblCategory);
    setText("i18n-btn-analyze", t.btnAnalyze);
    setText("i18n-btn-dpr", t.btnDpr);
    setText("i18n-ai-note", t.aiNote);

    setText("i18n-card-margin", t.cardMargin);
    setText("i18n-card-cost", t.cardCost);
    setText("i18n-card-loan", t.cardLoan);
    setText("i18n-card-emi", t.cardEmi);
    setText("i18n-sec-recom", t.secRecom);
    setText("i18n-lbl-scarcity", t.lblScarcity);
    setText("i18n-lbl-success", t.lblSuccess);

    setText("i18n-sec-fin", t.secFin);
    setText("i18n-meta-lbl-scheme", t.metaScheme);
    setText("i18n-meta-lbl-rate", t.metaRate);
    setText("i18n-meta-lbl-tenure", t.metaTenure);
    setText("i18n-meta-lbl-moratorium", t.metaMoratorium);
    setText("i18n-meta-lbl-eqi", t.metaEqi);
    setText("i18n-meta-lbl-repay", t.metaRepay);
    setText("i18n-meta-lbl-interest", t.metaInterest);
    setText("i18n-matched-schemes-title", t.matchedSchemesTitle);
    setText("i18n-schemes-empty", t.schemesEmpty);

    setText("i18n-sec-census", t.secCensus);
    setText("i18n-lbl-pop", t.lblPop);
    setText("i18n-lbl-house", t.lblHouse);
    setText("i18n-lbl-reach", t.lblReach);
    setText("i18n-lbl-spend", t.lblSpend);

    setText("i18n-sec-prices", t.secPrices);
    setText("i18n-prices-empty", t.pricesEmpty);
    setText("i18n-sec-ai", t.secAi);

    setText("i18n-swot-s", t.swotS);
    setText("i18n-swot-w", t.swotW);
    setText("i18n-swot-o", t.swotO);
    setText("i18n-swot-t", t.swotT);

    setText("i18n-sec-sched", t.secSched);
    setText("i18n-th-q", t.thQ);
    setText("i18n-th-open", t.thOpen);
    setText("i18n-th-princ", t.thPrinc);
    setText("i18n-th-int", t.thInt);
    setText("i18n-th-tot", t.thTot);
    setText("i18n-th-close", t.thClose);
    setText("i18n-th-stat", t.thStat);
    setText("i18n-sched-empty", t.schedEmpty);

    setText("i18n-sec-hist", t.secHist);
    setText("i18n-chat-title", t.chatTitle);
    setText("i18n-chat-status", t.chatStatus);
    setText("i18n-chat-welcome", t.chatWelcome);
    setText("i18n-chat-btn-text", t.chatBtnText);

    const chatInput = document.getElementById("chat-input");
    if (chatInput) chatInput.placeholder = t.chatInputPlaceholder;

    const btnEn = document.getElementById("lang-en");
    const btnTa = document.getElementById("lang-ta");
    if (lang === "ta") {
        btnTa?.classList.add("bg-emerald-600", "text-white");
        btnTa?.classList.remove("text-emerald-300");
        btnEn?.classList.remove("bg-emerald-600", "text-white");
        btnEn?.classList.add("text-emerald-300");
    } else {
        btnEn?.classList.add("bg-emerald-600", "text-white");
        btnEn?.classList.remove("text-emerald-300");
        btnTa?.classList.remove("bg-emerald-600", "text-white");
        btnTa?.classList.add("text-emerald-300");
    }

    renderSwot(currentAnalysisData?.swot, lang);
}

function toggleChatbot(forceState) {
    const chatWindow = document.getElementById("chat-window");
    const chatInput = document.getElementById("chat-input");
    if (!chatWindow) return;

    if (forceState === false) {
        chatWindow.style.display = "none";
        return;
    }

    if (chatWindow.style.display === "none" || chatWindow.style.display === "") {
        chatWindow.style.display = "flex";
        if (chatInput) setTimeout(() => chatInput.focus(), 80);
    } else {
        chatWindow.style.display = "none";
    }
}

function applySuggestion(queryText) {
    const chatInput = document.getElementById("chat-input");
    if (chatInput) {
        chatInput.value = queryText;
        sendChatMessage();
    }
}

async function sendChatMessage() {
    const chatInput = document.getElementById("chat-input");
    const messagesArea = document.getElementById("chat-messages");
    if (!chatInput || !messagesArea) return;

    const msg = chatInput.value.trim();
    if (!msg) return;

    messagesArea.innerHTML += `
        <div class="flex justify-end gap-2">
            <div class="bg-emerald-600 text-white p-3 rounded-2xl rounded-tr-none shadow-sm leading-relaxed max-w-[80%]">
                ${msg}
            </div>
        </div>
    `;
    chatInput.value = "";
    messagesArea.scrollTop = messagesArea.scrollHeight;

    const typingId = "typing-" + Date.now();
    messagesArea.innerHTML += `
        <div id="${typingId}" class="flex gap-2">
            <div class="w-6 h-6 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs shrink-0 font-bold">🤖</div>
            <div class="bg-emerald-50 text-emerald-800 p-2.5 rounded-2xl rounded-tl-none border border-emerald-200 text-xs italic animate-pulse">
                ${currentLang === 'ta' ? 'பதிலளிக்கிறது...' : 'Thinking...'}
            </div>
        </div>
    `;
    messagesArea.scrollTop = messagesArea.scrollHeight;

    const taluk = document.getElementById("taluk-select")?.value || "Panruti";
    const village = document.getElementById("town-select")?.value || taluk;
    const margin = parseFloat(document.getElementById("margin-input")?.value) || 100000;
    const category = document.getElementById("category-select")?.value || "Food";

    try {
        const resp = await fetch(`${API_BASE}/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                message: msg,
                taluk: taluk,
                village: village,
                category: category,
                margin: margin,
                language: currentLang
            })
        });

        const data = await resp.json();
        document.getElementById(typingId)?.remove();

        const reply = data.reply || (currentLang === 'ta' ? "தகவல் பெற முடியவில்லை." : "Unable to get response.");

        messagesArea.innerHTML += `
            <div class="flex gap-2">
                <div class="w-6 h-6 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs shrink-0 font-bold">🤖</div>
                <div class="bg-emerald-50/80 text-slate-800 p-3 rounded-2xl rounded-tl-none border border-emerald-200/70 shadow-sm leading-relaxed whitespace-pre-line max-w-[85%]">
                    ${reply}
                </div>
            </div>
        `;
    } catch (err) {
        document.getElementById(typingId)?.remove();
        messagesArea.innerHTML += `
            <div class="flex gap-2">
                <div class="w-6 h-6 rounded-lg bg-rose-100 text-rose-700 flex items-center justify-center text-xs shrink-0 font-bold">⚠️</div>
                <div class="bg-rose-50 text-rose-700 p-3 rounded-2xl rounded-tl-none border border-rose-200 text-xs">
                    ${currentLang === 'ta' ? 'சர்வர் இணைப்பு தோல்வியடைந்தது.' : 'Failed to reach AI chat server.'}
                </div>
            </div>
        `;
    }
    messagesArea.scrollTop = messagesArea.scrollHeight;
}

async function loadVillages(taluk) {
    const townSelect = document.getElementById("town-select");
    if (!townSelect) return;
    try {
        const resp = await fetch(`${API_BASE}/villages/${encodeURIComponent(taluk)}`);
        const data = await resp.json();
        townSelect.innerHTML = "";
        if (data.villages && data.villages.length > 0) {
            data.villages.forEach(v => {
                const opt = document.createElement("option");
                opt.value = v;
                opt.innerText = v;
                townSelect.appendChild(opt);
            });
        } else {
            const opt = document.createElement("option");
            opt.value = taluk;
            opt.innerText = taluk;
            townSelect.appendChild(opt);
        }
    } catch (e) {
        console.error("Failed to load villages:", e);
    }
}

async function loadHistory() {
    const listEl = document.getElementById("history-list");
    if (!listEl) return;

    try {
        const resp = await fetch(`${API_BASE}/history`);
        const data = await resp.json();

        if (data && data.history && data.history.length > 0) {
            listEl.innerHTML = "";
            data.history.forEach(h => {
                const villageName = h.village || "Town Area";
                const talukName = h.taluk || "Cuddalore";
                const categoryName = h.category || "MSME Project";
                const outlayAmt = Number(h.total_outlay || 1000000).toLocaleString("en-IN");
                const marginAmt = Number(h.margin || 100000).toLocaleString("en-IN");

                listEl.innerHTML += `
                    <div class="p-3 bg-emerald-50/50 hover:bg-emerald-50/80 rounded-2xl border border-emerald-200/70 flex justify-between items-center text-xs transition-all shadow-xs">
                        <div class="space-y-0.5">
                            <b class="text-emerald-950 font-bold block">${villageName}, ${talukName}</b>
                            <span class="text-slate-500 block text-[11px] truncate max-w-[280px]">${categoryName}</span>
                            <span class="text-[10px] text-emerald-700 font-medium">Margin: ₹${marginAmt}</span>
                        </div>
                        <div class="text-right">
                            <span class="text-[10px] text-slate-400 uppercase font-bold block">Outlay</span>
                            <span class="text-emerald-900 font-extrabold text-xs">₹${outlayAmt}</span>
                        </div>
                    </div>
                `;
            });
        } else {
            listEl.innerHTML = `<p class="text-slate-400 italic text-center p-3">No saved simulations yet. Click "Analyze Business" to create one.</p>`;
        }
    } catch (err) {
        console.error("History fetch error:", err);
        listEl.innerHTML = `<p class="text-rose-400 text-center p-2">Failed to load simulation history.</p>`;
    }
}

async function triggerAnalysis() {
    const taluk = document.getElementById("taluk-select").value;
    const village = document.getElementById("town-select").value;
    const margin = parseFloat(document.getElementById("margin-input").value) || 100000;
    const category = document.getElementById("category-select").value;

    const analyzeBtn = document.getElementById("analyze-btn");
    const originalText = analyzeBtn.innerHTML;
    analyzeBtn.disabled = true;
    analyzeBtn.innerHTML = `<span>⏳ ${currentLang === 'ta' ? 'ஆய்வு நடக்கிறது...' : 'Analyzing with AI...'}</span>`;

    try {
        const resp = await fetch(`${API_BASE}/analyze`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                taluk: taluk,
                village: village,
                margin: margin,
                category: category,
                language: currentLang
            })
        });

        const data = await resp.json();
        currentAnalysisData = data;

        // 1. Stat Cards
        setText("card-margin", `₹${data.margin.toLocaleString("en-IN")}`);
        setText("card-cost", `₹${data.cost.toLocaleString("en-IN")}`);
        setText("card-loan", `₹${data.loan.toLocaleString("en-IN")}`);
        setText("card-emi", `₹${data.monthly_emi.toLocaleString("en-IN")}`);

        // 2. Light Green Opportunity Matrix (Left Sidebar)
        const displayCat = category.split('&')[0].split('(')[0].trim();
        setText("opp-title", `${displayCat} in ${village}`);

        let successPct = 85;
        if (data.viability && data.viability.success_percentage) {
            successPct = Number(data.viability.success_percentage);
        }

        const demandScore = Math.min(Math.max(successPct - 2, 60), 96);
        const compScore = Math.max(100 - successPct - 8, 18);
        const popScore = 80;
        const accScore = 75;
        const overallScore = Math.round((demandScore * 0.4) + ((100 - compScore) * 0.3) + (popScore * 0.15) + (accScore * 0.15));

        setText("opp-score", overallScore);
        const circlePath = document.getElementById("opp-circle-path");
        if (circlePath) {
            circlePath.setAttribute("stroke-dasharray", `${overallScore}, 100`);
        }

        setText("metric-demand-val", demandScore);
        setText("metric-comp-val", compScore);
        setText("metric-pop-val", popScore);
        setText("metric-acc-val", accScore);

        const barD = document.getElementById("bar-demand");
        const barC = document.getElementById("bar-comp");
        const barP = document.getElementById("bar-pop");
        const barA = document.getElementById("bar-acc");

        if (barD) barD.style.width = `${demandScore}%`;
        if (barC) barC.style.width = `${compScore}%`;
        if (barP) barP.style.width = `${popScore}%`;
        if (barA) barA.style.width = `${accScore}%`;

        // 3. Render Top Recommended Businesses matching Category & Village
        const recContainer = document.getElementById("recommendations-container");
        if (recContainer && data.recommended_businesses && data.recommended_businesses.length > 0) {
            recContainer.innerHTML = "";
            data.recommended_businesses.forEach(b => {
                recContainer.innerHTML += `
                    <div class="p-3.5 bg-emerald-50/40 hover:bg-emerald-50/80 rounded-2xl border border-emerald-200/80 flex flex-col justify-between space-y-2 transition-all shadow-xs">
                        <div>
                            <div class="flex justify-between items-start">
                                <b class="text-emerald-950 text-xs font-bold leading-tight">${b.business_name}</b>
                                <span class="bg-emerald-600 text-white text-[10px] font-black px-2 py-0.5 rounded-full shadow-xs shrink-0">${b.match_score}% Match</span>
                            </div>
                            <span class="text-[11px] text-emerald-800 font-extrabold mt-1 block">${b.estimated_starting_investment}</span>
                            <p class="text-[11px] text-slate-600 mt-1 leading-snug">${b.why_recommended}</p>
                        </div>
                        <div class="pt-2 border-t border-emerald-100/80 text-[10px] text-slate-500 space-y-0.5">
                            <div><b class="text-emerald-900">Loc:</b> ${(b.best_place_types || []).slice(0, 2).join(", ")}</div>
                            <div><b class="text-emerald-900">Reach:</b> ${(b.target_customers || []).slice(0, 2).join(", ")}</div>
                        </div>
                    </div>
                `;
            });
        }

        // 4. Viability & Scarcity Index
        if (data.viability) {
            setText("val-scarcity", data.viability.scarcity_level || "High (82% Gap)");
            setText("val-success", data.viability.success_rate || "88%");
            setText("viability-reason", data.viability.viability_reason || "Direct local catchment demand identified.");
        }

        // 5. Financial Scheme Metadata
        setText("meta-scheme", data.scheme_name || "-");
        setText("meta-rate", data.interest_rate || "8.0% p.a.");
        setText("meta-tenure", data.tenure || "3.5 Years");
        setText("meta-moratorium", data.moratorium || "6 Months");
        setText("meta-eqi", `₹${(data.quarterly_emi || 0).toLocaleString("en-IN")}`);
        setText("meta-repay", `₹${(data.total_repayment || 0).toLocaleString("en-IN")}`);
        setText("meta-interest", `₹${(data.total_interest || 0).toLocaleString("en-IN")}`);

        // 6. Matched Subsidies
        const schemesContainer = document.getElementById("matched-schemes-container");
        if (schemesContainer) {
            schemesContainer.innerHTML = "";
            const matchedList = data.matched_schemes || data.schemes || [];
            if (matchedList.length > 0) {
                matchedList.forEach(s => {
                    const name = s.scheme_name || s.scheme || s.name || "Government Scheme";
                    const pct = s.subsidy_percentage || s.subsidy_percent || s.subsidy || "25% - 35%";
                    const desc = s.details || s.description || s.desc || "Credit-linked capital subsidy for enterprise setup.";
                    
                    schemesContainer.innerHTML += `
                        <div class="bg-white/90 p-2.5 rounded-xl border border-emerald-200/80 shadow-xs mb-2">
                            <b class="text-emerald-950 block text-xs font-bold">${name} (${pct})</b>
                            <span class="text-slate-600 block text-[11px] mt-0.5">${desc}</span>
                        </div>
                    `;
                });
            } else {
                schemesContainer.innerHTML = `
                    <div class="bg-white/90 p-2.5 rounded-xl border border-emerald-200/80 shadow-xs">
                        <b class="text-emerald-950 block text-xs font-bold">PMFME / TN UYEGP Route (35% Subsidy)</b>
                        <span class="text-slate-600 block text-[11px] mt-0.5">Direct institutional credit-linked capital subsidy via Subsidy Reserve Fund.</span>
                    </div>
                `;
            }
        }

        // 7. Census Data
        if (data.census) {
            setText("census-pop", data.census.population);
            setText("census-house", data.census.households);
            setText("census-reach", data.census.potential_reach);
            setText("census-spend", data.census.monthly_spend);
        }

        // 8. Market Benchmarks
        const pricesContainer = document.getElementById("market-prices-list");
        if (pricesContainer) {
            pricesContainer.innerHTML = "";
            const priceList = data.prices || [];
            if (priceList.length > 0) {
                priceList.forEach(p => {
                    const prodName = p.product || p.commodity || p.name || "Benchmark Item";
                    const priceVal = p.market_price ?? p.price ?? p.modal_price ?? "N/A";
                    const unitVal = p.unit || "unit";
                    
                    pricesContainer.innerHTML += `
                        <div class="bg-slate-50 p-2.5 rounded-xl border border-slate-100 text-center shadow-xs">
                            <span class="text-[10px] text-slate-500 block truncate font-medium">${prodName}</span>
                            <b class="text-emerald-900 block text-xs mt-0.5 font-bold">₹${priceVal}</b>
                            <span class="text-[9px] text-slate-400 block">${unitVal}</span>
                        </div>
                    `;
                });
            } else {
                pricesContainer.innerHTML = `<div class="p-3 bg-slate-50 rounded-2xl border border-slate-100 text-slate-400 col-span-4 text-center">Benchmark prices loaded.</div>`;
            }
        }

        // 9. AI Strategic Advisory
        const advBox = document.getElementById("ai-advisory");
        if (advBox) advBox.innerText = data.analysis || "Advisory generated.";

        // 10. SWOT Analysis
        renderSwot(data.swot, currentLang);

        // 11. 14-Quarter Repayment Schedule Table
        const tbody = document.getElementById("schedule-tbody");
        if (tbody) {
            tbody.innerHTML = "";
            const schedList = data.schedule || data.quarterly_schedule || [];
            if (schedList.length > 0) {
                schedList.forEach(row => {
                    let qRaw = String(row.quarter || row.q || "1").replace(/^Q+/i, "");
                    const qNo = `Q${qRaw}`;

                    const openBal = (row.opening_balance ?? row.open ?? 0).toLocaleString("en-IN");
                    let princVal = row.principal_payment ?? row.principal ?? 0;
                    let intVal = row.interest_payment ?? row.interest ?? 0;
                    let totInst = row.total_installment ?? row.installment ?? row.eqi ?? 0;
                    
                    const statusText = row.status || (princVal === 0 ? "Moratorium Active" : "Active Repayment");
                    const isMora = statusText.includes("Moratorium") || (princVal === 0 && intVal === totInst);

                    if (!isMora && princVal === 0 && totInst > intVal) {
                        princVal = totInst - intVal;
                    }

                    const closeBal = (row.closing_balance ?? row.closing ?? 0).toLocaleString("en-IN");

                    tbody.innerHTML += `
                        <tr class="${isMora ? 'bg-amber-50/70 font-semibold text-amber-900' : 'hover:bg-emerald-50/40 text-slate-700'} border-b border-emerald-100 text-xs transition">
                            <td class="p-3 font-bold">${qNo}</td>
                            <td class="p-3">₹${openBal}</td>
                            <td class="p-3 font-semibold text-emerald-800">₹${princVal.toLocaleString("en-IN")}</td>
                            <td class="p-3 text-rose-700">₹${intVal.toLocaleString("en-IN")}</td>
                            <td class="p-3 font-bold text-emerald-950">₹${totInst.toLocaleString("en-IN")}</td>
                            <td class="p-3">₹${closeBal}</td>
                            <td class="p-3 text-[11px] font-medium">${statusText}</td>
                        </tr>
                    `;
                });
            } else {
                tbody.innerHTML = `<tr><td colspan="7" class="p-4 text-center text-slate-400">No schedule generated.</td></tr>`;
            }
        }

        // 12. Refresh History with delay
        setTimeout(() => {
            loadHistory();
        }, 300);

    } catch (err) {
        console.error("Analysis Error:", err);
        alert(currentLang === 'ta' ? 'ஆய்வு செய்வதில் சிக்கல் ஏற்பட்டது.' : 'Analysis failed. Make sure backend is running on port 8000.');
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.innerHTML = originalText;
    }
}

async function downloadDprPdf() {
    const taluk = document.getElementById("taluk-select").value;
    const village = document.getElementById("town-select").value;
    const margin = parseFloat(document.getElementById("margin-input").value) || 100000;
    const category = document.getElementById("category-select").value;

    const dprBtn = document.getElementById("dpr-btn");
    const originalText = dprBtn.innerHTML;
    dprBtn.disabled = true;
    dprBtn.innerHTML = `<span>⏳ ${currentLang === 'ta' ? 'DPR தயாராகிறது...' : 'Generating DPR...'}</span>`;

    try {
        const resp = await fetch(`${API_BASE}/dpr/download`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                taluk: taluk,
                village: village,
                margin: margin,
                category: category,
                language: currentLang
            })
        });

        if (!resp.ok) throw new Error("DPR Generation Failed");

        const blob = await resp.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `DPR_${taluk}_${village}.pdf`;
        document.body.appendChild(a);
        a.click();
        a.remove();
        window.URL.revokeObjectURL(url);
    } catch (e) {
        console.error("PDF DPR download failed:", e);
        alert(currentLang === 'ta' ? 'DPR பதிவிறக்கம் தோல்வியடைந்தது.' : 'Failed to generate DPR PDF.');
    } finally {
        dprBtn.disabled = false;
        dprBtn.innerHTML = originalText;
    }
}

/* ==================== EVENT LISTENERS ==================== */
document.addEventListener("DOMContentLoaded", () => {
    const talukSelect = document.getElementById("taluk-select");
    const townSelect = document.getElementById("town-select");
    const categorySelect = document.getElementById("category-select");
    const marginInput = document.getElementById("margin-input");
    const analyzeBtn = document.getElementById("analyze-btn");
    const dprBtn = document.getElementById("dpr-btn");
    const refreshHistoryBtn = document.getElementById("refresh-history");
    const langEnBtn = document.getElementById("lang-en");
    const langTaBtn = document.getElementById("lang-ta");
    const chatInput = document.getElementById("chat-input");

    if (talukSelect) {
        talukSelect.addEventListener("change", async (e) => {
            await loadVillages(e.target.value);
            triggerAnalysis();
        });
        loadVillages(talukSelect.value);
    }

    if (townSelect) {
        townSelect.addEventListener("change", () => {
            triggerAnalysis();
        });
    }

    if (categorySelect) {
        categorySelect.addEventListener("change", () => {
            triggerAnalysis();
        });
    }

    if (marginInput) {
        marginInput.addEventListener("input", handleMarginInputLive);
    }

    if (analyzeBtn) analyzeBtn.addEventListener("click", triggerAnalysis);
    if (dprBtn) dprBtn.addEventListener("click", downloadDprPdf);
    if (refreshHistoryBtn) refreshHistoryBtn.addEventListener("click", loadHistory);

    if (langEnBtn) langEnBtn.addEventListener("click", () => setLanguage("en"));
    if (langTaBtn) langTaBtn.addEventListener("click", () => setLanguage("ta"));

    if (chatInput) {
        chatInput.addEventListener("keydown", (e) => {
            if (e.key === "Enter") {
                e.preventDefault();
                sendChatMessage();
            }
        });
    }

    handleMarginInputLive();
    loadHistory();
    setLanguage("en");
});