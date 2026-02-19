from google import genai


def analyze_emotions(client: genai.Client, lyrics: str) -> str:
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=(
            "You are a world-class literary analyst and emotions expert. "
            "Analyze the following song lyrics/poem deeply and describe the emotions "
            "in extremely vivid and descriptive detail. Cover:\n"
            "- The overall emotional arc and journey\n"
            "- The dominant moods and feelings (e.g., melancholy, euphoria, longing, rage)\n"
            "- Subtle underlying emotions and tensions\n"
            "- The emotional intensity and how it shifts throughout\n"
            "- The imagery and sensory feelings evoked\n\n"
            "Be very descriptive and poetic in your analysis. "
            "Do NOT summarize the lyrics, focus purely on the emotional landscape.\n\n"
            f"LYRICS:\n{lyrics}"
        )
    )

    return response.text.strip()
