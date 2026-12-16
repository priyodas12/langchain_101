"""
invoke(): sends the prompt to the model and waits (blocks) until the answer comes back.
The answer text is in response.content.
"""

import os
import time
from openai import OpenAI as OpenAIClient
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# load dotenv
load_dotenv()


def require_env(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable: {name} (set it in .env)")
    return value


# print(os.getenv("OPENAI_API_KEY") is not None)
def print_available_model():
    client = OpenAIClient()
    models = client.models.list()
    print("*" * 20)
    for model in models.data:
        print(model.id)
    print("*" * 20)


try:
    start = time.perf_counter()
    print_available_model()
    openai_llm = ChatOpenAI(
        model=require_env("OPENAI_LLM_MODEL_NAME"),
        api_key=require_env("OPENAI_API_KEY"),
    )

    response = openai_llm.invoke(require_env("OPENAI_LLM_PROMPT"))

    print(response.content)

except Exception as e:
    print(f"Exception type: {type(e).__name__}")
    print(f"Exception message: {e}")
finally:
    elapsed = time.perf_counter() - start
    print(f"Elapsed time: {elapsed:.6f} seconds")
