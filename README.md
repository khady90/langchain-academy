# LangChain Academy

My learning repo for the free [LangChain Academy](https://academy.langchain.com) courses, using the LangChain v1 APIs (`create_agent`, middleware, `init_chat_model`).

## What this is

- `config.py`: creates the chat model with `init_chat_model`. The model comes from `MODEL_PROVIDER` in `.env` (currently Groq), so switching provider needs no code changes.
- `courses/`: one folder per course, with the course material and my changes.
  - `intro-to-langchain/`: [Introduction to LangChain - Python](https://academy.langchain.com/courses/foundation-introduction-to-langchain-python). Module 1 notebooks are copied unchanged so far; they still use the course's OpenAI models and are being adapted to `config.py`.
- `projects/` (planned): my own agents built on what the courses cover.

## How to run

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12.

```bash
uv sync
cp .env.example .env   # then fill in your keys
```

`.env` needs:

- `GROQ_API_KEY`: a free key from [Groq](https://console.groq.com).
- `MODEL_PROVIDER`: a `provider:model` string for `init_chat_model`, for example `groq:openai/gpt-oss-120b`.
- `LANGSMITH_API_KEY`, `LANGSMITH_TRACING`, `LANGSMITH_PROJECT`: tracing in [LangSmith](https://smith.langchain.com). Keep `LANGSMITH_ENDPOINT` only for an EU account.

Check that the model works:

```bash
uv run python -c "from config import get_model; print(get_model().invoke('Hello').content)"
```

Open the notebooks with `uv run jupyter lab`.

## Notes per milestone

### Module 1, lesson 1.1: prompting (22 Dec 2026, Groq `gpt-oss-120b`)

- **No system prompt:** a factual answer ("the Moon has no capital").
- **Role in the system prompt** ("you are a sci-fi writer"): a long, detailed invented city.
- **Few-shot examples:** the answer copies the examples' shape, down to the `Scifi Writer:` prefix, with just a name.
- **Structured prompt** (fields listed in the prompt): follows the structure, but the format is only a request.
- **Structured output** (`response_format` with a Pydantic class): returns a typed object whose fields you can use as variables. To change the output, you change the class, not the prompt.
- **Temperature:** `ChatGroq` defaults to 0.7; Groq accepts 0 to 2 (the docstring says 0 to 1). Two runs at the same temperature still differ, so to test temperature, change only temperature.
- **"Do not reuse existing stories"** didn't stop a familiar plot: an instruction is not a guarantee.

## Credits

Notebooks in `courses/intro-to-langchain/` come from [langchain-ai/lca-lc-foundations](https://github.com/langchain-ai/lca-lc-foundations), MIT licence, (c) 2026 LangChain, Inc. See `courses/intro-to-langchain/LICENSE`.
