from dotenv import load_dotenv
load_dotenv() 

from langchain_groq import ChatGroq
import streamlit as st
llm = ChatGroq(model="openai/gpt-oss-20b")

st.title("🤖 Ask Buddy - QNA ChatBot")
st.markdown("My ChatBot With LangChain And Groq !")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

query = st.chat_input("Enter your question here...")
if query:
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("User").markdown(query)
    res = llm.invoke(query)
    st.chat_message("Ai").markdown(res.content)
    st.session_state.messages.append({"role": "assistant", "content": res.content})