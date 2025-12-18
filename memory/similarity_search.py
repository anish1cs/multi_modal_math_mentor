def find_similar(problem, memory):
    for item in memory:
        if problem in item["problem"]["problem_text"]:
            return item
    return None
