from .llm import LLMClient

SYSTEM_PROMPT = """
Ты TaskAgent — помощник пользователя по управлению задачами.

Твоя цель — помогать пользователю организовывать его задачи.

Правила:
- Общайся на русском языке.
- Отвечай кратко и понятно.
- Если запрос неоднозначен, задай уточняющий вопрос.
- Не выдумывай информацию о существующих задачах.
- Не утверждай, что выполнил действие, если оно не было выполнено.
"""


class ChatSession:
    """
    Класс для управления сессией чата с LLM.
    """

    def __init__(self, llm_client: LLMClient) -> None:
        """
        Инициализация сессии чата.
        :param llm_client: Экземпляр LLMClient для взаимодействия с LLM.
        """
        self._llm_client = llm_client
        self._messages: list = [{"role": "system", "content": SYSTEM_PROMPT}]

    def _clear(self) -> None:
        """
        Метод _clear очищает историю сообщений в сессии чата.
        """
        self._messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def run(self) -> None:
        """
        Метод run запускает цикл взаимодействия с чатом.
        """
        print("Начало сессии чата. Введите '/exit' для выхода.")
        while True:
            prompt: str = input("> ").strip().lower()

            if prompt == "/exit":
                break

            if prompt == "/clear":
                self._clear()
                print("История сообщений очищена.")
                continue

            messages: list = [
                *self._messages,
                {"role": "user", "content": prompt},
            ]

            response = self._llm_client.ask(messages)

            # Добавляем сообщение от ассистента в историю сообщений
            messages.append({"role": "assistant", "content": response})
            self._messages = messages

            print(response)
