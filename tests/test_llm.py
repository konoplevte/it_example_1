from unittest.mock import Mock

from taskagent.llm import LLMClient


def test_ask():
    client = Mock()

    response_mock = Mock()
    response_mock.choices = [Mock()]
    response_mock.choices[0].message.content = "Ответ от LLM"
    client.chat.completions.create.return_value = response_mock

    llm_client = LLMClient(client=client, model="test-model")
    result = llm_client.ask([{"role": "user", "content": "Привет"}])

    assert result == "Ответ от LLM"
