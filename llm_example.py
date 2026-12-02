from openai import OpenAI

api_key = "" # !!!Временно!!! Сюда нужно вставить ключ API, в дальнейшем будем использовать переменные окружения

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)


response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Что такое Python?"
        }
    ]
)

print(response.choices[0].message.content)