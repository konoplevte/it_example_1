from openai import OpenAI


class LLMClient:
    """
    Класс для работы с LLM (Large Language Model) через OpenAI API.
    """

    def __init__(self, api_key: str, base_url: str, model: str) -> None:
        """
        Инициализация клиента LLM.
        :param api_key: API ключ для доступа к OpenAI API.
        :param base_url: Базовый URL для OpenAI API.
        :param model: Название модели LLM.
        """
        self._client = OpenAI(api_key=api_key, base_url=base_url, timeout=60.0)
        self._model = model

    def ask(self, prompt: str) -> str:
        """
        Метод ask отправляет запрос в LLM и возвращает ответ.
        :param prompt: Строка с запросом, который нужно отправить в LLM.
        :return: Строка с ответом от LLM.
        """
        response = self._client.chat.completions.create(
            model=self._model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
