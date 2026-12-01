from openai import OpenAI
import streamlit as st 

with st.sidebar:
    open_ai_key = st.text_input("OpenAI API KEY" , key="chatbot_api_key" , type="password")
    "[GET AN OPENAI API KEY](https://openai.com/)"

st.title("Chatbot")
st.caption("Chatbot Powerd by OpenAI")

if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role":"assistant" , "content":"How Can I Help You ?"}]

for msg in st.session_state.messages:
    st.chat_message(msg["assistant"]).write(msg["content"])

if prompt := st.chat_input():
    if not open_ai_key:
        st.info("Please add openai key")
        st.stop()
    client = OpenAI(api_key=open_ai_key)
    st.session_state.messages.append({"role":"user" , "content":prompt})
    st.chat_message("user").write(prompt)
    response = client.chat.completions.create(
        model = "gpt-4o-mini", 
        messages=st.session_state.messages
    )
    msg = response.choices[0].message.content
    st.session_state.append({"role":"assistant" , "content":msg})
    st.chat_message("assistant").write(msg)