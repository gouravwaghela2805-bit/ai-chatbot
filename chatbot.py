"""
AI Chatbot using OpenAI API + Streamlit
Author: Gourav Waghela

A simple conversational chatbot that answers user questions using an LLM.
Run with: streamlit run chatbot.py
"""

import streamlit as st
from openai import OpenAI
import os

# ---- CONFIG ----
# Set your API key as an environment variable:
#   Windows (cmd):  set OPENAI_API_KEY=your_key_here
#   Mac/Linux:      export OPENAI_API_KEY=your_key_here
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot")
st.caption("A simple LLM-powered chatbot built with Python + OpenAI API")

# ---- SESSION STATE (keeps chat history during the session) ----
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful, friendly assistant."}
    ]

# ---- DISPLAY CHAT HISTORY ----
for msg in st.session_state.messages[1:]:  # skip system message
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---- USER INPUT ----
user_input = st.chat_input("Ask me anything...")

if user_input:
    # show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state.messages,
            )
            reply = response.choices[0].message.content
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
