import streamlit as st
from langchain_ollama import ChatOllama
st.set_page_config(
    page_title="Generative AI ChatBot",
    page_icon="🤖",
    layout="centered"
)
st.title("💬 GenerativeAI ChatBot")
if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
llm=ChatOllama(
    model='llama3.1',
    temperature=0.0
)
user_prompt=st.chat_input("Ask me anything")
if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role":"user","content":user_prompt})
    response=llm.invoke(input=[{
        "role":"system",
        "content":"You are a helpful chat assistant"
    },*st.session_state.chat_history])
    assistant_response=response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})
    with st.chat_message("assistant"):
        st.markdown(assistant_response)

