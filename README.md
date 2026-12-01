# 💬 OpenAI Multimodal Chatbot Suite

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-412991?logo=openai&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-agents-1C3C3C)

A set of ChatGPT-style assistants built on the OpenAI API. It covers **vision (image + text) chat**, **conversation-memory strategies**, a **web-search agent**, and **document Q&A**.

## Apps

| App | File | What it does |
|---|---|---|
| **Vision chatbot** | `vision_chatbot.py` | Chat with optional image attachments (base64 → `gpt-4o-mini` vision). Lets you pick a **memory strategy**: full history, summarize every 5 messages (cost control), or user-messages only |
| **Multipage assistant: Chatbot** | `multipage_app/Chatbot.py` | Streaming-style chat with session history |
| **Multipage assistant: Chat with Search** | `multipage_app/pages/1_Chat_with_Search.py` | LangChain ReAct agent + DuckDuckGo search tool, with live reasoning shown via `StreamlitCallbackHandler` |
| **Multipage assistant: File Q&A** | `multipage_app/pages/2_File_QA.py` | Upload a `.txt`/`.md` article and ask questions about it |
| **API basics notebook** | `notebooks/openai_api_basics.ipynb` | Completions vs chat, image input, a console chat loop with history, and notes on memory/cost trade-offs |

## Setup

```bash
git clone https://github.com/ahmedashrafabdeltawab/Openai-Chatbot.git
cd Openai-Chatbot
pip install -r requirements.txt
cp .env.example .env               # OPENAI_API_KEY for vision_chatbot.py
```

## Run

```bash
streamlit run vision_chatbot.py
streamlit run multipage_app/Chatbot.py     # the key is entered in the sidebar
```

## Design notes

- **Memory vs cost:** sending the full history is the most accurate but costs the most tokens. Periodic summarization keeps the context short, and "user-only" is the cheapest option.
- Keys are never stored in code. They come from `.env` or the sidebar input.

## Author

**Ahmed Ashraf AbdelTawab**, AI Engineer · [LinkedIn](https://www.linkedin.com/in/ahmed-ashraf-aa00b5304) · [Kaggle](https://www.kaggle.com/ahmedashraf299)

MIT License.
