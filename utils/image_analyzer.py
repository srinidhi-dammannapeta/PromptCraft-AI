
import base64
from io import BytesIO
from PIL import Image

from utils.groq_client import client


def analyze_image(image_path, question):

    # Open and prepare the uploaded image
    image = Image.open(image_path).convert("RGB")

    # Convert image into JPEG format
    image_buffer = BytesIO()
    image.save(image_buffer, format="JPEG", quality=85)

    # Encode image into Base64
    encoded_image = base64.b64encode(
        image_buffer.getvalue()
    ).decode("utf-8")

    # Send image and question to Groq Vision model
    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": question
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{encoded_image}"
                        }
                    }
                ]
            }
        ],
        max_completion_tokens=2048
    )

    result = response.choices[0].message.content

    if not result:
        raise ValueError("Groq returned an empty image analysis.")

    return result
