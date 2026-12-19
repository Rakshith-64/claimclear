import json
import re
from typing import Any, Dict
from google import genai
from google.genai import types
from config import GEMINI_API_KEY, GEMINI_MODEL, SYSTEM_SAFETY_RULES


class BaseAgent:
    def __init__(self, role_instruction: str):
        self.role_instruction = f"{role_instruction}\n\n{SYSTEM_SAFETY_RULES}"

    def call_llm_json(self, prompt: str) -> Dict[str, Any]:
        if not GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY is not set. Add it to your .env file or enable Demo Mode in the sidebar."
            )
        client = genai.Client(api_key=GEMINI_API_KEY)
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=self.role_instruction,
                temperature=0.2,
                response_mime_type="application/json",
            ),
        )
        raw = (response.text or "{}").strip()
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.DOTALL)
        return json.loads(raw)

    def call_llm_text(self, prompt: str) -> str:
        if not GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY is not set. Add it to your .env file or enable Demo Mode in the sidebar."
            )
        client = genai.Client(api_key=GEMINI_API_KEY)
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=self.role_instruction,
                temperature=0.3,
            ),
        )
        return (response.text or "").strip()
