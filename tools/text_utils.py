def truncate_text(text, max_chars=1500):
    if not text:
        return ""
    return text[:max_chars]
