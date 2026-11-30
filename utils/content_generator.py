
from utils.groq_client import generate_groq_response


def generate_content(topic, content_type, tone, length):

    prompt = f"""
    Act as a professional content writer.

    Generate a {content_type} about: {topic}

    Writing tone: {tone}
    Content length: {length}

    Requirements:
    1. Use clear and meaningful language.
    2. Organize the content with suitable headings.
    3. Include relevant information.
    4. Avoid unnecessary repetition.
    5. Make the content engaging and useful.
    """

    return generate_groq_response(prompt)
