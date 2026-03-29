import os
from langchain_ollama import ChatOllama   # ✅ use ChatOllama, not OllamaLLM
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import streamlit as st
from pydantic import BaseModel, Field

class ResponseStructure(BaseModel):
    name:str = Field(description = "name of person")
    email:str = Field(description = "email of person")
    age:str = Field(description = "age of person")
    
   

local_llm = ChatOllama(model="llama3.2")

llm_chunking = ChatOllama(model="llama3.2", streaming = True)
structured_llm = local_llm.with_structured_output(ResponseStructure)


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
    #history = [SystemMessage(content="give me answers in one line")]
    history = []
    for msg in st.session_state.messages:
        if msg["role"] == "user":   
            history.append(HumanMessage(content=msg["content"]))
        else:
            history.append(AIMessage(content=msg["content"]))

    res = local_llm.invoke(history)
     
    question = "explain java in few lines"
    response_llm_chunking = llm_chunking.stream(question)
    for chunk in response_llm_chunking:
        print(chunk.content, end="")
    
    print("\n")
    struc_res = structured_llm.invoke("give me a random person information")
    print(struc_res)
    print(type(struc_res)) 

    # show and save AI response
    st.chat_message("assistant").markdown(res.content)
    st.session_state.messages.append({"role": "assistant", "content": res.content})