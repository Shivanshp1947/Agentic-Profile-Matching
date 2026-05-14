import os
import sys

# FIX IMPORT PATH
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

import streamlit as st

from agents.matching_agent import run_agent

st.set_page_config(
    page_title="Agentic Profile Matching",
    layout="wide"
)

# SESSION STATE
if "agent_state" not in st.session_state:
    st.session_state.agent_state = None

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🤖 Agentic Profile Matching")

st.write(
    "LangGraph + RAG + ChromaDB"
)

# DISPLAY CHAT HISTORY
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# USER INPUT
if prompt := st.chat_input(
    "Ask about candidates..."
):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):

        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Processing..."):

            new_state = run_agent(
                prompt,
                st.session_state.agent_state
            )

            st.session_state.agent_state = (
                new_state
            )

            response = (
                new_state["final_report"]
            )

            st.markdown(response)

    st.session_state.messages.append({

        "role": "assistant",

        "content": response
    })