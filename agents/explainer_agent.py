from tools.llm_groq import call_llm

SYSTEM = "You explain math clearly to students."

def explain(problem, solution):
    return call_llm(
        SYSTEM,
        f"Explain this solution clearly:\nProblem: {problem}\nSolution: {solution}"
    )
