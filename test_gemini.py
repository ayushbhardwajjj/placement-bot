import os
import time

import httpx
from dotenv import load_dotenv

load_dotenv()
headers = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}
base = "https://generativelanguage.googleapis.com/v1beta"

for model in ["gemini-2.5-flash-lite", "gemini-3.1-flash-lite", "gemini-3.5-flash-lite", "gemini-2.5-flash"]:
    start = time.time()
    try:
        r = httpx.post(
            f"{base}/models/{model}:generateContent",
            headers=headers,
            json={"contents": [{"parts": [{"text": "Say hello in one short sentence."}]}]},
            timeout=40,
        )
        secs = round(time.time() - start, 1)
        text = ""
        if r.status_code == 200:
            text = r.json()["candidates"][0]["content"]["parts"][0].get("text", "")[:60]
        print(f"{model:28} status={r.status_code} seconds={secs} {text}")
    except Exception as e:
        print(f"{model:28} failed after {round(time.time() - start, 1)}s: {type(e).__name__}")