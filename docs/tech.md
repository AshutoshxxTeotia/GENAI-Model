# Tech

## Stack

| Layer | Choice |
|---|---|
| Orchestration | LangChain (`langchain`, `langchain-core`) |
| Local models | Ollama via `langchain_ollama` — `llama3.2` |
| Cloud models | OpenRouter via `langchain_openai.ChatOpenAI` with overridden `base_url` |
| Agents | LangGraph `create_react_agent` |
| Structured output | Pydantic v2 `BaseModel` + `.with_structured_output()` |
| UI | Streamlit (`st.chat_message` / `st.chat_input`) |
| Runtime | Python 3.14, venv in `env/` |

Modern LangChain layout (`langchain_core`, `langchain_ollama`, `langchain_openai`), unlike
`Knowledge-Assistant-master`, which is stuck on the 0.1.x pre-split paths. Do not copy import
styles between the two projects.

## Known defects to fix

1. **🚨 `.env` is committed to git with seven live API keys.** `git ls-files` shows `.env`
   tracked; there is **no `.gitignore` at all**. Keys for OpenAI, Google, Anthropic, Groq,
   HuggingFace, OpenRouter, and Serper are in history.
   **Fix: rotate all seven keys, add a `.gitignore` with `.env` and `env/`, then
   `git rm --cached .env`.** Removing the file in a new commit does not remove it from history —
   rotation is the part that actually matters.

2. **Two `.env` key names are misspelled** — `ANTHPROIC_API_KEY` (should be `ANTHROPIC_`) and
   `HUNGGINGFACE_API_TOKEN` (should be `HUGGINGFACE_`). Any code calling `os.getenv` with the
   correct spelling silently gets `None`, which surfaces later as a confusing auth error.

3. **`requirements.txt` lists three packages; the code imports at least seven.** Missing:
   `langchain-ollama`, `langgraph`, `python-dotenv`, `pydantic`. A fresh clone cannot run.
   Regenerate with `pip freeze > requirements.txt`, or at minimum add the four.

4. **`AI_agent.py` uses `model="openrouter/free"`**, which is not a valid OpenRouter model id.
   Real ids look like `meta-llama/llama-3.2-3b-instruct:free`. The notebook already has a
   correct list — copy from there.

5. **`structuredLlmTest.py` mixes two experiments in one request handler.** Inside the `if query:`
   block it also runs a hardcoded `"explain java in few lines"` streaming demo and a structured
   output demo, printing both to **stdout** rather than the Streamlit UI. The user's actual
   question is answered separately. Split these into their own files, or route the output to
   `st.write`.

6. **`env/` (729 MB) sits inside the repo without a `.gitignore`.** Currently untracked by luck,
   not by configuration. One `git add .` would commit it.

## Commands

```bash
source env/bin/activate
pip install -r requirements.txt

ollama serve                    # required for every local-model file
ollama pull llama3.2

streamlit run apps/test.py
streamlit run apps/structuredLlmTest.py
python apps/AI_agent.py         # plain script, not Streamlit
```

## Gotchas

- **Ollama must be running** before any local-model file. The error when it isn't is a bare
  connection refused to `localhost:11434`, which does not mention Ollama.
- **`with_structured_output()` needs a model that supports tool calling.** `llama3.2` does,
  but smaller local models often silently return unstructured text instead.
- **Streaming with `.stream()` yields chunk objects**, not strings — use `chunk.content`.
- The venv is Python 3.14; some ML wheels lag new Python releases. If an install fails, that
  is the first thing to check.
