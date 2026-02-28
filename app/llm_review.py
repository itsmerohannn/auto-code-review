'''LLM Review Module'''
import os
from typing import Dict

# Works with OpenAI-compatible API keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def llm_review(code: str) -> Dict:
    """
    Placeholder LLM review.
    Replace with real API call if key available.
    """
    if not OPENAI_API_KEY:
        return {"llm_review": "LLM review skipped (no API key)."}

    # You can later plug real OpenAI call here
    return {"llm_review": "LLM analysis would appear here."}