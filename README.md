🧠 Reliable Multimodal Math Mentor

(RAG + Multi-Agent + HITL + Memory)

📌 Overview

This project implements a reliable, agentic AI Math Mentor capable of solving JEE-style math problems with step-by-step explanations.
The system is designed with robustness, transparency, and learning over time as first-class goals.

Unlike simple LLM wrappers, this application focuses on:

Structured parsing

Retrieval-Augmented Generation (RAG)

Multi-agent orchestration

Human-in-the-Loop (HITL)

Memory-based self-learning

Multimodal inputs (Text, Image, Audio)

The app is built using Python + Streamlit and integrates Groq LLMs, OCR, ASR, and a modular agent architecture.

🎯 Objective

To build an end-to-end AI system that can:

Accept math problems via text, image, or audio

Parse raw inputs into a structured mathematical representation

Retrieve relevant mathematical knowledge using RAG

Solve problems reliably using LLM + tools

Verify correctness and detect uncertainty

Explain solutions in a student-friendly way

Improve over time using feedback and memory

Remain robust under ambiguity and low-confidence inputs

📚 Supported Math Scope

Algebra

Probability

Basic Calculus

Limits

Derivatives

Simple optimization

Linear Algebra (basics)

Difficulty level: JEE-style (not Olympiad)

🏗️ System Architecture
High-Level Flow
User Input (Text / Image / Audio)
        ↓
Multimodal Parsing (OCR / ASR / Text)
        ↓
Parser Agent (Structured JSON)
        ↓
Intent Router + RAG Retrieval
        ↓
Solver Agent
        ↓
Verifier Agent
        ↓
Explainer Agent
        ↓
Final Answer + Explanation
        ↓
Memory Storage & Feedback

🧩 Key Components
1️⃣ Multimodal Input Handling
✅ Text Input

Directly entered via UI

Used as baseline input mode

✅ Image Input (OCR)

Uses PaddleOCR

Includes image preprocessing:

Grayscale conversion

Noise removal

Adaptive thresholding

Displays OCR confidence

Triggers HITL if confidence is low

✅ Audio Input (ASR)

Uses Whisper

Converts speech → text

Handles math-specific phrasing

Displays transcription confidence

Triggers HITL when confidence is low

2️⃣ Parser Agent

The Parser Agent converts raw input into a structured format:

{
  "problem_text": "...",
  "topic": "algebra",
  "variables": ["x"],
  "constraints": [],
  "needs_clarification": false
}


Responsibilities:

Clean OCR / ASR noise

Identify missing or ambiguous information

Classify math topic

Trigger HITL when clarity is insufficient

Defensive JSON parsing is implemented to avoid crashes from malformed LLM output.

3️⃣ RAG Pipeline
Knowledge Base

A curated math knowledge base containing:

Formulas and identities

Solution templates

Common mistakes

Domain constraints

Retrieval Strategy

Lightweight topic-aware retrieval (baseline)

Context size is explicitly limited to prevent token overflow

Retrieved context is shown transparently in the UI

No hallucinated citations are shown when retrieval fails.

4️⃣ Multi-Agent System
Agent	Responsibility
Parser Agent	Raw input → structured math problem
Intent Router	Determines problem category
Solver Agent	Solves problem using RAG + LLM
Verifier Agent	Checks correctness, domain, edge cases
Explainer Agent	Produces step-by-step explanation

Design Principle:
Each agent has a single responsibility, making the system easier to debug, evaluate, and extend.

5️⃣ Verifier & Reliability Layer

The Verifier Agent:

Uses a token-optimized prompt

Evaluates correctness and edge cases

Returns a structured confidence score

Gracefully degrades if token limits are reached

If confidence is low:

Human-in-the-Loop is triggered

User can edit or approve the solution

This prevents hallucinations and silent failures.

6️⃣ Human-in-the-Loop (HITL)

HITL is triggered when:

OCR confidence is low

ASR confidence is low

Parser detects ambiguity

Verifier confidence falls below threshold

User requests re-check

HITL Actions:

User edits extracted text

User corrects or approves solutions

Corrections are logged as learning signals

7️⃣ Memory & Self-Learning

Each interaction stores:

Original input

Parsed problem

Retrieved context

Final solution

Verifier confidence

User feedback

Memory is used to:

Identify similar past problems

Reuse solution patterns

Improve consistency over time

No model retraining is required — pattern reuse is sufficient.

8️⃣ Agent Trace & Transparency

The UI displays an Agent Trace Panel showing:

Which agent ran

In what order

Why each step occurred

This improves:

Debuggability

Trust

Reviewer visibility into system reasoning

🖥️ Application UI

Built using Streamlit, the UI includes:

Input mode selector (Text / Image / Audio)

OCR / ASR preview with editable text

Retrieved context panel

Agent execution trace

Final answer & explanation

Confidence indicator

HITL correction interface

🚀 Deployment

The app is designed for easy deployment on:

Streamlit Cloud

HuggingFace Spaces

Render / Railway

Deployment requires:

Python environment

Groq API key

No advanced DevOps setup

⚙️ Setup Instructions
1️⃣ Clone Repository
git clone <repo-url>
cd math_mentor

2️⃣ Create Virtual Environment
python -m venv .venv
.venv\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Set Environment Variables

Create .env:

GROQ_API_KEY=your_api_key_here

5️⃣ Run App
streamlit run app/main.py

📦 Deliverables Checklist

✅ GitHub Repository

✅ README (this file)

✅ .env.example

✅ Deployed app (Streamlit)

✅ Multimodal demo (Text / Image / Audio)

✅ HITL demonstration

✅ Memory reuse demonstration

✅ Evaluation summary

🧠 Evaluation Summary

Strengths of the system:

Robust multi-agent architecture

Defensive LLM handling

Transparent RAG grounding

Explicit HITL for reliability

Memory-based improvement

Token-safe, production-aware design

🎯 Interview-Ready One-Liner

“I built a reliable, multimodal, agentic math mentor using RAG, HITL, and memory reuse, designed to prioritize correctness, transparency, and long-term learning over raw model output.”

🔮 Future Improvements

FAISS-based semantic RAG

Memory-first retrieval

OCR bounding-box visualization

Adaptive verifier retries

Confidence-aware agent routing