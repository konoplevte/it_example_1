from httpx import Client

_tasks: list[dict] = []
_client: Client | None = None


def init_tasks(
    tasks: list[dict],
    client: Client | None = None,
) -> None:
    global _tasks, _client
    _tasks = tasks
    _client = client


def get_tasks() -> list[dict]:
    return _tasks


def add_task(name: str) -> None:
    _tasks.append({"name": name, "done": False})


def list_tasks() -> str:
    result = ""
    for i, task in enumerate(_tasks):
        result += f"{i + 1}. [{'X' if task['done'] else ' '}] {task['name']}\n"

    return result


def done_task(idx: int) -> None:
    _tasks[idx]["done"] = True


def delete_task(idx: int) -> dict | None:
    try:
        return _tasks.pop(idx)
    except IndexError:
        return None


def get_help() -> str:
    return """
ИИ агент управления задачами

Функциональность:
1. add, которая добавляет задачи
1. list, которая выводит список задач
1. done, которая помечает задачу как выполненную
1. help, которая выводит справку
1. exit, которая позволяет выйти из приложения
"""


def get_weather() -> str:
    if _client is None:
        raise RuntimeError("HTTP client is not initialized")

    response = _client.get("/Moscow", params={"format": "j1", "lang": "ru"})
    response.raise_for_status()
    current = response.json()["current_condition"][0]

    return (
        f"Текущая погода в Москве: {current['temp_C']}°C\n"
        f"Текущее описание погоды: {current['weatherDesc'][0]['value']}\n"
        f"Влажность: {current['humidity']}%\n"
        f"Скорость ветра: {current['windspeedKmph']} км/ч"
    )
