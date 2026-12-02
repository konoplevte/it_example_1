from .llm import LLMClient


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

    def run(self) -> None:
        """
        Метод run запускает цикл взаимодействия с чатом.
        """
        print("Начало сессии чата. Введите '/exit' для выхода.")
        while True:
            prompt: str = input("> ").strip().lower()

            if prompt == "/exit":
                break

            response = self._llm_client.ask(prompt)
            print(response)
