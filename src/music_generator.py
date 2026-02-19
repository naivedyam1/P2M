import base64
import os
import google.auth
import google.auth.transport.requests
from dotenv import load_dotenv
import requests as http_requests


MODELS = ["lyria-3-preview"]


def _call_predict(model: str, prompt: str, project: str, location: str, token: str) -> dict:
    url = (
        f"https://{location}-aiplatform.googleapis.com/v1/"
        f"projects/{project}/locations/{location}/"
        f"publishers/google/models/{model}:predict"
    )

    payload = {
        "instances": [{"prompt": prompt}],
        "parameters": {"duration_seconds": 30, "sample_count": 1},
    }

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }

    print(f"[Lyria] Trying {model}:predict ({len(prompt)} chars)...")
    response = http_requests.post(url, headers=headers, json=payload, timeout=120)

    if response.status_code != 200:
        error_msg = response.json().get("error", {}).get("message", response.text)
        raise Exception(f"{response.status_code} {error_msg}")

    return response.json()


def generate_music(lyrics: str, music_prompt: str) -> bytes:
    load_dotenv()

    project = os.getenv("GCP_PROJECT", "mycptrainer-prod")
    location = os.getenv("GCP_LOCATION", "us-central1")

    credentials, _ = google.auth.default()
    credentials.refresh(google.auth.transport.requests.Request())
    access_token = credentials.token

    stanzas = [s.strip() for s in lyrics.split("\n\n") if s.strip()]
    short_lyrics = "\n\n".join(stanzas[:2])

    prefix = "Sing these lyrics naturally with the music:\n"
    combined_prompt = f"{music_prompt}. {prefix}{short_lyrics}"

    if len(combined_prompt) > 1950:
        combined_prompt = combined_prompt[:1950]

    last_error = None
    for model in MODELS:
        try:
            result = _call_predict(model, combined_prompt, project, location, access_token)

            predictions = result.get("predictions", [])
            if not predictions:
                raise Exception("No predictions returned")

            audio_b64 = predictions[0].get("bytesBase64Encoded") or predictions[0].get("audio", "")
            if not audio_b64:
                for key in predictions[0]:
                    if isinstance(predictions[0][key], str) and len(predictions[0][key]) > 1000:
                        audio_b64 = predictions[0][key]
                        break

            if not audio_b64:
                raise Exception(f"No audio in response. Keys: {list(predictions[0].keys())}")

            audio_bytes = base64.b64decode(audio_b64)
            print(f"[Lyria] {model} succeeded — {len(audio_bytes)} bytes of audio")
            return audio_bytes

        except Exception as e:
            last_error = e
            print(f"[Lyria] {model} failed: {str(e)[:120]}")
            continue

    raise Exception(f"All Lyria models failed. Last error: {last_error}")
