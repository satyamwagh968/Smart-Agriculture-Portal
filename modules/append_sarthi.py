"""Reusable helper for the Krishi-Sarthi bot panel used in the report and app UI."""

from __future__ import annotations

import streamlit as st

from modules.chat_ui import render_recent_chat_history
from modules.krishisarthi import get_krishisarthi_response


def render_krishi_sarthi_tab(t, lang_code):
    """Render a lightweight Krishi-Sarthi WhatsApp-style chat simulator."""
    st.markdown(
        f'<p class="main-header">💬 {t.get("nav_sarthi", "Krishi-Sarthi Bot")}</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="sub-header">Simulated WhatsApp & SMS voice/text assistant for low-bandwidth rural farmers.</p>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("### 📱 Quick Voice / Text Prompts")
        st.markdown("Click any preset query to simulate a WhatsApp message from a farmer:")

        preset_queries = [
            "गेहू में पीला रतुआ लग रहा है क्या करूँ?",
            "धान में ब्लास्ट रोग का उपाय बताओ",
            "टोमॅटो पिकावर करपा रोगासाठी काय करावे?",
            "आज हवामान कसे राहील पाऊस पडेल का?",
            "गहू आणि सोयाबीनचे आजचे बाजारभाव काय आहेत?",
        ]

        selected_preset = None
        for pq in preset_queries:
            if st.button(f"💬 {pq}", key=f"btn_{pq}"):
                selected_preset = pq

    with col2:
        st.markdown("### 🤖 Krishi-Sarthi Chat Simulator")

        if "chat_history" not in st.session_state:
            st.session_state["chat_history"] = [
                {
                    "role": "assistant",
                    "content": "नमस्कार! मी कृषी-सारथी आहे. तुमच्या शेतीविषयी किंवा पिकाविषयी सांगा, मी मदत करेन. (Hello! I am Krishi-Sarthi. How can I assist your farm today?)",
                }
            ]

        if selected_preset:
            st.session_state["chat_history"].append({"role": "user", "content": selected_preset})
            st.session_state["chat_history"].append(
                {"role": "assistant", "content": get_krishisarthi_response(selected_preset, lang_code)}
            )

        user_input = st.text_input("Type your question in Marathi or English...", key="sarthi_input")
        if st.button("Send / पाठवा", key="send_sarthi"):
            if user_input:
                st.session_state["chat_history"].append({"role": "user", "content": user_input})
                st.session_state["chat_history"].append(
                    {"role": "assistant", "content": get_krishisarthi_response(user_input, lang_code)}
                )
                st.rerun()

        render_recent_chat_history(
            st.session_state["chat_history"],
            farmer_label="शेतकरी (Farmer)",
            assistant_label="🤖 कृषी-सारथी (Krishi-Sarthi)",
        )


__all__ = ["render_krishi_sarthi_tab"]
