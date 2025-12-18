def route(parsed):
    topic = parsed["topic"].lower()
    if "algebra" in topic:
        return "ALGEBRA"
    if "probability" in topic:
        return "PROBABILITY"
    if "calculus" in topic:
        return "CALCULUS"
    return "GENERAL"
