"""A small web app with our two agents. Run it with:  streamlit run app.py"""
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_exa import ExaSearchResults
from langchain_groq import ChatGroq

load_dotenv()  # reads the keys from the .env file

# The model both agents use
llm = ChatGroq(model="qwen/qwen3.8-27b", temperature=0)

# Agent 1: expense compliance (no tools)
expense_policy = Path(__file__).parent.joinpath("expense_policy.md").read_text()

compliance_agent = create_agent(
    name="compliance_agent",
    model=llm,
    tools=[],
    system_prompt=(
        "You are a strict corporate compliance assistant. Answer using ONLY the policy below. "
        "Start with ALLOWED, NOT ALLOWED or NEEDS APPROVAL, then give a one-line reason quoting the policy section.\n\n"
        + expense_policy
    ),
)

# Agent 2: web search (one tool)
exa_search = ExaSearchResults(exa_api_key=os.environ["EXA_SEARCH_API_KEY"])


@tool
def search_web(query: str) -> str:
    """Search the web for the latest news and information."""
    results = exa_search.invoke({"query": query, "num_results": 3, "text_contents_options": {"max_characters": 500}})
    return "\n\n".join(f"{page.title}\n{page.url}\n{page.text}" for page in results.results)


web_search_agent = create_agent(
    name="web_search_agent",
    model=llm,
    tools=[search_web],
    system_prompt="You are a news assistant. Always search the web first, then answer in 3 short bullet points with links.",
)

# The page
st.title("My first AI agents")

compliance_tab, web_search_tab = st.tabs(["Expense compliance", "Web search"])

with compliance_tab:
    question = st.text_input("Ask about an expense", "Can I expense a $40 taxi ride to the airport?")
    if st.button("Check", key="compliance_button"):
        with st.spinner("Checking the policy..."):
            answer = compliance_agent.invoke({"messages": [{"role": "user", "content": question}]})
        st.write(answer["messages"][-1].content)

with web_search_tab:
    question = st.text_input("Ask about the news", "What is the latest news about AI agents this week?")
    if st.button("Search", key="web_search_button"):
        with st.spinner("Searching the web..."):
            answer = web_search_agent.invoke({"messages": [{"role": "user", "content": question}]})
        st.write(answer["messages"][-1].content)
