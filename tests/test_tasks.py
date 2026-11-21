import pytest
import httpx

from taskagent.tasks import add_task, done_task, list_tasks, init_tasks, get_tasks, delete_task, get_weather


@pytest.fixture(autouse=True)
def clear_tasks():
    init_tasks([])

def test_add_task():
    add_task("АТЖУМАНЯ")

    assert len(get_tasks()) == 1
    assert list_tasks() == "1. [ ] АТЖУМАНЯ\n"

@pytest.fixture
def add_tasks():
    init_tasks([
        {"name": "test1", "done": False},
        {"name": "test2", "done": False},
        {"name": "test3", "done": False}
    ])

@pytest.mark.parametrize("idx", [0, 1, 2])
def test_done_tasks(add_tasks, idx):
    done_task(idx)

    assert get_tasks()[idx]["done"] == True

def test_delete_tasks(add_tasks):
    task = delete_task(1)
    assert task == {"name": "test2", "done": False}
    assert len(get_tasks()) == 2
    assert delete_task(10) is None    

def test_get_weather() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url == httpx.URL(
            "https://wttr.in/Moscow?format=j1&lang=ru"
        )
        return httpx.Response(
            200,
            json={
                "current_condition": [
                    {
                        "temp_C": "10",
                        "weatherDesc": [{"value": "Ясно"}],
                        "humidity": "50",
                        "windspeedKmph": "5",
                    }
                ]
            },
        )

    transport = httpx.MockTransport(handler)
    with httpx.Client(base_url="https://wttr.in", transport=transport) as client:
        init_tasks([], client)
        assert get_weather() == (
            "Текущая погода в Москве: 10°C\n"
            "Текущее описание погоды: Ясно\n"
            "Влажность: 50%\n"
            "Скорость ветра: 5 км/ч"
        )    

def test_get_weather_timeout() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("Сервис не ответил вовремя", request=request)

    transport = httpx.MockTransport(handler)
    with httpx.Client(base_url="https://wttr.in", transport=transport) as client:
        init_tasks([], client)
        with pytest.raises(httpx.ReadTimeout):
            get_weather()        