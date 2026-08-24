# Product

## What this is

A **learning sandbox for LangChain and GenAI**, not a shipped product. Each file is a
self-contained experiment exploring one concept. There is no shared application, no entry
point, and no user other than the author.

Treat every file here as a scratchpad. Breaking one does not break the others.

## What each experiment demonstrates

| File | Concept being learned |
|---|---|
| `notebooks/1_basic_langchain_learning.ipynb` | LLM invocation, `PromptTemplate`, `StrOutputParser`, LCEL chaining, comparing free OpenRouter models |
| `apps/test.py` | Streamlit chat UI, `st.session_state` message history, system-message personas |
| `apps/structuredLlmTest.py` | `with_structured_output()` + Pydantic schemas, token streaming via `.stream()` |
| `apps/AI_agent.py` | LangGraph `create_react_agent`, `@tool` decorator, tool-calling loop |

## The progression

The files build on each other in this order — read them this way:

1. **Notebook** — call an LLM at all, then chain a prompt into it
2. **`test.py`** — wrap it in a UI and keep conversation history
3. **`structuredLlmTest.py`** — force typed output instead of free text; stream tokens
4. **`AI_agent.py`** — let the model decide which tool to call, and loop until done

## Local vs cloud

Two model paths are used deliberately, and knowing which is which matters:

- **Local (Ollama, `llama3.2`)** — free, offline, no key. Used in the notebook, `test.py`,
  and `structuredLlmTest.py`. Requires `ollama serve` running with the model pulled.
- **Cloud (OpenRouter via `ChatOpenAI`)** — used only in `AI_agent.py`, because small local
  models are unreliable at tool-calling. OpenRouter is called through the OpenAI-compatible
  client by overriding `base_url`.

That `base_url` override is the reusable trick: any OpenAI-compatible provider works with
`langchain_openai` without a provider-specific package.

## Non-goals

- No tests, no packaging, no deployment.
- No shared config or utils module — duplication between files is intentional so each stays
  readable standalone.
- Not multi-user; not intended to run anywhere but the author's machine.
