# 00. Simple agents

Two small agents, built with LangChain and a Groq model.

| Agent | What it does | Tools |
|---|---|---|
| **Expense compliance** | Answers "Can I expense this?" from the company policy | none |
| **Web search** | Finds the latest news on the web | `search_web` (Exa) |

```mermaid
flowchart LR
    Q1[Question about an expense] --> A1[Compliance agent]
    P[(expense_policy.md)] --> A1
    A1 --> R1[ALLOWED / NOT ALLOWED / NEEDS APPROVAL]

    Q2[Question about the news] --> A2[Web search agent]
    A2 <--> T[search_web tool]
    T <--> W((Exa web search))
    A2 --> R2[Answer with links]
```

## Files

| File | What it is |
|---|---|
| [simple_agents.ipynb](simple_agents.ipynb) | The notebook: build and run both agents |
| [app.py](app.py) | A Streamlit web app with one tab for each agent |
| [expense_policy.md](expense_policy.md) | The company policy the compliance agent follows |
| [requirements.txt](requirements.txt) | The packages to install |

## Setup

**1. Install the packages** (from this folder):

```bash
pip install -r requirements.txt
```

**2. Add your keys.** Create a file named `.env` in this folder:

```
GROQ_API_KEY=...
EXA_SEARCH_API_KEY=...
```

Get a free Groq key at [console.groq.com](https://console.groq.com) and an Exa key at [dashboard.exa.ai](https://dashboard.exa.ai). Never share or commit this file.

## Run the notebook

Open `simple_agents.ipynb` and run the cells from top to bottom.

## Run the web app on your computer

From this folder:

```bash
streamlit run app.py
```

Your browser opens at **http://localhost:8501**. Pick a tab, type a question and click the button.

To stop the app, press `Ctrl + C` in the terminal.
