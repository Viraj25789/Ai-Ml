"""Utilities for converting the UI chat history into LangChain messages."""


def format_chat_history(messages):
    """Convert stored user/assistant messages to LangChain role/content pairs."""

    formatted = []

    for message in messages or []:
        role = message.get("role")
        content = message.get("content", "")

        if not isinstance(content, str) or not content.strip():
            continue

        if role == "user":
            formatted.append(("human", content))
        elif role == "assistant":
            formatted.append(("ai", content))

    return formatted
