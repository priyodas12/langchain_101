"""
ainvoke(): the async version of invoke(). It must be awaited inside an "async def"
function; while it waits for the answer, Python is free to run other tasks.
The answer text is in response.content.
"""

import os
import time
import asyncio
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# load dotenv
load_dotenv()


def require_env(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable: {name} (set it in .env)")
    return value


# ainvoke is the async version of invoke: it must be awaited inside an async function
async def main():
    openai_llm = ChatOpenAI(
        model=require_env("OPENAI_LLM_MODEL_NAME"),
        api_key=require_env("OPENAI_API_KEY"),
    )

    response = await openai_llm.ainvoke(require_env("OPENAI_LLM_PROMPT"))

    print(response.content)


try:
    start = time.perf_counter()
    asyncio.run(main())

except Exception as e:
    print(f"Exception type: {type(e).__name__}")
    print(f"Exception message: {e}")
finally:
    elapsed = time.perf_counter() - start
    print(f"Elapsed time: {elapsed:.6f} seconds")
