
from utils.groq_client import generate_groq_response

try:
    response = generate_groq_response(
        "Write a short paragraph about Artificial Intelligence."
    )

    print("\nGroq API Connection Successful!")
    print("\nGenerated Response:\n")
    print(response)

except Exception as e:
    print("\nGroq API Error:", e)
