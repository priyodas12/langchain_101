# LangChain 101

Small, runnable examples for learning LangChain with OpenAI, Anthropic, Google Gemini and Hugging Face.

## Project layout

| Folder | What it covers |
|---|---|
| `_01_llms/` | Plain text-completion LLM basics (OpenAI) |
| `_02_chat_models/` | Chat models: OpenAI, Anthropic, Gemini, Hugging Face, and listing Hugging Face models |
| `_03_embedded_models/` | Embeddings with OpenAI and Hugging Face, for single queries and document lists |
| `_04_poc/` | Proof of concept: embed documents from `data/source.txt` and compare them with cosine similarity |
| `main.py` | Prints the installed LangChain version (quick sanity check) |

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/): manages Python, the virtual environment and all dependencies
- API keys for the providers you want to try

## Setup

```bash
uv sync
```

This creates `.venv` and installs exactly what `pyproject.toml` and `uv.lock` list. Dependencies live only in `pyproject.toml`; `uv.lock` pins the exact versions. Commit both.

Create a `.env` file in the project root. It is Git-ignored, so your keys are never committed.

```env
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
GEMINI_API_KEY=
HUGGINGFACEHUB_API_TOKEN=

OPENAI_CHAT_MODEL_NAME=
OPENAI_LLM_MODEL_NAME=
OPENAI_LLM_PROMPT=
ANTHROPIC_CHAT_MODEL_NAME=
GEMINI_CHAT_MODEL=
HUGGINGFACE_REPO_ID=
HUGGINGFACE_TASK_ID=
```

You only need the keys and model names for the examples you run.

## Running the examples

Run each script from the project root with `uv run`. It uses the project's `.venv`, so you don't need to activate anything:

```bash
uv run main.py
uv run _01_llms/_01_llm_basics.py
uv run _01_llms/_02_llm_ainvoke.py
uv run _02_chat_models/_01_chat_model_openai.py
uv run _03_embedded_models/_01_embeddings_openai.py
```

The proof of concept reads `data/source.txt` by relative path, so run it from its own folder:

```bash
cd _04_poc
uv run _01_poc_application.py
```

## Managing dependencies

Always change dependencies through uv, so `pyproject.toml`, `uv.lock` and `.venv` stay in sync:

```bash
uv add <package>       # add a dependency
uv remove <package>    # remove a dependency
uv sync                # make .venv match the lock file exactly
uv lock --upgrade      # upgrade pinned versions
```

`uv sync` removes anything in `.venv` that `pyproject.toml` doesn't list, so a package installed any other way will disappear.

## IDE setup

Point your IDE's Python interpreter at this project's `.venv/bin/python` (created by `uv sync`). If the IDE uses a different environment, imports such as `langchain_openai` will show as errors even though the scripts run fine with `uv run`.

### PyCharm

#### 1. Install uv and create the environment

macOS:

```bash
brew install uv                                   # or: curl -LsSf https://astral.sh/uv/install.sh | sh
```

Ubuntu:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh   # installs uv to ~/.local/bin
source ~/.bashrc                                  # reload PATH in the current terminal
```

Then, on either OS, in the project root:

```bash
uv sync
```

#### 2. Open the interpreter settings

| | macOS | Ubuntu |
|---|---|---|
| Menu | **PyCharm** → **Settings…** | **File** → **Settings…** |
| Shortcut | `⌘ ,` | `Ctrl+Alt+S` |

Then go to **Project: langchain_101** → **Python Interpreter**.

#### 3. Select the project's `.venv`

1. Click **Add Interpreter** → **Add Local Interpreter**.
2. Choose **uv** as the environment type, then **Select existing**.
3. Set the interpreter path to `<project-root>/.venv/bin/python` (the same on macOS and Ubuntu).
4. If PyCharm asks for the uv executable, use the output of `which uv`. Typical locations:
   - macOS (Homebrew): `/opt/homebrew/bin/uv` (Apple Silicon) or `/usr/local/bin/uv` (Intel)
   - Ubuntu: `~/.local/bin/uv`
5. Click **OK** and wait for indexing to finish. The red underlines on imports should disappear.

#### Troubleshooting

- **Imports still red:** check the interpreter shown in the bottom-right status bar is this project's `.venv`. Then run `uv sync` and use **File** → **Invalidate Caches** → **Invalidate and Restart**.
- **PyCharm can't find uv on Ubuntu:** if you start PyCharm from the app launcher, it may not see `~/.local/bin` on `PATH`. Enter the full uv path from step 3.4, or start PyCharm from a terminal.
- **PyCharm can't find uv on macOS:** apps opened from the Dock don't always see Homebrew's `PATH`. Enter the full uv path from step 3.4.
- **New dependencies:** after `uv add <package>`, PyCharm picks it up automatically. If it doesn't, reopen the interpreter settings to trigger re-indexing.

## Security

- Never commit `.env` or any API key. The `.gitignore` already excludes it.
- Run `/chk-cred` (Claude Code) before committing to scan for leaked credentials.
