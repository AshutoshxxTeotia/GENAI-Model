# Structure

## Layout

```
GENAI-Series/
├── apps/
│   ├── test.py                          # Streamlit chat, local Ollama
│   ├── structuredLlmTest.py             # + Pydantic structured output + streaming
│   └── AI_agent.py                      # LangGraph ReAct agent with tools
├── notebooks/
│   └── 1_basic_langchain_learning.ipynb # LCEL basics, model comparison
├── docs/                                # this folder
├── requirements.txt
├── .env                                 # API keys — SEE tech.md DEFECT 1
└── env/                                 # local venv (python 3.14), not tracked
```

Flat and deliberately un-factored. Files do not import each other.

## Naming convention

Notebooks are numbered by learning order (`1_`, `2_`, …). Keep that — the number *is* the
curriculum. Apps are named after the concept they demonstrate, not after a product.

## The Streamlit rerun pattern

`test.py` and `structuredLlmTest.py` share one structure that is the whole point of both files:

```python
if "messages" not in st.session_state:      # 1. init once
    st.session_state.messages = []

for message in st.session_state.messages:   # 2. replay history on every rerun
    st.chat_message(message["role"]).markdown(message["content"])

query = st.chat_input("Ask anything")       # 3. returns None until submitted

if query:
    st.session_state.messages.append(...)   # 4. append user turn
    history = [HumanMessage/AIMessage ...]  # 5. rebuild LangChain messages from state
    res = local_llm.invoke(history)
    st.session_state.messages.append(...)   # 6. append assistant turn
```

Streamlit re-executes the entire script on every interaction. `st.session_state` is the only
thing that survives. Steps 2 and 5 exist because of that — the visible transcript and the
model's context are rebuilt from the same list each run.

Note the two message vocabularies: `st.session_state.messages` holds plain dicts
(`{"role", "content"}`) for rendering, and these are converted to LangChain
`HumanMessage`/`AIMessage` objects before `invoke()`. Don't mix them.

## The agent pattern (`AI_agent.py`)

```python
@tool
def add_numbers(a: int, b: int):
    """it will return the sum of 2 numbers"""   # ← the docstring IS the tool description
    return a + b

agent = create_react_agent(model=cloud_llm, tools=[...], prompt="...")
response = agent.invoke({"messages": [{"role": "user", "content": "what is 2+3"}]})
response["messages"][-1].content                # ← final answer is the LAST message
```

Three things to remember here:

- **The docstring and type hints are the tool schema.** The model sees them; they are not
  documentation. Vague docstrings produce wrong tool selection.
- **`invoke` returns the whole message list**, not a string — user turn, tool calls, tool
  results, final answer. Index `[-1]` for the answer.
- **The `prompt=` argument is the system prompt** that steers whether the model uses tools at
  all.

## Conventions

- `load_dotenv()` is called at the very top, before any client construction, so `os.getenv`
  is populated when the LLM object is built. Keep that ordering.
- Model objects are constructed at module level, not inside the request handler.
- `ChatOllama` (chat interface) is used in apps; `OllamaLLM` (plain completion) appears in the
  older notebook cells. Prefer `ChatOllama` in new work — `OllamaLLM` does not accept message
  lists.
