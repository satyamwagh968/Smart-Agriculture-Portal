"""
Farmer Easy Mode Module - Visual UI/UX Redesign for KrishiSetu
Designed for rural farmers: large touch targets, visual icons, color-cured urgency.
"""

import html
import streamlit as st
import pandas as pd
from config import INDIAN_LOCATIONS, SOIL_TYPES
from modules.crop_planner import calculate_crop_recommendations
from modules.crop_doctor import analyze_crop_leaf
from modules.weather_service import get_weather_forecast, generate_weather_advisory
from data.mandi_prices import get_mandi_price_history
from data.crops_database import get_maharashtra_crop_options
from modules.chat_persistence import save_chat_message, load_chat_history
from modules.chat_ui import render_recent_chat_history
from modules.krishisarthi import get_krishisarthi_response
from modules.weather_service import render_current_temperature_widget

# === Visual Icon Map for Farmer Actions ===
ACTION_ICONS = {
    "Crop Recommendations": "🌱",
    "AI Leaf Doctor": "🩺",
    "Weather Advisory": "☀️🌧️",
    "Mandi Prices": "💰",
    "Krishi-Sarthi Bot": "🤖"
}

ACTION_COPY = {
    "en": {
        "hello": "Welcome",
        "greeting": "A better day starts with a better plan.",
        "question": "What would you like help with?",
        "choose": "Choose a service to get started.",
        "farm_profile": "Personalize your crop advice",
        "farm_details": "Farm details",
        "farm_hint": "Used to make your crop suggestions more useful.",
        "soil": "Soil type",
        "land": "Farm size (acres)",
        "water": "Water source",
        "season": "Growing season",
        "open": "Open",
        "empty": "Choose one of the services above to see your advice here.",
        "descriptions": {
            "Crop Recommendations": "Find crops suited to your soil and season.",
            "AI Leaf Doctor": "Upload a leaf photo to check for common problems.",
            "Weather Advisory": "See local forecast and farm guidance.",
            "Mandi Prices": "Check recent prices for your crops.",
            "Krishi-Sarthi Bot": "Ask a farming question in your own words."
        },
        "titles": {
            "Crop Recommendations": "Crop Planner",
            "AI Leaf Doctor": "AI Leaf Doctor",
            "Weather Advisory": "Weather",
            "Mandi Prices": "Mandi Prices",
            "Krishi-Sarthi Bot": "Krishi-Sarthi"
        }
    },
    "hi": {
        "hello": "नमस्कार",
        "greeting": "बेहतर खेती की शुरुआत सही योजना से होती है।",
        "question": "आज आपको किस काम में मदद चाहिए?",
        "choose": "शुरू करने के लिए कोई सेवा चुनें।",
        "farm_profile": "अपनी फसल सलाह को बेहतर बनाएँ",
        "farm_details": "खेत की जानकारी",
        "farm_hint": "इससे फसल की सलाह आपके खेत के अनुसार मिलेगी।",
        "soil": "मिट्टी का प्रकार",
        "land": "खेत का आकार (एकड़)",
        "water": "पानी का स्रोत",
        "season": "फसल का मौसम",
        "open": "खोलें",
        "empty": "सलाह देखने के लिए ऊपर से कोई सेवा चुनें।",
        "descriptions": {
            "Crop Recommendations": "मिट्टी और मौसम के अनुसार फसल चुनें।",
            "AI Leaf Doctor": "पत्ते की तस्वीर से आम समस्याएँ पहचानें।",
            "Weather Advisory": "स्थानीय मौसम और खेती की सलाह देखें।",
            "Mandi Prices": "अपनी फसलों के हाल के भाव देखें।",
            "Krishi-Sarthi Bot": "खेती से जुड़ा सवाल पूछें।",
            "Farmer Community": "दूसरे किसानों से सीखें और साझा करें।"
        },
        "titles": {
            "Crop Recommendations": "फसल सलाह",
            "AI Leaf Doctor": "पत्ती रोग जाँच",
            "Weather Advisory": "मौसम",
            "Mandi Prices": "मंडी भाव",
            "Krishi-Sarthi Bot": "कृषि-साथी"
        }
    },
    "mr": {
        "hello": "नमस्कार",
        "greeting": "चांगल्या शेतीची सुरुवात योग्य नियोजनाने.",
        "question": "आज तुम्हाला कशासाठी मदत हवी आहे?",
        "choose": "सुरू करण्यासाठी सेवा निवडा.",
        "farm_profile": "तुमच्या पिकांचा सल्ला वैयक्तिक करा",
        "farm_details": "शेताची माहिती",
        "farm_hint": "यामुळे पिकांची शिफारस तुमच्या शेतासाठी योग्य होईल.",
        "soil": "मातीचा प्रकार",
        "land": "शेताचे क्षेत्रफळ (एकर)",
        "water": "पाण्याचा स्रोत",
        "season": "हंगाम",
        "open": "उघडा",
        "empty": "सल्ला पाहण्यासाठी वरील सेवा निवडा.",
        "descriptions": {
            "Crop Recommendations": "माती आणि हंगामानुसार योग्य पीक निवडा.",
            "AI Leaf Doctor": "पानाचा फोटो देऊन सामान्य रोग तपासा.",
            "Weather Advisory": "स्थानिक हवामान आणि शेतीविषयक सल्ला पहा.",
            "Mandi Prices": "तुमच्या पिकांचे अलीकडील बाजारभाव पहा.",
            "Krishi-Sarthi Bot": "शेतीविषयक प्रश्न विचारा.",
            "Farmer Community": "इतर शेतकऱ्यांकडून शिका आणि माहिती शेअर करा."
        },
        "titles": {
            "Crop Recommendations": "पीक नियोजन",
            "AI Leaf Doctor": "पान रोग तपासणी",
            "Weather Advisory": "हवामान",
            "Mandi Prices": "बाजारभाव",
            "Krishi-Sarthi Bot": "कृषी-सारथी"
        }
    }
}


def render_farmer_simple_mode(t, selected_state, selected_district, lang_code, gemini_api_key, usr):
    copy = ACTION_COPY.get(lang_code, ACTION_COPY["en"])
    is_marathi = lang_code == "mr"
    user_name = usr.get('full_name', 'शेतकरी')
    safe_user_name = html.escape(str(user_name))
    safe_district = html.escape(str(selected_district))
    safe_state = html.escape(str(selected_state))

    hero_text, hero_image = st.columns([1.7, 1], gap="large")
    with hero_text:
        st.markdown(f"""
        <div style="height:100%; min-height:190px; padding:28px 30px; border-radius:22px;
                    background:linear-gradient(125deg,#174b2b 0%,#24733d 68%,#40884b 100%);
                    box-shadow:0 14px 34px rgba(23,75,43,.18); color:#fff;">
            <div style="font-size:13px; font-weight:700; letter-spacing:.08em; text-transform:uppercase;
                        color:#d1f0d2;">KRISHISETU · FARMER DESK</div>
            <h1 style="color:#fff; font-size:clamp(1.8rem,3vw,2.5rem); line-height:1.18;
                       margin:14px 0 8px;">{copy['hello']}, {safe_user_name}!</h1>
            <p style="color:#eff8ee; font-size:1.05rem; margin:0 0 18px;">{copy['greeting']}</p>
            <span style="display:inline-block; padding:7px 12px; border-radius:99px;
                         background:rgba(255,255,255,.14); color:#fff; font-size:.9rem;">
                📍 {safe_district}, {safe_state}
            </span>
        </div>
        """, unsafe_allow_html=True)
    with hero_image:
        st.image(
            "https://images.unsplash.com/photo-1500937386664-56d1dfef3854?w=900&auto=format&fit=crop&q=80",
            use_container_width=True
        )

    render_current_temperature_widget()

    st.markdown(f"### {copy['question']}")
    st.caption(copy["choose"])

    actions = [
        ("Crop Recommendations", "#2e7d32"),
        ("AI Leaf Doctor", "#1565c0"),
        ("Weather Advisory", "#1e88e5"),
        ("Mandi Prices", "#f57c00"),
        ("Krishi-Sarthi Bot", "#008577")
    ]

    cols = st.columns(3, gap="large")

    for i, (action_key, color) in enumerate(actions):
        with cols[i % 3]:
            st.markdown(f"""
            <div style="min-height:136px; padding:18px; margin:8px 0 4px;
                        border:1px solid #e3eade; border-left:4px solid {color};
                        border-radius:16px; background:#fff;
                        box-shadow:0 5px 16px rgba(27,55,33,.06);">
                <div style="width:44px; height:44px; display:grid; place-items:center;
                            border-radius:13px; background:{color}18; font-size:1.55rem;">
                    {ACTION_ICONS[action_key]}
                </div>
                <h3 style="color:#173b25; margin:12px 0 4px; font-size:1.02rem; font-weight:750;">
                    {copy['titles'][action_key]}
                </h3>
                <p style="color:#667568; font-size:.87rem; margin:0; line-height:1.45;">
                    {copy['descriptions'][action_key]}
                </p>
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                f"{copy['open']} {copy['titles'][action_key]}  →",
                key=f"action_{action_key}",
                use_container_width=True,
                type="secondary"
            ):
                st.session_state['farmer_selected_action'] = action_key
                st.session_state['farmer_action_timestamp'] = pd.Timestamp.now().timestamp()
                st.rerun()

    st.markdown("---")
    st.markdown(f"### 🌾 {copy['farm_profile']}")
    st.caption(copy["farm_hint"])

    col1, col2 = st.columns([1, 1.5], gap="large")

    with col1:
        with st.expander(copy["farm_details"], expanded=True):
            soil_type = st.selectbox(copy["soil"], SOIL_TYPES, index=1, key="farmer_soil_type")
            land_size = st.number_input(
                copy["land"],
                min_value=0.5,
                max_value=100.0,
                value=2.0,
                step=0.5,
                key="farmer_land_size"
            )
            water_source = st.selectbox(
                copy["water"],
                ["Tube Well / Borewell", "Canal Irrigation", "Rainfed Only", "Drip / Sprinkler"],
                key="farmer_water_source"
            )
            season = st.selectbox(
                copy["season"],
                ["Kharif (Monsoon)", "Rabi (Winter)", "Zaid (Summer)"],
                key="farmer_season"
            )

    with col2:
        # Show relevant results based on stored action
        selected_action = st.session_state.get('farmer_selected_action', None)

        if selected_action == "Crop Recommendations":
            st.markdown(f"### 🌱 {copy['titles'][selected_action]}")
            budget_per_acre = 15000
            recs = calculate_crop_recommendations(
                selected_state,
                selected_district,
                soil_type,
                land_size,
                season,
                water_source,
                budget_per_acre
            )

            if not recs:
                st.warning("No crop recommendations available for the selected farm profile. Try changing soil, season, or irrigation source.")
            else:
                best_crop = recs[0]
                st.markdown(
                    f"""
                    <div style="background: linear-gradient(135deg, #edf9ee 0%, #ffffff 100%); border: 1px solid #d4eed9; border-left: 6px solid #2e7d32; border-radius: 16px; padding: 18px 20px; margin-bottom: 16px;">
                        <div style="font-size: 12px; font-weight: 800; letter-spacing: 0.08em; color: #2e7d32; text-transform: uppercase;">Farm analysis summary</div>
                        <div style="margin-top: 8px; font-size: 1.2rem; font-weight: 800; color: #173b25;">Top recommendation: <span style="color: #2e7d32;">{best_crop['name']}</span></div>
                        <div style="margin-top: 6px; color: #4e6154;">{selected_district}, {selected_state} · {soil_type} · {season} · {water_source} · {land_size} acres</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Best crop", best_crop['name'])
                c2.metric("Match score", f"{best_crop['score']}/100")
                c3.metric("Net profit", f"₹{best_crop['estimated_net_profit']:,.0f}")
                c4.metric("Yield", f"{best_crop['expected_yield']:.1f} Qtl")

                st.markdown("### Top crop options")
                top_cards = st.columns(3)
                for idx, crop in enumerate(recs[:3]):
                    with top_cards[idx]:
                        net_profit = crop['estimated_net_profit']
                        profit_color = "#2e7d32" if net_profit > 15000 else "#f57c00" if net_profit > 5000 else "#e53935"
                        st.markdown(f"""
                        <div style="min-height:148px; background:#fff; border-radius:14px;
                                    padding:16px; border:1px solid #e3eade;
                                    border-top:4px solid {profit_color}; margin-bottom:12px;
                                    box-shadow:0 4px 14px rgba(27,55,33,.06);">
                            <div style="font-size:12px; color:#4a5d4d; font-weight:700;">#{idx + 1}</div>
                            <b style="color:#173b25; font-size:1rem;">{crop['name']}</b><br>
                            <span style="color:{profit_color}; font-weight:800; font-size:1.25rem;">₹{net_profit:,.0f}</span><br>
                            <small style="color:#667568;">Score: {crop['score']}/100 · ROI: {crop['roi_percentage']:.1f}%</small><br>
                            <small style="color:#667568;">Yield: {crop['expected_yield']:.1f} Qtl · Risk: {crop['risk_level']}</small>
                        </div>
                        """, unsafe_allow_html=True)

                st.markdown("### Detailed recommendation analysis")
                analysis_df = pd.DataFrame([
                    {
                        "Crop": crop["name"],
                        "Score": crop["score"],
                        "Net Profit (₹)": round(crop["estimated_net_profit"]),
                        "ROI (%)": round(crop["roi_percentage"], 1),
                        "Duration (Days)": crop["duration_days"],
                        "Risk": crop["risk_level"],
                    }
                    for crop in recs[:5]
                ])
                st.dataframe(analysis_df, use_container_width=True)

                st.markdown("### Why these crops fit your farm")
                for idx, crop in enumerate(recs[:5], start=1):
                    with st.expander(f"#{idx} {crop['name']} · score {crop['score']}/100 · profit ₹{crop['estimated_net_profit']:,.0f}"):
                        col_a, col_b = st.columns([1.2, 1.2])
                        with col_a:
                            st.markdown("**Agronomic reasons**")
                            for reason in crop["reasons"]:
                                st.write(f"• {reason}")
                        with col_b:
                            st.markdown("**Key farm metrics**")
                            st.write(f"- Estimated yield: {crop['expected_yield']:.1f} Qtl")
                            st.write(f"- Cost per acre: ₹{crop['cost_per_acre']:,}")
                            st.write(f"- Gross revenue: ₹{crop['estimated_revenue']:,.0f}")
                            st.write(f"- Net profit: ₹{crop['estimated_net_profit']:,.0f}")
                            st.write(f"- Market demand: {crop['market_demand']}")
                            if crop.get("fertilizer_schedule"):
                                st.markdown("**Early schedule**")
                                for task in crop["fertilizer_schedule"][:3]:
                                    st.write(f"- Day {task['day']}: {task['task']}")

        elif selected_action == "AI Leaf Doctor":
            st.markdown(f"### {'पानाचे रोग निदान (फोटो अपलोड करा)' if is_marathi else 'Leaf Pathology Diagnosis (Upload Photo)'}")
            crop_options = get_maharashtra_crop_options()
            crop_labels = [option["label"] for option in crop_options]
            crop_label = {
                "en": "Select crop",
                "hi": "फसल चुनें",
                "mr": "पीक निवडा",
            }.get(lang_code, "Select crop")
            growth_label = {
                "en": "Crop growth stage",
                "hi": "फसल की बढ़वार का चरण",
                "mr": "पिकाच्या वाढीचा टप्पा",
            }.get(lang_code, "Crop growth stage")
            symptoms_label = {
                "en": "Describe visible symptoms",
                "hi": "दिखने वाले लक्षण बताएं",
                "mr": "दिसणारी लक्षणे सांगा",
            }.get(lang_code, "Describe visible symptoms")
            selected_crop = st.selectbox(
                crop_label,
                crop_labels,
                index=None,
                placeholder=crop_label,
            )
            growth_stage = st.text_input(growth_label)
            symptoms_text = st.text_area(symptoms_label)
            img_file = st.file_uploader("पानाचा फोटो निवडा (Select Leaf Photo)", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
            if img_file:
                st.image(img_file, width=350, caption="📸 अपलोडेड फोटो")
                if st.button("🔍 रोग तपासा (Check Disease)", type="primary", use_container_width=True):
                    with st.spinner("तपासणी चालू आहे..."):
                        res = analyze_crop_leaf(
                            img_file,
                            gemini_api_key,
                            crop_name=selected_crop,
                            symptoms_text=symptoms_text,
                            growth_stage=growth_stage,
                            region=f"{selected_district}, {selected_state}",
                            lang_code=lang_code,
                        )
                        st.markdown(res['diagnosis'])

        elif selected_action == "Weather Advisory":
            st.markdown(f"### {selected_district} - {'आजचा हवामान अंदाज' if is_marathi else 'Weather Forecast'}")
            location = INDIAN_LOCATIONS[selected_state]
            forecast = get_weather_forecast(location["lat"], location["lon"])
            advisories = generate_weather_advisory(forecast, lang_code)
            for adv in advisories:
                adv_color = "#2e7d32" if adv.get('urgency') == 'Low' else "#f57c00" if adv.get('urgency') == 'Medium' else "#e53935"
                st.markdown(f"""
                <div style="background: #fff8e1; border-left: 4px solid {adv_color};
                            border-radius: 12px; padding: 14px 16px; margin-bottom: 10px;
                            box-shadow: 0 2px 6px rgba(0,0,0,0.05);">
                    <b style="color: {adv_color}; font-size: 1rem;">🔔 {adv['title']}</b><br>
                    <small style="color: #333;">{adv['message']}</small>
                </div>
                """, unsafe_allow_html=True)

            # Weather table
            if forecast:
                df_weather = pd.DataFrame(forecast)
                st.dataframe(df_weather, use_container_width=True, column_config={
                    "time": "वेळ",
                    "temperature": "तापमान (°C)",
                    "condition": "स्थिती",
                    "rainfall": "पावस (mm)"
                })

        elif selected_action == "Mandi Prices":
            st.markdown(f"### {'आजचे बाजारभाव (₹ प्रति क्विंटल)' if is_marathi else 'Today Mandi Market Prices (₹/Quintal)'}")
            # Show multiple crops, not just wheat
            from data.crops_database import get_maharashtra_crop_ids
            crops = get_maharashtra_crop_ids()
            for crop in crops[:6]:
                df_p = get_mandi_price_history(crop)
                if not df_p.empty:
                    st.caption(f"🌾 {crop.upper()}")
                    st.dataframe(df_tail(df_p, 3), use_container_width=True)
                    st.markdown("")

        elif selected_action == "Krishi-Sarthi Bot":
            render_krishisarthi_bot(t, lang_code, usr, gemini_api_key)

        else:
            st.info(copy["empty"])

def render_krishisarthi_bot(t, lang_code, usr, gemini_api_key):
    """Krishi-Sarthi bot section with improved farmer-friendly UI"""
    is_marathi = (lang_code == 'mr')
    user_id = usr.get('id', 1)
    session_id = "easy_mode_session"

    st.markdown(f"### {'कृषी-सारथी व्हॉट्सॲप बॉट (आवाज किंवा मजकूर)' if is_marathi else 'Krishi-Sarthi Voice / Text Assistant'}")

    chat_history = load_chat_history(user_id, session_id)
    if not chat_history:
        # Friendly greeting in user's language
        greetings = {
            "mr": "नमस्कार शेतकरी बंधू! मी कृषी-सारथी आहे. तुम्हाला काय सल्ला चाहीये?",
            "hi": "नमस्ते किसान भाई! मैं कृषी-सारथी हूँ। क्या मदद करूं?",
            "en": "Hello Farmer! I'm Krishi-Sarthi. How can I help you today?"
        }
        save_chat_message(user_id, session_id, "assistant", greetings.get(lang_code, greetings["en"]))
        chat_history = load_chat_history(user_id, session_id)

    # Enhanced touch-friendly action buttons
    action_col1, action_col2 = st.columns([1, 1], gap="large")

    with action_col1:
        if st.button("🎤 Voice Query", use_container_width=True, type="secondary"):
            # Simulated voice query based on common farmer questions
            voice_questions = [
                "गेहू में पीला रतुआ लग रहा है क्या करूँ?",
                "आज बारिश होनेवारी आहे का?",
                "आजचे बाजार भाव कोणते?",
                "तोमॅटोचा रोग का होऊ लागतो?"
            ]
            import random
            q = random.choice(voice_questions)
            save_chat_message(user_id, session_id, "user", q + " (Voice Audio Note 🎙️)")
            reply = get_krishisarthi_response(q, lang_code)
            save_chat_message(user_id, session_id, "assistant", reply)
            st.rerun()

    with action_col2:
        if st.button("💬 Text Question", use_container_width=True, type="secondary"):
            st.session_state['show_bot_input'] = True

    # Text input area - expanded for touch
    show_input = st.session_state.get('show_bot_input', False)
    user_q = ""
    if show_input:
        user_q = st.text_input("तुमचा प्रश्न लिहाा...", key="farmer_bot_text_input",
                               placeholder="उदा. माझ्या टोमॅटो पिकावर करपा आला आहे, कोणते औषध फवारावे?",
                               label_visibility="collapsed")

    if st.session_state.get('show_bot_input', False):
        if st.button("❌ बन्द करा", key="close_bot_input", help="Close input"):
            st.session_state['show_bot_input'] = False
            st.rerun()

    if user_q:
        save_chat_message(user_id, session_id, "user", user_q)
        with st.spinner("सल्ला मिळणे..."):
            reply = get_krishisarthi_response(user_q, lang_code)
        save_chat_message(user_id, session_id, "assistant", reply)
        st.session_state['show_bot_input'] = False
        st.rerun()

    # Display chat history with farmer-friendly cards
    st.markdown("---")
    st.markdown(f"### {'वार्ता इतिहास (Chat History)' if is_marathi else 'Conversation History'}")

    render_recent_chat_history(
        load_chat_history(user_id, session_id),
        farmer_label="👨‍🌾 शेतकरी (Farmer)",
        assistant_label="🤖 कृषी-सारथी (Krishi-Sarthi)",
        assistant_background="#e3f2fd",
        assistant_border="#1565c0",
    )


def df_tail(df, n=3):
    """Helper to get last n rows"""
    return df.tail(n).reset_index(drop=True)