from google import genai


client = None


def get_client():
    global client
    if client is None:
        import os
        from dotenv import load_dotenv
        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment")
        client = genai.Client(api_key=api_key)
    return client
