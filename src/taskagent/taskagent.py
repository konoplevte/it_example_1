from pathlib import Path

from httpx import Client

from .cli import run
from .file_storage import init_storage, load_storage, save_storage
from .tasks import get_tasks, init_tasks


def main() -> None:
    with Client(base_url="https://wttr.in", timeout=10.0) as client:
        init_storage(Path("data", "tasks.json"))
        init_tasks(load_storage(), client)
        run()
        save_storage(get_tasks())
