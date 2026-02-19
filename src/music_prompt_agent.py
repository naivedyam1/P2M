from google import genai


def craft_music_prompt(client: genai.Client, emotions: str) -> str:
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=(
            "You are a world-renowned music choreographer, composer, and producer. "
            "Based on the following emotional analysis of a poem/song, craft a detailed "
            "music generation prompt. You must decide:\n\n"
            "1. THEMES: What musical themes would perfectly capture these emotions?\n"
            "2. GENRE & STYLE: What genre and style of music fits best? (e.g., indie folk, "
            "orchestral, lo-fi, jazz, classical, electronic, R&B)\n"
            "3. TEMPO & RHYTHM: What BPM range and rhythm pattern?\n"
            "4. INSTRUMENTS: Exactly which instruments should be used and how? "
            "(e.g., fingerpicked acoustic guitar, soft piano arpeggios, swelling strings)\n"
            "5. VOCAL STYLE: What kind of singing voice? (e.g., breathy female alto, "
            "raspy male tenor, ethereal choir). Should there be one or more singers? "
            "If multiple, describe each voice and their role.\n"
            "6. PRODUCTION: Describe the overall production feel (e.g., intimate bedroom recording, "
            "lush studio production, raw and stripped-back)\n"
            "7. DYNAMICS: How should the music build, crescendo, or fade?\n\n"
            "Output a single, cohesive, descriptive paragraph that could be used directly "
            "as a prompt for an AI music generator. Do NOT use bullet points or numbered lists. "
            "Write it as flowing, descriptive prose.\n\n"
            f"EMOTIONAL ANALYSIS:\n{emotions}"
        )
    )

    return response.text.strip()
