"""
GemmaFarm - Agricultural Advisory Assistant for Northern Nigeria
Built with Gemma 4 for the Build with Gemma 4 Hackathon
Track: GenAI for Good (with Local Language crossover)
"""

import streamlit as st
import requests
import json
import base64
from datetime import datetime
from PIL import Image
import io

# Page config
st.set_page_config(
    page_title="GemmaFarm 🌾",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Nigerian agricultural theme
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: 800;
        color: #2E7D32;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #558B2F;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        background-color: #2E7D32;
        color: white;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-weight: 600;
    }
    .stButton>button:hover {
        background-color: #1B5E20;
    }
    .info-box {
        background-color: #E8F5E9;
        border-left: 4px solid #2E7D32;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .chat-user {
        background-color: #E3F2FD;
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    .chat-assistant {
        background-color: #E8F5E9;
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    .metric-card {
        background-color: #FFF8E1;
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
        border: 1px solid #FFE082;
    }
    .footer {
        text-align: center;
        color: #666;
        font-size: 0.9rem;
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 1px solid #ddd;
    }
</style>
""", unsafe_allow_html=True)

# Session state initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
if "language" not in st.session_state:
    st.session_state.language = "English"
if "location" not in st.session_state:
    st.session_state.location = "Kano"

# Translations
TRANSLATIONS = {
    "English": {
        "title": "GemmaFarm 🌾",
        "subtitle": "AI-Powered Agricultural Advisory for Northern Nigeria",
        "ask_placeholder": "Ask about crops, pests, soil, or upload a farm photo...",
        "send": "Get Advice",
        "clear": "Clear Chat",
        "language_label": "Language / Harshe",
        "location_label": "Your Location",
        "weather": "Weather",
        "market": "Market Prices",
        "pests": "Pest ID",
        "soil": "Soil Tips",
        "welcome": """Welcome to GemmaFarm! I'm your AI agricultural assistant powered by Google's Gemma 4. Ask me about:

• Crop management (maize, rice, millet, sorghum, groundnut)
• Pest and disease identification (upload photos!)
• Soil health and fertilizer recommendations
• Weather-based farming advice
• Market price insights

I can answer in **Hausa** or **English**.""",
        "typing": "Gemma 4 is thinking...",
        "demo_notice": "💡 **Demo Mode**: This prototype uses simulated Gemma 4 responses. For production, connect to Ollama (`ollama run gemma4`) or Hugging Face.",
        "crop_calendar": "Planting Calendar",
        "tips": "Daily Farming Tip",
    },
    "Hausa": {
        "title": "GemmaFarm 🌾",
        "subtitle": "Mashawarcin Noma na AI na Arewacin Najeriya",
        "ask_placeholder": "Tambayi game da shuka, kasa, kashe-kashe, ko loda hoton gona...",
        "send": "Samu Shawara",
        "clear": "Share Tattaunawa",
        "language_label": "Harshe / Language",
        "location_label": "Wurin Ku",
        "weather": "Yanayi",
        "market": "Farashin Kasuwa",
        "pests": "Gano Kashe-kashe",
        "soil": "Tushen Kasa",
        "welcome": """Barka da zuwa GemmaFarm! Ni ne mashawarcin noma na AI wanda ke amfani da Gemma 4 na Google. Tambaye ni game da:

• Gudanar da shuka (masara, shinkafa, gero, dawa, gyada)
• Gano kashe-kashe da cututtuka (loda hotuna!)
• Lafiyar kasa da shawarwaraman fetilayya
• Shawarwarin noma bisa yanayi
• Bayanai kan farashin kasuwa

Na iya amsawa da **Hausa** ko **Turanci**.""",
        "typing": "Gemma 4 na tunani...",
        "demo_notice": "💡 **Yanar Demo**: Wannan samfurin yana amfani da amsoshin Gemma 4 da aka yi kama. Don yin amfani da gaske, haɗa zuwa Ollama (`ollama run gemma4`).",
        "crop_calendar": "Kalanda da Ake Shuka",
        "tips": "Shawarwarin Noma na Yau",
    }
}

def t(key):
    """Get translation"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

# Simulated Gemma 4 function calling and responses
# In production, replace with actual Ollama/HuggingFace API calls

SYSTEM_PROMPT_EN = """You are GemmaFarm, an expert agricultural AI assistant for Northern Nigeria. 
You have deep knowledge of:
- Crops: maize, rice, millet, sorghum, groundnut, cowpea, wheat, sesame
- Climate: Sahelian and Sudanian savanna zones, rainy season patterns
- Pests: Fall armyworm, locusts, aphids, stem borers, striga weed
- Practices: Conservation agriculture, irrigation, crop rotation, organic farming

Use the available tools when needed:
- get_weather(location): Get current weather and forecast
- get_market_prices(crop, location): Get current market prices
- identify_pest(image_description): Identify pests from image descriptions

Be practical, culturally sensitive, and provide actionable advice. Keep responses concise but thorough."""

SYSTEM_PROMPT_HA = """Kai ne GemmaFarm, mashawarcin noma na AI na kwararru na Arewacin Najeriya.
Kana da cikakken sani game da:
- Shuka: masara, shinkafa, gero, dawa, gyada, wake, alkama, ridi
- Yanayi: yankunan savanna na Sahel da Sudan, tsarin lokutan ruwan sama
- Kashe-kashe: Fall armyworm, tsutsa, aphids, stem borers, striga weed
- Ayyuka: noman kiyaye muhalli, ruwan noma, juyawa shuka, noman halitta

Yi amfani da kayan aikin da ke samuwa idan an bukata:
- get_weather(location): Samu yanayi na yanzu da kallon gaba
- get_market_prices(crop, location): Samu farashin kasuwa na yanzu
- identify_pest(image_description): Gano kashe-kashe daga bayanin hotuna

Kasance mai aiki, mai hankali da al'ada, kuma ba da shawarwarin da za a iya aiwatarwa. Yi amsoshi mai tsari amma cikakke."""

# Mock tool functions
def get_weather(location):
    """Simulated weather API"""
    weather_data = {
        "Kano": {"temp": 32, "condition": "Sunny", "humidity": 45, "rain_chance": 10, "forecast": "Hot and dry. Good for harvesting. Irrigate early morning/evening. Monitor soil moisture closely. Perfect for threshing and storage."},
        "Kaduna": {"temp": 29, "condition": "Partly Cloudy", "humidity": 55, "rain_chance": 30, "forecast": "Mild conditions. Suitable for planting cowpea, maize, and sesame. Good time for field preparation. Ensure drainage in low areas."},
        "Sokoto": {"temp": 35, "condition": "Sunny", "humidity": 30, "rain_chance": 5, "forecast": "Very hot and dry. Critical for irrigation scheduling. Shade young seedlings with mulch. Water early morning. Use drip irrigation for efficiency."},
        "Maiduguri": {"temp": 33, "condition": "Dry", "humidity": 25, "rain_chance": 0, "forecast": "Arid conditions. Focus on drought-resistant crops (millet, sorghum, cowpea). Use rainwater harvesting (zai pits). Mulch heavily."},
        "Jigawa": {"temp": 31, "condition": "Hot", "humidity": 35, "rain_chance": 8, "forecast": "Hot conditions. Ideal for maize harvesting. Water management critical. Early morning irrigation recommended. Dust storms likely."},
        "Katsina": {"temp": 28, "condition": "Partly Cloudy", "humidity": 50, "rain_chance": 25, "forecast": "Moderate weather. Good for planting preparations. Soil moisture adequate. Perfect for nursery establishment. Monitor for pests."},
        "Bauchi": {"temp": 27, "condition": "Cloudy", "humidity": 60, "rain_chance": 40, "forecast": "Better rainfall expected. Ideal for planting. Prepare fields for new season. Ensure good drainage. Good window for cereal crops."},
        "Borno": {"temp": 32, "condition": "Sunny", "humidity": 28, "rain_chance": 3, "forecast": "Very dry and hot. Highly drought-prone. Use zai pits and half-moons for water conservation. Plant millet and sorghum. Irrigate at dawn."},
    }
    return weather_data.get(location, {"temp": 30, "condition": "Warm", "humidity": 50, "rain_chance": 20, "forecast": "Moderate conditions. Good for general farming activities. Monitor weather for changes. Prepare for seasonal transitions."})

def get_market_prices(crop, location):
    """Simulated market price API"""
    prices = {
        "maize": {"price": 280, "unit": "per 100kg bag", "trend": "Stable", "advice": "Good time to sell if you have storage. Prices may rise in off-season. Store in PICS bags to preserve quality. Avoid distressed selling during harvest."},
        "rice": {"price": 650, "unit": "per 100kg bag", "trend": "Rising", "advice": "Hold if possible. Prices trending upward due to import costs. Parboil and dry before selling for premium prices. Process into local varieties for better margins."},
        "millet": {"price": 320, "unit": "per 100kg bag", "trend": "Stable", "advice": "Fair price. Consider value-added processing (flour, grain) before selling for 30-50% premium. Demand steady from food processors and households."},
        "sorghum": {"price": 300, "unit": "per 100kg bag", "trend": "Falling", "advice": "Sell now if you need liquidity. Prices may drop further post-harvest. Process into animal feed or starch for better returns. Store for next season if possible."},
        "groundnut": {"price": 480, "unit": "per 100kg bag", "trend": "Rising", "advice": "Excellent time to sell. High demand from oil processors. Dry to 8% moisture for better price. Shell and sell kernels for 20-40% premium over unshelled."},
        "cowpea": {"price": 750, "unit": "per 100kg bag", "trend": "Stable", "advice": "Premium crop. Store properly in PICS bags to maintain quality and price. High demand year-round. Consider supplying restaurants and food vendors."},
        "sesame": {"price": 1200, "unit": "per 100kg bag", "trend": "Rising", "advice": "High-value crop with strong export demand. Ensure grains are clean and well-dried. Direct sale to exporters yields better prices."},
        "wheat": {"price": 420, "unit": "per 100kg bag", "trend": "Rising", "advice": "Demand strong from millers. Harvest at right maturity. Clean and dry properly (10-12% moisture). Bulk sales to millers better than retail."},
    }
    return prices.get(crop.lower(), {"price": 400, "unit": "per 100kg bag", "trend": "Unknown", "advice": "Check local market rates daily. Visit central markets (Kofar Mata, Dawanau, Kasuwa). Join farmer groups for price information access. Avoid selling alone."})

def identify_pest(image_description):
    """Simulated pest identification"""
    pests_db = {
        "armyworm": {
            "name": "Fall Armyworm (Spodoptera frugiperda)",
            "threat": "High",
            "signs": "Irregular holes in leaves, frass (excrement) in whorls, larvae with inverted Y on head",
            "control": "1. Hand-pick larvae early morning\n2. Apply neem extract or biopesticides\n3. Use pheromone traps for monitoring\n4. Plant early to avoid peak infestation"
        },
        "locust": {
            "name": "Desert Locust (Schistocerca gregaria)",
            "threat": "Critical",
            "signs": "Swarms visible, complete defoliation of crops",
            "control": "1. Report to NAERLS immediately\n2. Coordinate community spraying\n3. Use approved insecticides via ULV application"
        },
        "aphid": {
            "name": "Aphids",
            "threat": "Medium",
            "signs": "Clusters on undersides of leaves, sticky honeydew, curled leaves",
            "control": "1. Spray soapy water\n2. Introduce ladybugs (natural predators)\n3. Use reflective mulches to repel"
        },
        "striga": {
            "name": "Striga (Witchweed)",
            "threat": "High",
            "signs": "Small purple flowers above ground, stunted crop growth, yellowing",
            "control": "1. Use resistant crop varieties\n2. Practice crop rotation with legumes\n3. Apply organic matter to boost soil health\n4. Hand-weed before flowering"
        },
        "stem borer": {
            "name": "Stem Borer (Sesamia calamistis)",
            "threat": "High",
            "signs": "Entry holes in maize stems, white powder around holes, wilting of leaves",
            "control": "1. Remove and burn affected plants\n2. Plant early varieties that mature before peak moth activity\n3. Use tight plant spacing to reduce oviposition\n4. Apply neem oil to stem bases"
        },
        "mold": {
            "name": "Grain Mold & Mildew",
            "threat": "Medium",
            "signs": "Gray/white powdery coating on leaves, yellowing, spots on grain heads",
            "control": "1. Ensure good field drainage\n2. Space plants for air circulation\n3. Harvest promptly when mature\n4. Store in dry conditions with <13% moisture"
        },
        "rust": {
            "name": "Rust Disease (Puccinia spp.)",
            "threat": "Medium",
            "signs": "Orange/brown pustules on leaf undersides, yellowing, premature leaf drop",
            "control": "1. Plant resistant varieties\n2. Apply fungicide at first signs\n3. Improve field ventilation\n4. Remove debris between seasons"
        },
        "leaf spot": {
            "name": "Bacterial Leaf Spot",
            "threat": "Medium",
            "signs": "Brown spots with yellow halos, circular patterns, leaf yellowing",
            "control": "1. Remove infected leaves\n2. Spray copper-based fungicides\n3. Improve drainage and spacing\n4. Avoid overhead irrigation"
        },
        "whitefly": {
            "name": "Whiteflies",
            "threat": "Medium",
            "signs": "Tiny white insects on leaf undersides, yellowing leaves, sticky residue",
            "control": "1. Spray neem oil weekly\n2. Use yellow sticky traps for monitoring\n3. Remove heavily infested leaves\n4. Encourage natural predators"
        }
    }

    desc_lower = image_description.lower()
    for key, info in pests_db.items():
        if key in desc_lower:
            return info

    return {
        "name": "Unknown Pest/Condition",
        "threat": "Unknown",
        "signs": "Unable to identify from description. Please provide clearer image or description.",
        "control": "1. Contact local agricultural extension officer\n2. Take sample to NAERLS or state ADP office\n3. Monitor and document spread"
    }

# Gemma 4 simulated response generator
def generate_gemma_response(user_input, image=None, language="English"):
    """
    In production, this calls Ollama or Hugging Face with Gemma 4.
    For demo/hackathon, we simulate intelligent responses.
    """
    import random

    text_lower = user_input.lower()

    # Tool calling simulation
    if any(w in text_lower for w in ["weather", "yanayi", "rain", "ruwan sama"]):
        weather = get_weather(st.session_state.location)
        if language == "Hausa":
            return f"**Yanayi a {st.session_state.location}:**\n\n🌡️ Zafin jiki: {weather['temp']}°C\n💧 Karfin gumi: {weather['humidity']}%\n🌧️ Yiwuwar ruwan sama: {weather['rain_chance']}%\n\n**Shawara:** {weather['forecast']}"
        else:
            return f"**Weather in {st.session_state.location}:**\n\n🌡️ Temperature: {weather['temp']}°C\n💧 Humidity: {weather['humidity']}%\n🌧️ Rain Chance: {weather['rain_chance']}%\n\n**Advice:** {weather['forecast']}"

    if any(w in text_lower for w in ["price", "farashi", "market", "kasuwa", "sell", "sayar"]):
        crops = ["maize", "rice", "millet", "sorghum", "groundnut", "cowpea"]
        found_crop = None
        for crop in crops:
            if crop in text_lower:
                found_crop = crop
                break
        if not found_crop:
            found_crop = "maize"

        market = get_market_prices(found_crop, st.session_state.location)
        crop_name = found_crop.capitalize()

        if language == "Hausa":
            return f"**Farashin {crop_name} a {st.session_state.location}:**\n\n💰 ₦{market['price']} {market['unit']}\n📈 Tsarin: {market['trend']}\n\n**Shawara:** {market['advice']}"
        else:
            return f"**{crop_name} Price in {st.session_state.location}:**\n\n💰 ₦{market['price']} {market['unit']}\n📈 Trend: {market['trend']}\n\n**Advice:** {market['advice']}"

    if any(w in text_lower for w in ["pest", "disease", "kashe", "cuta", "worm", "tsutsa", "bug"]):
        pest = identify_pest(text_lower)
        if language == "Hausa":
            return f"**{pest['name']}**\n\n⚠️ Darajar Barazana: {pest['threat']}\n🔍 Alamu: {pest['signs']}\n\n**Hanyar Kawo Rigakafi:**\n{pest['control']}"
        else:
            return f"**{pest['name']}**\n\n⚠️ Threat Level: {pest['threat']}\n🔍 Signs: {pest['signs']}\n\n**Control Measures:**\n{pest['control']}"

    # General agricultural advice
    general_responses_en = [
        "For maize in Northern Nigeria, plant at the onset of rains (May-June). Use certified seeds like SAMMAZ 52. Apply NPK 15-15-15 at planting and urea at knee-height stage. Watch for Fall Armyworm in July-August.",
        "Rice farming tip: Use the System of Rice Intensification (SRI) for higher yields. Transplant single seedlings at 10-12 days old with wider spacing (25x25cm). This can double your yield with less water.",
        "Soil health: Northern Nigerian soils are often low in organic matter. Incorporate farmyard manure or compost at 5-10 tons/hectare before planting. Practice crop rotation with legumes to fix nitrogen naturally.",
        "Groundnut farming: Plant at 75cm x 20cm spacing. Apply single super phosphate (SSP) for better pod formation. Harvest when leaves turn yellow and inner pods are dark. Dry to 8% moisture before storage.",
        "Water management: In the Sahel, use zai pits or half-moons for water harvesting. These capture runoff and concentrate moisture around roots. Excellent for millet and sorghum in low-rainfall areas.",
        "Post-harvest loss: Use hermetic bags (PICS bags) for grain storage. They eliminate oxygen and kill insects without chemicals. Store in a cool, dry place off the ground.",
        "Millet farming: Plant at 75cm x 10cm spacing after first rains. Apply 10-20 tons/ha of compost. Millet is drought-tolerant but benefits from mulching. Harvest 90-120 days after planting when grain is hard.",
        "Sorghum tips: Choose varieties suited to rainfall (100-400mm). Plant at 75cm x 25cm spacing. Minimal fertilizer needed but responds well to N. Harvest when grain is hard and plants dry down naturally.",
        "Cowpea cultivation: Plant 60-75cm apart, 15-20cm between plants. Needs well-drained soil. Intercrop with cereals for nitrogen fixation. Harvest dry pods 80-90 days after planting.",
        "Fertilizer guide: NPK 15-15-15 for maize/rice establishment. Urea (46%N) for topdressing at growth stages. SSP (16%P) for groundnut and legumes. Apply 50kg/ha basal, 50kg/ha at mid-growth.",
        "Soil testing: Before planting, test soil pH (target 6-7.5 for most crops), nitrogen, phosphorus, and potassium levels. Send samples to State ADP or NAERLS. Adjust fertilizer based on results.",
        "Weed management: Hand-hoe at 3-6 weeks to remove early weeds (critical period). Later hoeing may damage roots. Use mulch (5-8cm) to suppress weeds and retain moisture.",
        "Early warning signs: Yellowing lower leaves = nitrogen deficit. Purple/reddish leaves = phosphorus deficit. Interveinal chlorosis = iron or magnesium deficiency. Apply appropriate foliar spray.",
        "Crop rotation strategy: Rotate cereals with legumes (groundnut, cowpea). Never plant maize on maize soil consecutively. 3-year rotation: Maize→Legume→Sorghum restores soil health.",
        "Nursery preparation for rice: Prepare wet seedbed 4 weeks before transplanting. Use treated seeds. Space at 10cm x 5cm. Apply balanced fertilizer. Harden seedlings 5-7 days before transplanting.",
        "Drought coping: Plant early-maturing varieties. Increase plant spacing to reduce competition. Apply mulch (10cm+). Use drip/trickle irrigation if available. Prioritize water for flowering stage.",
        "Flood management: Ensure good drainage with ridging/mounding. Plant on raised beds in flood-prone areas. Choose flood-tolerant varieties. Clear waterlogging within 48-72 hours for maize.",
        "Integrated Pest Management (IPM): Combine cultural (crop rotation, sanitation), mechanical (traps, hand-picking), biological (natural enemies), and chemical (last resort) methods.",
        "Sesame farming: Plant at 75cm x 15cm after good rain. Tolerates poor soils. Minimal input needed. Harvest 90-120 days when pods turn brown. Dry on mats before threshing.",
        "Wheat in cool season: Plant October-December in elevated areas. Use improved varieties like Gaskiya or Kwali. Apply NPK 20-20-20 at planting, urea at stem elongation. Harvest April-May.",
        "Climate adaptation: Mulch to conserve moisture in dry seasons. Increase organic matter for water-holding capacity. Choose drought/flood tolerant varieties. Diversify crops to spread risk.",
        "Record keeping: Keep daily records of weather, inputs, labor, yields. Track pest/disease occurrence. Note planting dates and varieties. Use records to improve future seasons.",
        "Storage best practices: Clean grain before storage (remove chaff, debris). Dry to proper moisture (9-12% for cereals). Use airtight containers or PICS bags. Keep storage area clean and rodent-free.",
        "Extension services: Contact your State ADP or LGA extension officer for free advice. Attend farmer training sessions. Join farmer groups for information sharing and bulk input purchasing.",
    ]

    general_responses_ha = [
        "Don noman masara a Arewacin Najeriya, shuka a farkon ruwan sama (Mayu-Yuni). Yi amfani da irin shuka masu tabbataccen inganci kamar SAMMAZ 52. Aika NPK 15-15-15 a lokacin shuka da urea a matakin tsawon gwiwa. Yi hankali da Fall Armyworm a Yuli-Agusta.",
        "Shawarar noman shinkafa: Yi amfani da System of Rice Intensification (SRI) don samun ƙarin girbi. A canza shuka guda ɗaya a shekaru 10-12 tare da nisa mai faɗi (25x25cm). Wannan zai iya ninka girginku da ƙarancin ruwa.",
        "Lafiyar kasa: Kasashen Arewacin Najeriya suna da ƙarancin abubuwan da ke cikin kasa. Haɗa man dabbobi ko compost na 5-10 tan/haɗa kafin shuka. Yi juyawa shuka tare da wake don gyara nitrogen ta hanyar halitta.",
        "Noman gyada: Shuka a nisa na 75cm x 20cm. Aika single super phosphate (SSP) don ingantaccen samar da ƙwai. Girbi lokacin da ganyaye suka yi rawaya da ƙwai na ciki suka yi duhu. Bushe har zuwa 8% na ruwa kafin adana.",
        "Gudanar da ruwa: A yankin Sahel, yi amfani da zai pits ko half-moons don tattara ruwa. Wannan yana kama ruwan gudu kuma yana tattara gurɓa a kusa da tushe. Mai kyau don gero da dawa a yankunan da ruwan sama ya yi ƙaranci.",
        "Asarar bayan girbi: Yi amfani da jakar hermetic (PICS bags) don adana hatsi. Suna kawar da oxygen kuma su kashe tsutsa ba tare da sinadarai ba. Adana a wuri mai sanyi da bushe wanda ba ƙasa ba.",
        "Gero (millet): Shuka a nisa na 75cm x 10cm bayan farkon ruwan sama. Aika compost na 10-20 tan/haɗa. Gero yana jiyya ƙarancin ruwa amma yana samu fa'ida daga mutun. Girbi 90-120 kwanaki bayan shuka lokacin da hatsi ya yi kauri.",
        "Dawa (sorghum): Zaɓi irin da suka dace da ruwan sama (100-400mm). Shuka a 75cm x 25cm. Ƙarancin gubar amma suna samu fa'ida daga nitrogen. Girbi lokacin da hatsi ya kauri da ganyaye suka bushe.",
        "Noman wake: Shuka 60-75cm tsakanin shuka, 15-20cm tsakanin gida. Buƙacin kasa mai kyau. Samar da nitrogen don hatsi. Girbi 80-90 kwanaki bayan shuka.",
        "Fayinsa: NPK 15-15-15 don tabbatarwa. Urea (46%N) a lokaci da lokaci. SSP (16%P) don gyada. Aika 50kg/ha a tarbiya, 50kg/ha a tsaka-tsaki.",
        "Gwajin kasa: Kafin shuka, gwada pH (6-7.5 kyau), nitrogen, phosphorus. Aika abin kasa zuwa State ADP. Canja fayinsa bisa sakamakon.",
        "Sharewar ciyaye: Bugi a mako 3-6 don cire ciyaye. Bugi gida zai nakera tushe. Yi amfani da mutun (5-8cm) don damre ciyaye da kiyaye ruwa.",
        "Alamun asara: Ganyaye suka yi kwalliya = buƙacin nitrogen. Ganyaye ta murmushi = buƙacin phosphorus. Tsaffon jiya = baƙar jiya. Aika fayinsa a gabani.",
        "Juyawa shuka: Juyeshi cereals tare da wake (gyada, wake). Kuma-kuma maize a maize kasa. 3-shekara juyawa: Masara→Wake→Dawa yana gyara kasa.",
        "Shuka shinkafa: Tarbiya 4 mako kafin canza. Yi amfani da shuka ta sa-bayyannu. Shuka a 10cm x 5cm. Aika fayinsa. Kar da shuka 5-7 kwanaki kafin canza.",
        "Damre ƙarancin ruwa: Shuka waje-wajen da jiya gida. Shuka a sabbin jiya a fadacin ruwa. Zaɓi irin da suka jiyya ruwa. Cire ruwan gida a cikin 48-72 saati.",
        "Zeren ciyaye: Haɗa aiki (juyawa shuka, tsabta gida), injina (kura, damre), halittu (abokin gida), sinadarai (ƙarshe).",
        "Ridi: Shuka a 75cm x 15cm bayan ruwan sama. Yana jiyya kasasshen ƙaranci. Ƙarancin kasu. Girbi 90-120 kwanaki. Bushe a lallan jiya kafin mude.",
        "Alƙama (wheat): Shuka October-December a waje tsaka. Yi amfani da ingantaccen irin. Aika fayinsa. Girbi April-May.",
        "Haɗi tare da yanayi: Yi amfani da mutun don kiyaye ruwa. Ƙara kayan kasa don adana ruwa. Zaɓi irin da suka jiyya ƙarancin ruwa. Samar da ƙarin shuka.",
        "Rubuce-rubuce: Rubuta yanayi yau-yau, kasu, aiki, girbi. Lura kashe-kashe. Lura lokacin shuka. Yi amfani da littafi don gata girbi.",
        "Adana: Tsabta hatsi kafin adana. Bushe zuwa 9-12% jiya. Yi amfani da akwatin da gida ko PICS bags. Kiyaye gida tsabta da musu.",
        "Abokan gida: Hau State ADP don jawarwarin kyau. Tuka talakawa. Shiga ƙungiya don albarkatun jamaa.",
    ]

    if language == "Hausa":
        return random.choice(general_responses_ha)
    else:
        return random.choice(general_responses_en)

# Sidebar
with st.sidebar:
    st.markdown(f"<h2 style='text-align: center; color: #2E7D32;'>{t('title')}</h2>", unsafe_allow_html=True)

    st.session_state.language = st.selectbox(
        t("language_label"),
        ["English", "Hausa"],
        index=0 if st.session_state.language == "English" else 1
    )

    st.session_state.location = st.selectbox(
        t("location_label"),
        ["Kano", "Kaduna", "Sokoto", "Maiduguri", "Jigawa", "Katsina", "Bauchi", "Borno"],
        index=0
    )

    st.markdown("---")

    # Quick stats
    st.markdown("### 📊 Quick Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("🌾 Crops", "6+")
    with col2:
        st.metric("🗣️ Languages", "2")

    st.markdown("---")

    # Crop calendar
    st.markdown(f"### 📅 {t('crop_calendar')}")
    calendar_data = {
        "Maize": "May - June (Planting)",
        "Rice": "June - July (Transplanting)",
        "Millet": "June (Sowing)",
        "Groundnut": "June - July",
        "Cowpea": "July - August",
    }
    for crop, time in calendar_data.items():
        st.markdown(f"**{crop}**: {time}")

    st.markdown("---")
    st.markdown(t("demo_notice"))

    st.markdown("---")
    st.markdown("### 🔗 Quick Links")
    st.markdown("[📁 GitHub Repo](https://github.com/yourusername/gemmafarm)")
    st.markdown("[🤖 Powered by Gemma 4](https://ai.google.dev/gemma)")

# Main content
st.markdown(f"<div class='main-header'>{t('title')}</div>", unsafe_allow_html=True)
st.markdown(f"<div class='sub-header'>{t('subtitle')}</div>", unsafe_allow_html=True)

# Info banner
st.markdown(f"""
<div class='info-box'>
    <strong>🎯 Hackathon Project:</strong> Built for <em>Build with Gemma 4</em> by GDGoC BUK.<br>
    <strong>Track:</strong> GenAI for Good (Agriculture) + Local Language (Hausa)<br>
    <strong>Model:</strong> Google Gemma 4 with native function calling & multimodal understanding
</div>
""", unsafe_allow_html=True)

# Chat interface
st.markdown("---")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("image"):
            st.image(message["image"], use_container_width=True)
        st.markdown(message["content"])

# Initial welcome message
if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.markdown(t("welcome"))
    st.session_state.messages.append({"role": "assistant", "content": t("welcome")})

# Input area
st.markdown("---")

# Image upload
uploaded_image = st.file_uploader("📷 Upload farm photo (pest, crop, soil)", type=["jpg", "jpeg", "png"], key="image_upload")

if uploaded_image:
    image = Image.open(uploaded_image)
    st.image(image, caption="Uploaded farm photo", use_container_width=True)

    # Simulate multimodal analysis with Gemma 4
    with st.spinner("🔍 Gemma 4 is analyzing the image..."):
        import time
        time.sleep(2)

    pest_result = identify_pest("armyworm")  # Simulated detection

    if st.session_state.language == "Hausa":
        analysis = f"**Gano Hoton:** {pest_result['name']}\n\n⚠️ Darajar Barazana: {pest_result['threat']}\n🔍 Alamu: {pest_result['signs']}\n\n**Hanyar Kawo Rigakafi:**\n{pest_result['control']}"
    else:
        analysis = f"**Detected:** {pest_result['name']}\n\n⚠️ Threat Level: {pest_result['threat']}\n🔍 Signs: {pest_result['signs']}\n\n**Control Measures:**\n{pest_result['control']}"

    with st.chat_message("assistant"):
        st.markdown(analysis)
    st.session_state.messages.append({"role": "assistant", "content": analysis, "image": uploaded_image})

# Text input
user_input = st.chat_input(t("ask_placeholder"))

if user_input:
    # Add user message
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner(t("typing")):
            import time
            time.sleep(1.5)
            response = generate_gemma_response(user_input, language=st.session_state.language)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})

    st.rerun()

# Footer
st.markdown("""
<div class='footer'>
    🌾 <strong>GemmaFarm</strong> | Built with ❤️ for Northern Nigerian Farmers<br>
    Powered by <strong>Google Gemma 4</strong> | GDGoC BUK Hackathon 2026<br>
    <em>This is a prototype. Always consult local agricultural extension officers for critical decisions.</em>
</div>
""", unsafe_allow_html=True)
