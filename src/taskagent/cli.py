from .chat import ChatSession
from .tasks import add_task, done_task, get_help, get_weather, list_tasks


def run(chat_session: ChatSession) -> None:
    while True:
        try:
            command: str = input("> ").strip().lower()

            if command == "add":
                title: str = input("Input title > ")
                add_task(title)
            elif command == "list":
                print(list_tasks())
            elif command == "done":
                index = int(input("Input index > "))
                done_task(index)
            elif command == "help":
                print(get_help())
            elif command == "weather":
                print(get_weather())
            # Запускаем сессию чата, если пользователь вводит команду "chat"
            elif command == "chat":
                chat_session.run()
            elif command == "exit":
                break
            else:
                print("Unknown command")
        except IndexError:
            print("Кривой индекс")
        except ValueError:
            print("Кривое значение")
