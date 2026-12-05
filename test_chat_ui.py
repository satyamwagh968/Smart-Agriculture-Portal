from modules import chat_ui


def test_recent_chat_history_shows_last_five_newest_first(monkeypatch):
    rendered = {}
    monkeypatch.setattr(
        chat_ui.st.components.v1,
        "html",
        lambda content, **kwargs: rendered.update(content=content, **kwargs),
    )
    history = [
        {"role": "user", "content": f"message {number}"}
        for number in range(1, 8)
    ]

    chat_ui.render_recent_chat_history(history)

    content = rendered["content"]
    positions = [content.index(f"message {number}") for number in range(3, 8)]
    assert positions == sorted(positions, reverse=True)
    assert "message 2" not in content
    assert "message 1" not in content
    assert "scrollTop = 0" in content
