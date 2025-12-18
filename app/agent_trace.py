import streamlit as st

def log_trace(step):
    if "agent_trace" not in st.session_state:
        st.session_state.agent_trace = []
    st.session_state.agent_trace.append(step)

def show_trace():
    st.subheader("🧩 Agent Trace")
    for step in st.session_state.get("agent_trace", []):
        st.write("•", step)
