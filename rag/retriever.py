import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KB_PATH = os.path.join(BASE_DIR, "knowledge_base.txt")

def retrieve(query):
    if not os.path.exists(KB_PATH):
        return "No reference material available."

    with open(KB_PATH, "r", encoding="utf-8") as f:
        kb = f.read()

    query_lower = query.lower()

    if "derivative" in query_lower or "dx" in query_lower:
        return _extract_section(kb, "Derivative Rules")

    if "x^2" in query_lower or "quadratic" in query_lower:
        return _extract_section(kb, "Quadratic Formula")

    return kb  # fallback


def _extract_section(kb, heading):
    lines = kb.splitlines()
    section = []
    capture = False

    for line in lines:
        if heading.lower() in line.lower():
            capture = True
        elif capture and line.strip() == "":
            break

        if capture:
            section.append(line)

    return "\n".join(section) if section else kb
