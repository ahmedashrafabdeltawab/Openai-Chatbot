import streamlit as st 
from openai import OpenAI 

with st.sidebar:
    open_ai_key = st.text_input("OpenAI API KEY" , key="chatbot_api_key" , type="password")
    "[GET AN OPENAI API KEY](https://openai.com/)"

st.title("File Q&A with OpenAI")
uploaded_file = st.file_uploader("Upload an article" , type=["txt","md"])

question = st.text_input(
    "Ask Something about the article",
    placeholder="Can You Give Me A Short Summary ? "
)

if uploaded_file and question and not open_ai_key : 
    st.info("Please add Open AI Key")

if uploaded_file and question and open_ai_key : 
    article = uploaded_file.read().decode()         #decoding convert char
    messages = [
        {"role":"system", "content":"you are a helpful assistant for answering questions based on uploaded article"},
        {"role":"user" , "content":f"Here is an article {article}\n\n\n Question{question}"}
        
    ]

    client = OpenAI(api_key=open_ai_key)
    try:
        response = client.chat.completions.create(
                model = "gpt-4o-mini",
                messages=messages
            )
        st.write("#### Answer")
        st.write(response.choices[0].message.content)
    except Exception as e:
        st.error(f"an error occured:{e}")
