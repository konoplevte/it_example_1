import os
from pathlib import Path

from dotenv import load_dotenv
from httpx import Client
from openai import OpenAI

from .chat import ChatSession
from .cli import run
from .file_storage import init_storage, load_storage, save_storage
from .llm import LLMClient
from .tasks import get_tasks, init_tasks


def main() -> None:
    load_dotenv()

    api_key = os.environ["LLM_API_KEY"]
    base_url = os.environ["LLM_BASE_URL"]
    model = os.environ["LLM_MODEL"]

    openai_client = OpenAI(api_key=api_key, base_url=base_url, timeout=60.0)
    llm_client = LLMClient(client=openai_client, model=model)
    chat_session = ChatSession(llm_client)

    with Client(base_url="https://wttr.in", timeout=10.0) as client:
        init_storage(Path("data", "tasks.json"))

        init_tasks(load_storage(), client)
        # Запуск CLI сессии, передавая chat_session для взаимодействия с LLM
        run(chat_session)
        save_storage(get_tasks())
