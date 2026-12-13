import os

from dotenv import load_dotenv
from openai import OpenAI


def main() -> None:
    load_dotenv()

    deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")

    if not deepseek_api_key:
        print ("API KEY isn't available")
        return
    client = OpenAI(
        api_key=deepseek_api_key,
        base_url="https://api.deepseek.com"
    )

    system_prompt = "Ты ассистент сервиса доставки продуктов Яндекс Лавка."
    user_query = input("Enter your query: ").strip()
    if not user_query:
        print("User query is empty")
        return
    completion = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ],
        extra_body={"thinking": {"type": "disabled"}},
        stream=False
    )

    print(completion.choices[0].message.content)


if __name__ == "__main__":
    main()

