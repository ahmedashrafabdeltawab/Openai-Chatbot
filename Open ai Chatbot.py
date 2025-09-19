import streamlit as st
from PIL import Image
import openai
import io
import os
import base64
from dotenv import load_dotenv

# --- Setup ---
load_dotenv()
openai.api_key = st.secrets["OPENAI_API_KEY"]
api_key = os.getenv("API_KEY")
client = openai.OpenAI(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("ChatGPT-like Dialog App with Image Attachments")


# --- Helper Function ---
def get_base64_image(image_bytes):
    return base64.b64encode(image_bytes).decode("utf-8")


# akgnag

uploaded_file = st.sidebar.file_uploader("Attach an image (optional)", type=["png", "jpg", "jpeg"])
# --- Input Section ---
with st.container():
    col1, col2 = st.columns([4, 1])

    user_input = st.text_input("Type your message (e.g., 'Describe this image')...", key="user_input")


# --- Options Section ---
st.sidebar.markdown("### Advanced Options")
option = st.sidebar.selectbox("Pass to API:", ["Full chat history", "Summarize every 5 messages", "Only user messages"])

if st.sidebar.button("Clear session"):
    st.session_state.messages = []
    st.rerun()


def add_message(role, content):
    st.session_state.messages.append({"role": role, "content": content})


def summarize_messages(messages):
    summary_prompt = "Summarize the following conversation:\n" + "\n".join(
        [
            f"{m['role'].capitalize()}: {m['content'] if isinstance(m['content'], str) else m['content'][0]['text'] if m['content'] and isinstance(m['content'][0], dict) and m['content'][0]['type']=='text' else ''}"
            for m in messages
        ]
    )
    response = client.chat.completions.create(
        model="gpt-4o-mini-2024-07-18", messages=[{"role": "user", "content": summary_prompt}]
    )
    return response.choices[0].message.content.strip()


# --- Message Handling ---
if st.button("Send"):
    user_content = []
    image_bytes = None

    if user_input:
        user_content.append({"type": "text", "text": user_input})

    if uploaded_file:
        image = Image.open(uploaded_file)
        buf = io.BytesIO()
        image.save(buf, format="PNG")
        image_bytes = buf.getvalue()
        base64_img = get_base64_image(image_bytes)
        user_content.append({"type": "image_url", "image_url": {"url": f"data:image/png;base64,{base64_img}"}})

    if user_content:
        add_message("user", user_content)

        # Prepare messages for API
        def convert_msg(m):
            # For multimodal: content is a list, for text: string
            return {"role": m["role"], "content": m["content"]}

        if option == "Full chat history":
            api_messages = [convert_msg(m) for m in st.session_state.messages]
        elif option == "Summarize every 5 messages":
            if len(st.session_state.messages) >= 5:
                summary = summarize_messages(st.session_state.messages[-5:])
                api_messages = [convert_msg(m) for m in st.session_state.messages[:-5]]
                api_messages.append({"role": "system", "content": summary})
                api_messages.append(convert_msg(st.session_state.messages[-1]))
            else:
                api_messages = [convert_msg(m) for m in st.session_state.messages]
        elif option == "Only user messages":
            api_messages = [convert_msg(m) for m in st.session_state.messages if m["role"] == "user"]

        # Call OpenAI Chat API
        response = client.chat.completions.create(model="gpt-4o-mini-2024-07-18", messages=api_messages)
        bot_reply = response.choices[0].message.content.strip()
        add_message("assistant", bot_reply)
    else:
        st.warning("Please type a message or attach an image.")

# --- Display Chat History as Dialog ---
st.markdown("### Conversation")
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        # Display text and images in the message content
        if isinstance(msg["content"], list):
            for part in msg["content"]:
                if part["type"] == "text":
                    st.markdown(part["text"])
                elif part["type"] == "image_url":
                    # Extract base64 string and display image
                    url = part["image_url"]["url"]
                    if url.startswith("data:image"):
                        b64data = url.split(",")[1]
                        st.image(io.BytesIO(base64.b64decode(b64data)), caption="User Image", width=200)
        elif isinstance(msg["content"], str):
            st.markdown(msg["content"])
