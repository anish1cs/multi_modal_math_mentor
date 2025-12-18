from tools.llm_groq import call_llm

SYSTEM = "You solve JEE-level math problems using given context."

def solve(problem, context):
    prompt = f"""
Problem:
{problem}

Reference:
{context}

Solve step-by-step.
"""
    return call_llm(SYSTEM, prompt)
