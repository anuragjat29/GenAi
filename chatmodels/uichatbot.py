import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()

st.set_page_config(page_title="Mode-Based AI Chatbot", page_icon="🤖")
st.title("🤖 Welcome to my Application")

@st.cache_resource
def get_llm():
    return ChatMistralAI(model="mistral-small-latest")

llm = get_llm()

with st.sidebar:
    st.write("### Choose your Mode")
    mode = st.radio("Options:", ["Anger", "Sad", "Funny"], index=2)
    
    if st.button("Apply Mode & Restart Chat"):
        st.session_state.messages = [SystemMessage(content=f"You are {mode} AI")]
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=f"You are {mode} AI")]

for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

if prompt := st.chat_input("You:"):
    with st.chat_message("user"):
        st.markdown(prompt)
    
    st.session_state.messages.append(HumanMessage(content=prompt))

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = llm.invoke(st.session_state.messages)
            st.markdown(response.content)
    
    st.session_state.messages.append(AIMessage(content=response.content))