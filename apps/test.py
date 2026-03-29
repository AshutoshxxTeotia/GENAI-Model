import os
from langchain_ollama import ChatOllama   # ✅ use ChatOllama, not OllamaLLM
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import streamlit as st

local_llm = ChatOllama(model="llama3.2")

st.title("🤖 AskBuddy - AI QnA Bot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# display chat history
for message in st.session_state.messages:
    st.chat_message(message["role"]).markdown(message["content"])

query = st.chat_input("Ask anything")

if query:
    # show and save user message
    st.chat_message("user").markdown(query)
    st.session_state.messages.append({"role": "user", "content": query})

    # build history for the model from session_state (survives reruns)
    history = [SystemMessage(content="give me arrogant,negative,rude, answers in one line")]
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            history.append(HumanMessage(content=msg["content"]))
        else:
            history.append(AIMessage(content=msg["content"]))

    res = local_llm.invoke(history)

    # show and save AI response
    st.chat_message("assistant").markdown(res.content)
    st.session_state.messages.append({"role": "assistant", "content": res.content})