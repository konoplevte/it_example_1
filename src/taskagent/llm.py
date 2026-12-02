from openai import OpenAI


class LLMClient:
    """
    Класс для работы с LLM (Large Language Model) через OpenAI API.
    """

    def __init__(self, client: OpenAI, model: str) -> None:
        """
        Инициализация клиента LLM.
        :param client: Экземпляр OpenAI для взаимодействия с API.
        :param model: Название модели LLM.
        """
        self._client = client
        self._model = model

    def ask(self, messages: list) -> str:
        """
        Метод ask отправляет запрос в LLM и возвращает ответ.
        :param messages: Список сообщений для отправки в LLM.
        :return: Строка с ответом от LLM.
        """
        response = self._client.chat.completions.create(
            model=self._model,
            messages=messages,
        )
        return response.choices[0].message.content
