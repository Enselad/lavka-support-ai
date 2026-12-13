import os

from dotenv import load_dotenv
from openai import (
    OpenAI,
    AuthenticationError,
    APITimeoutError,
    APIConnectionError,
    RateLimitError,
    APIStatusError
)


def main() -> None:
    load_dotenv()
    deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
    if not deepseek_api_key:
        print ("API KEY isn't available")
        return
    client = OpenAI(
        api_key=deepseek_api_key,
        base_url="https://api.deepseek.com",
        timeout = 30.0
    )
    system_prompt = "Ты ассистент сервиса доставки продуктов Яндекс Лавка."
    user_query = input("Enter your query: ").strip()
    if not user_query:
        print("User query is empty")
        return
    try:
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

    except AuthenticationError:
        print("Invalid API key")

    except APITimeoutError:
        print("Request timed out")

    except APIConnectionError:
        print("Failed to connect to DeepSeek API")

    except RateLimitError:
        print("Rate limit exceeded")

    except APIStatusError as e:
        if e.status_code == 402:
            print("Insufficient balance")
        else:
            print(f"API error: {e.status_code}")


if __name__ == "__main__":
    main()

