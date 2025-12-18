CONFIDENCE_THRESHOLD = 0.75

def needs_hitl(confidence, clarification):
    return confidence < CONFIDENCE_THRESHOLD or clarification
