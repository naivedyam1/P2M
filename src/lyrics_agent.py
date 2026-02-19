from google import genai
from PIL import Image
import io


def extract_lyrics(client: genai.Client, image_bytes: bytes) -> str:
    image = Image.open(io.BytesIO(image_bytes))

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            image,
            "Extract all the text/lyrics/poem written in this image exactly as it appears. "
            "Return ONLY the text content, nothing else. No explanations, no formatting markers."
        ]
    )

    return response.text.strip()