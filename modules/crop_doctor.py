"""Crop image diagnosis with context checks and conservative treatment guidance."""

import os
import re


_FOLLOW_UP_QUESTIONS = {
    "en": (
        "Before I assess the image, please tell me:\n"
        "- Which crop is this, and what growth stage is it at?\n"
        "- Which district and state is the field in?\n"
        "- What symptoms have you noticed, and when did they begin?"
    ),
    "hi": (
        "तस्वीर का आकलन करने से पहले कृपया बताएं:\n"
        "- यह कौन-सी फसल है और इसकी बढ़वार का कौन-सा चरण है?\n"
        "- खेत किस जिले और राज्य में है?\n"
        "- आपने कौन-से लक्षण देखे हैं और वे कब शुरू हुए?"
    ),
    "mr": (
        "फोटोचे परीक्षण करण्यापूर्वी कृपया सांगा:\n"
        "- हे कोणते पीक आहे आणि वाढीचा कोणता टप्पा आहे?\n"
        "- शेत कोणत्या जिल्ह्यात आणि राज्यात आहे?\n"
        "- कोणती लक्षणे दिसली आणि ती कधी सुरू झाली?"
    ),
}

_API_UNAVAILABLE = {
    "en": (
        "A verified image assessment is unavailable because the Gemini API key "
        "is not configured. No diagnosis or treatment is being guessed. Please "
        "consult your nearest Krishi Vigyan Kendra (KVK) or local agricultural officer."
    ),
    "hi": (
        "Gemini API key सेट नहीं होने के कारण तस्वीर का सत्यापित आकलन उपलब्ध नहीं है। "
        "मैं अनुमान से निदान या उपचार नहीं बताऊँगा। कृपया नजदीकी कृषि विज्ञान केंद्र "
        "(KVK) या कृषि अधिकारी से संपर्क करें।"
    ),
    "mr": (
        "Gemini API key सेट नसल्यामुळे फोटोचे खात्रीशीर विश्लेषण उपलब्ध नाही. "
        "मी अंदाजाने निदान किंवा उपचार सांगणार नाही. कृपया जवळच्या कृषी विज्ञान "
        "केंद्राशी (KVK) किंवा कृषी अधिकाऱ्याशी संपर्क साधा."
    ),
}


def _language_code(lang_code, symptoms_text):
    if lang_code in _FOLLOW_UP_QUESTIONS:
        return lang_code
    if re.search(r"[\u0900-\u097f]", symptoms_text or ""):
        return "hi"
    return "en"


def _missing_context(crop_name, growth_stage, region):
    return not all(
        value and str(value).strip()
        for value in (crop_name, growth_stage, region)
    )


def _build_prompt(crop_name, growth_stage, region, symptoms_text, lang_code):
    return f"""
You are an agronomy assistant for farmers in India. Assess the supplied crop
image using only visible evidence and the farmer-provided context below.

Crop: {crop_name}
Growth stage: {growth_stage}
Location: {region}
Farmer-reported symptoms: {symptoms_text or "Not provided"}
Response language: {lang_code}

Safety and accuracy requirements:
- Reply in the response language and its usual script. Use simple, concise
  mobile-friendly bullets.
- Do not guess a diagnosis, confidence percentage, pesticide, dose, waiting
  period, fertilizer ratio, scheme rule, or market price. Clearly distinguish
  a possible visual pattern from a confirmed diagnosis.
- If the image/context is insufficient, say so and ask focused questions
  instead of diagnosing.
- For a suspected pest or disease, organize guidance as preventive/cultural
  action, organic/biological option, and chemical option. Give a chemical
  product, exact dose, and pre-harvest interval only when these are verified
  for this crop and location from an authoritative current source. No verified
  treatment-label source is supplied here, so do not name a chemical product or
  give a dose or waiting period; state that these details are unavailable and
  direct the farmer to their nearest Krishi Vigyan Kendra (KVK) or agricultural
  officer. Give an organic/biological product only if it can be verified; if
  not, state that the option needs local verification. Remind the farmer to
  follow the product label and wear the label-required protective equipment.
- Never present an unverified remedy as safe or effective.
"""


def analyze_crop_leaf(
    image_file,
    api_key=None,
    crop_name=None,
    symptoms_text=None,
    growth_stage=None,
    region=None,
    lang_code=None,
):
    """Assess a crop image with Gemini after required farm context is supplied."""
    language = _language_code(lang_code, symptoms_text)
    crop_label = str(crop_name).strip() if crop_name else ""

    if _missing_context(crop_label, growth_stage, region):
        return {
            "source": "Context check",
            "diagnosis": _FOLLOW_UP_QUESTIONS[language],
            "crop": crop_label or None,
        }

    key = api_key or os.environ.get("GEMINI_API_KEY")
    if not key:
        return {
            "source": "Gemini API not configured",
            "diagnosis": _API_UNAVAILABLE[language],
            "crop": crop_label,
        }

    import google.generativeai as genai
    from PIL import Image

    genai.configure(api_key=key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    image = Image.open(image_file)
    response = model.generate_content(
        [_build_prompt(crop_label, growth_stage, region, symptoms_text, language), image]
    )
    if not response.text:
        raise RuntimeError("The crop diagnosis service returned an empty response.")

    return {
        "source": "Google Gemini Vision AI",
        "diagnosis": response.text,
        "crop": crop_label,
    }
