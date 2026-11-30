
from utils.groq_client import client, MODEL


def get_chatbot_response(message, conversation_history=None):

    if conversation_history is None:
        conversation_history = []

    messages = [
        {
            "role": "system",
            "content": (
                "You are PromptCraft AI Assistant, a helpful and "
                "friendly AI chatbot. Answer questions clearly, "
                "accurately and in a beginner-friendly manner. "
                "Provide examples whenever useful."
            )
        }
    ]

    # Include previous conversation messages
    for item in conversation_history:
        role = item.get("role")
        content = item.get("content")

        # Support older Gemini-style session history
        if not content and item.get("parts"):
            content = item["parts"][0].get("text")

        if role == "model":
            role = "assistant"

        if role in ("user", "assistant") and content:
            messages.append({
                "role": role,
                "content": content
            })

    messages.append({
        "role": "user",
        "content": message
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_completion_tokens=2048
    )

    chatbot_reply = response.choices[0].message.content

    if not chatbot_reply:
        raise ValueError("Groq returned an empty chatbot response.")

    conversation_history.append({
        "role": "user",
        "content": message
    })

    conversation_history.append({
        "role": "assistant",
        "content": chatbot_reply
    })

    return chatbot_reply, conversation_history
