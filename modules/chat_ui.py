"""Shared rendering helpers for the Krishi-Sarthi conversation."""

import html

import streamlit as st


def render_recent_chat_history(
    chat_history,
    farmer_label="Farmer",
    assistant_label="Krishi-Sarthi",
    assistant_background="#f1f8e9",
    assistant_border="#2e7d32",
):
    """Render the five newest chat messages first, scrolling to the top."""
    messages = []
    for chat in list(chat_history)[-5:][::-1]:
        content = html.escape(str(chat["content"])).replace("\n", "<br>")
        if chat["role"] == "user":
            messages.append(
                f'<div style="background:#e8f5e9;padding:10px 12px;'
                f'border-radius:10px;margin-bottom:8px;text-align:right;'
                f'color:#1b5e20;"><b>{html.escape(farmer_label)}:</b> {content}</div>'
            )
        else:
            messages.append(
                f'<div style="background:{assistant_background};padding:12px;'
                f'border-radius:10px;margin-bottom:8px;'
                f'border-left:4px solid {assistant_border};color:#1b5e20;">'
                f'<b>{html.escape(assistant_label)}:</b><br>{content}</div>'
            )

    st.components.v1.html(
        f"""
        <style>
            html, body {{ height:100%; margin:0; overflow:hidden; }}
            #chat-messages {{
                height:100%; overflow-y:auto; font-family:Arial,sans-serif;
            }}
        </style>
        <div id="chat-messages">
            {''.join(messages)}
        </div>
        <script>
            window.addEventListener("load", function () {{
                document.getElementById("chat-messages").scrollTop = 0;
            }});
        </script>
        """,
        height=440,
        scrolling=False,
    )
