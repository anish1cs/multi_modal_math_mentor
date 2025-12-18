import json
import re
from tools.llm_groq import call_llm

SYSTEM = """
You are a math parser.
You MUST return ONLY valid JSON.
No explanations. No markdown.
"""

def _extract_json(text: str):
    """
    Safely extract JSON object from LLM output.
    """
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # Try to extract JSON substring
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
        raise

def parse_problem(text):
    prompt = f"""
Convert the following math problem into STRICT JSON.

Text:
{text}

Format:
{{
  "problem_text": "",
  "topic": "",
  "variables": [],
  "constraints": [],
  "needs_clarification": false
}}
"""

    raw_output = call_llm(SYSTEM, prompt)

    try:
        return _extract_json(raw_output)

    except Exception:
        # 🔁 Graceful fallback → HITL
        return {
            "problem_text": text,
            "topic": "unknown",
            "variables": [],
            "constraints": [],
            "needs_clarification": True
        }
