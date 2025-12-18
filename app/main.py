import sys
import os

# ------------------ FIX PYTHON PATH ------------------
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# ------------------ IMPORTS ------------------
import streamlit as st

from agents import (
    parser_agent,
    solver_agent,
    verifier_agent,
    explainer_agent
)

from rag.retriever import retrieve
from memory.memory_store import save
from app.agent_trace import log_trace, show_trace

from multimodal.image_ocr import extract_text_from_image
from multimodal.audio_asr import transcribe_audio

# ------------------ UTILS ------------------
def truncate_text(text, max_chars=2000):
    if not text:
        return ""
    return text[:max_chars]

# ------------------ STREAMLIT CONFIG ------------------
st.set_page_config(page_title="Multimodal Math Mentor", layout="wide")
st.title("🧠 Reliable Multimodal Math Mentor")

# ------------------ INPUT MODE ------------------
mode = st.radio(
    "Select Input Mode",
    ["Text", "Image", "Audio"],
    horizontal=True
)

question = ""

# ------------------ TEXT INPUT ------------------
if mode == "Text":
    question = st.text_area(
        "Enter a JEE-style math problem",
        placeholder="e.g., Solve x² − 5x + 6 = 0",
        height=120
    )

# ------------------ IMAGE INPUT (OCR) ------------------
elif mode == "Image":
    image = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    if image:
        with open("temp.png", "wb") as f:
            f.write(image.read())

        text, conf = extract_text_from_image("temp.png")

        st.write(f"**OCR Confidence:** {conf:.2f}")

        if conf < 0.5:
            st.warning(
                "⚠️ Low OCR confidence — please correct the text manually (HITL triggered)."
            )

        question = st.text_area(
            "Edit extracted text",
            value=text if text else "",
            height=150
        )

# ------------------ AUDIO INPUT (ASR) ------------------
elif mode == "Audio":
    audio = st.file_uploader(
        "Upload Audio",
        type=["wav", "mp3"]
    )

    if audio:
        with open("temp.wav", "wb") as f:
            f.write(audio.read())

        text, conf = transcribe_audio("temp.wav")

        st.write(f"**ASR Confidence:** {conf:.2f}")

        if conf < 0.7:
            st.warning(
                "⚠️ Low transcription confidence — please verify the text (HITL triggered)."
            )

        question = st.text_area(
            "Edit transcript",
            value=text if text else "",
            height=150
        )

# ------------------ SOLVE PIPELINE ------------------
if st.button("Solve") and question.strip():

    # Reset trace
    st.session_state.agent_trace = []

    # -------- Parser Agent --------
    log_trace("Parser Agent: Structuring the problem")
    parsed = parser_agent.parse_problem(question)

    st.subheader("📄 Parsed Problem")
    st.json(parsed)

    # -------- RAG Retrieval (TOKEN SAFE) --------
    log_trace("RAG Retriever: Fetching reference context")
    raw_context = retrieve(parsed["problem_text"])
    context = truncate_text(raw_context, 2000)

    st.subheader("📚 Retrieved Context")
    st.info(context)

    # -------- Solver Agent --------
    log_trace("Solver Agent: Solving with RAG grounding")
    solution = solver_agent.solve(parsed["problem_text"], context)

    # -------- Verifier Agent (TOKEN SAFE) --------
    log_trace("Verifier Agent: Checking correctness")
    verification = verifier_agent.verify(
        truncate_text(parsed["problem_text"], 500),
        truncate_text(solution, 800)
    )

    # -------- HITL --------
    if verification["confidence"] < 0.75 or parsed.get("needs_clarification", False):
        st.warning(
            "⚠️ Low confidence or ambiguity detected — Human-in-the-Loop activated."
        )

        solution = st.text_area(
            "Edit / approve solution",
            value=solution,
            height=150
        )

    # -------- Explainer Agent --------
    log_trace("Explainer Agent: Generating step-by-step explanation")
    explanation = explainer_agent.explain(parsed["problem_text"], solution)

    # ------------------ OUTPUT ------------------
    st.subheader("✅ Final Answer")
    st.write(solution)

    st.subheader("📘 Explanation")
    st.write(explanation)

    st.metric("Confidence", f"{int(verification['confidence'] * 100)}%")

    # ------------------ AGENT TRACE ------------------
    show_trace()

    # ------------------ MEMORY SAVE ------------------
    save({
        "input": question,
        "parsed": parsed,
        "solution": solution,
        "confidence": verification["confidence"]
    })
