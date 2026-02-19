# Poem to Music Agent

Transform handwritten poems into musical compositions using AI. Upload a photo of a poem, and the app extracts the text, analyzes its emotions, and generates a song that matches the mood.

## Architecture

```
Image → Lyrics Agent (Gemini 2.5 Flash) → Emotions Agent (Gemini 2.5 Flash-Lite) → Music Prompt Agent (Gemini 2.5 Flash-Lite) → Music Generator (Lyria 3 on Vertex AI)
```

## Setup

### 1. Clone & Install Dependencies

```bash
# Backend
pip install fastapi uvicorn python-dotenv google-genai google-auth requests python-multipart

# Frontend
cd frontend
npm install
```

### 2. Environment Variables

Copy the example and fill in your values:

```bash
cp .env.example .env
```

```env
GEMINI_API_KEY=your_gemini_api_key_here
GCP_PROJECT=your_gcp_project_id
GCP_LOCATION=us-central1
```

- **GEMINI_API_KEY** — Get one from [Google AI Studio](https://aistudio.google.com/apikey)
- **GCP_PROJECT** — Your Google Cloud project ID
- **GCP_LOCATION** — Region for Vertex AI (default: `us-central1`)

### 3. Vertex AI Setup

1. **Create a GCP project** at [console.cloud.google.com](https://console.cloud.google.com)

2. **Enable billing** on the project

3. **Enable the Vertex AI API:**
   ```bash
   gcloud services enable aiplatform.googleapis.com --project=YOUR_PROJECT_ID
   ```

4. **Grant IAM roles** to your account:
   ```bash
   gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
     --member="user:YOUR_EMAIL" \
     --role="roles/aiplatform.user" \
     --condition=None

   gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
     --member="user:YOUR_EMAIL" \
     --role="roles/serviceusage.serviceUsageConsumer" \
     --condition=None
   ```

5. **Authenticate locally:**
   ```bash
   gcloud auth application-default login --project=YOUR_PROJECT_ID
   gcloud auth application-default set-quota-project YOUR_PROJECT_ID
   ```

6. **Check quota** at [Cloud Console → Quotas](https://console.cloud.google.com/iam-admin/quotas):
   - Filter for `base_model:lyria-3-preview`
   - Ensure `Regional online prediction requests` is at least **5 RPM**

### 4. Run the App

```bash
# Terminal 1 — Backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 — Frontend
cd frontend
npm run dev
```

Open **http://localhost:5173** and upload a photo of a handwritten poem.

## Tech Stack

| Component | Technology |
|-----------|-----------|
| OCR / Lyrics | Gemini 2.5 Flash (multimodal) |
| Emotion Analysis | Gemini 2.5 Flash-Lite |
| Music Prompt | Gemini 2.5 Flash-Lite |
| Music Generation | Lyria 3 Preview (Vertex AI) |
| Backend | FastAPI + Python |
| Frontend | React + Vite + TypeScript |
