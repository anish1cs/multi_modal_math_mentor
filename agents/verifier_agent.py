import json
import re
from tools.llm_groq import call_llm
from tools.text_utils import truncate_text

SYSTEM = """
You are a strict math verifier.
Check correctness and edge cases.
Return ONLY valid JSON.
"""

def _extract_json(text):
    try:
        return json.loads(text)
    except:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
        raise

def verify(problem, solution):
    # 🔽 Reduce prompt size drastically
    problem_short = truncate_text(problem, 500)
    solution_short = truncate_text(solution, 800)

    prompt = f"""
Problem:
{problem_short}

Proposed Answer:
{solution_short}

Return JSON only:
{{
  "confidence": 0.0,
  "issues": []
}}
"""

    try:
        raw = call_llm(SYSTEM, prompt)
        return _extract_json(raw)

    except Exception:
        # Graceful fallback → HITL
        return {
            "confidence": 0.4,
            "issues": ["Verification skipped due to size or rate limit"]
        }
