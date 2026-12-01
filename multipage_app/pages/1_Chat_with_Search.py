import streamlit as st 
from langchain.agents import initialize_agent,AgentType
from langchain.callbacks import StreamlitCallbackHandler
from langchain.chat_models import ChatOpenAI 
from langchain.tools import DuckDuckGoSearchRun # browser 

with st.sidebar():
    open_ai_key = st.text_input("OpenAI API KEY" , key="chatbot_api_key" , type="password")
    "[GET AN OPENAI API KEY](https://openai.com/)"

st.title("LangChain -Deep Think with Search")

if "messages" not in st.session_state:
    st.session_state["messages"] = [{
        "role":"assistant",
        "content":"Hi , Iam a chatbot who can search and think deeply , ask me anything"
    }]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input(placeholder="who won the woman trophy for running ? "):
    st.session_state.messages.append({"role":"user" , "content":prompt})
    st.chat_message("user").write(prompt)

    if not open_ai_key:
        st.info("Please add Open AI Key")
        st.stop()
    search = DuckDuckGoSearchRun(name="Search")
    llm=ChatOpenAI(model_name="gpt-4o-mini" ,openai_api_key=open_ai_key , streaming=True)
    agent_instructions = ("Act as an expert Ai researcher. for each user question reason step by step"
                       "Use web search to retrive facts, aggregate search results , analyze it deeply"
                       "and give a comprehensive answer with reasoning and citation of evidence")
    
    search_agent = initialize_agent([search],llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                                    handel_parsing_errors=True,
                                    verbos=True,
                                    agent_kwargs={"system_message":agent_instructions})
    with st.chat_message("assistant"):
        st_cb = StreamlitCallbackHandler(st.container(),expand_new_thoughts=False)
        response = search_agent.run(st.session_state.messages , callbacks=[st_cb])
        st.session_state.messages.append({"role":"assistant" , "content":response})
        st.write(response)

