"""
Krishi-Sarthi SMS Bot Simulator Module
Provides instant multilingual (Marathi & English) agronomic text query responses.
The advisor uses a lightweight retrieval layer over the Maharashtra crop database
so crop-specific advice stays aligned with the app's central crop catalog.
"""

from data.crops_database import CROP_DATABASE


def _normalize_text(value):
    if value is None:
        return ""
    value = str(value).lower().strip()
    replacements = {"-": " ", "_": " "}
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value


def _find_relevant_crop(query):
    query_norm = _normalize_text(query)
    if not query_norm:
        return None

    best_match = None
    best_score = -1

    for crop in CROP_DATABASE:
        searchable = [
            crop.get("id", ""),
            crop.get("name_en", ""),
            crop.get("name_hi", ""),
            crop.get("name_en", "").split("(")[0],
        ]
        searchable_text = " ".join(searchable).lower()

        score = 0
        for term in [query_norm]:
            if term and term in searchable_text:
                score += 5
        for token in query_norm.split():
            if token and token in searchable_text:
                score += 2

        if score > best_score:
            best_match = crop
            best_score = score

    if best_score <= 0:
        return None
    return best_match


def _build_crop_advice(crop, lang_code="mr"):
    crop_name = crop["name_en"]
    season = crop.get("season", "Seasonal")
    soils = ", ".join(crop.get("suitable_soils", [])[:2])
    water = f"{crop.get('min_water_mm', 0)}-{crop.get('max_water_mm', 0)} mm"
    yield_value = crop.get("avg_yield_quintals_per_acre", "-")
    if lang_code == "mr":
        return (
            f"🌾 **{crop_name}**: हा पीक {season} हंगामात योग्य आहे, मुख्यतः {soils} वर. "
            f"पाण्याची गरज {water} आहे. सरासरी उत्पादन अंदाज {yield_value} क्विंटल/एकर आहे. "
            f"कृषी सल्ला: वेळेवर खत, आंतरखत व्यवस्थापन आणि रोगांच्या प्रारंभिक नियंत्रणाने उत्पादन अधिक सुरक्षित राहते."
        )
    return (
        f"🌾 **{crop_name}**: This crop fits the {season} season and is best suited to {soils}. "
        f"Water requirement is {water}. Average yield is {yield_value} quintals/acre. "
        f"Recommendation: timely nutrient scheduling, weed control, and early disease monitoring will improve profitability."
    )


def get_krishisarthi_response(query, lang_code="mr"):
    """
    Lightweight retrieval-augmented advisory generator over the Maharashtra crop database.
    It first retrieves the most relevant crop from the central dataset, then generates
    a crop-aware answer using that crop's agronomic profile.
    """
    if not query or not str(query).strip():
        query = "farm advisory"

    query_lower = _normalize_text(query)

    responses = {
        "mr": {
            "default": "नमस्कार शेतकरी बंधू! माझ्या माहितीवर आधारित सल्ला: वेळेवर पाणी द्या, योग्य खत द्या आणि रोगांची पहिली लक्षणे दिसताच नियंत्रण करा. अधिक माहितीसाठी तुमच्या जवळील कृषी अधिकाऱ्याशी संपर्क साधा.",
            "weather": "🌦️ **हवामान सल्ला:** पुढील ४८ तासांत पावसाची शक्यता आहे. त्यामुळे युरिया खताची फवारणी किंवा टॉप-ड्रेसिंग सध्या टाळा.",
            "price": "📈 **बाजारभाव सल्ला:** सद्यस्थितीत बाजार स्थिर आहे. तुमच्या पिकाची प्रत चांगली ठेवून हप्त्याहप्त्याने विक्री करा.",
            "crop": None
        },
        "en": {
            "default": "Hello Farmer! Krishi-Sarthi advisory: ensure timely irrigation, balanced nutrition, and early pest monitoring. Contact your local agricultural officer for district-specific advice.",
            "weather": "🌦️ **Weather Advisory:** Rain is likely in the next 48 hours. Delay top-dressing and urea sprays to avoid nutrient losses.",
            "price": "📈 **Market Advisory:** Prices are relatively stable. Consider phased selling to reduce market risk.",
            "crop": None
        }
    }

    crop = _find_relevant_crop(query_lower)

    if crop is not None:
        if any(word in query_lower for word in ["रोग", "disease", "pest", "कीटक", "किडी", "blight", "rust", "virus", "blast", "leaf", "curl", "worm"]):
            disease = crop.get("common_diseases", [{"name": "General crop stress", "symptom": "Visible crop stress", "remedy": "Monitor field regularly"}])[0]
            if lang_code == "mr":
                return (
                    f"🌾 **{crop['name_en']}**: या पिकामध्ये {disease['name']} दिसत असल्यास, "
                    f"{disease['remedy']} वापरा. लक्षणे: {disease['symptom']}. "
                    f"प्रारंभिक नियंत्रणासाठी क्षेत्राची नियमित पडताळणी करा."
                )
            return (
                f"🌾 **{crop['name_en']}**: If {disease['name']} appears, apply {disease['remedy']}. "
                f"Symptoms: {disease['symptom']}. Early scouting is recommended to prevent crop loss."
            )
        return _build_crop_advice(crop, lang_code)

    if "weather" in query_lower or "पाऊस" in query_lower or "हवामान" in query_lower or "rain" in query_lower:
        return responses.get(lang_code, responses["en"])["weather"]
    if "price" in query_lower or "भाव" in query_lower or "किमत" in query_lower or "market" in query_lower or "rate" in query_lower:
        return responses.get(lang_code, responses["en"])["price"]

    return responses.get(lang_code, responses["en"])["default"]
