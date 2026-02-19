import asyncio
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response, JSONResponse

from src.client import get_client
from src.lyrics_agent import extract_lyrics
from src.emotions_agent import analyze_emotions
from src.music_prompt_agent import craft_music_prompt
from src.music_generator import generate_music

app = FastAPI(title="Poem to Music Agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/generate")
async def generate(file: UploadFile = File(...)):
    try:
        client = get_client()
        image_bytes = await file.read()

        lyrics = extract_lyrics(client, image_bytes)

        emotions = analyze_emotions(client, lyrics)

        music_prompt = craft_music_prompt(client, emotions)

        audio_bytes = generate_music(lyrics, music_prompt)

        return Response(
            content=audio_bytes,
            media_type="audio/wav",
            headers={
                "Content-Disposition": "attachment; filename=poem_music.wav",
            }
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)},
        )


@app.post("/extract-lyrics")
async def extract_lyrics_endpoint(file: UploadFile = File(...)):
    try:
        client = get_client()
        image_bytes = await file.read()
        lyrics = extract_lyrics(client, image_bytes)
        return {"lyrics": lyrics}
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)},
        )


@app.get("/health")
async def health():
    return {"status": "ok"}
