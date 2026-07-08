import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from providers import PROVIDER, get_provider
from tools import EXTRACT_DOCUMENT_TOOL


DOCUMENT_PATH = Path(__file__).resolve().parent / "sample_docs" / "invoice.txt"
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"


def main() -> None:
    load_dotenv(dotenv_path=ENV_PATH)

    provider = get_provider(PROVIDER)

    document_text = DOCUMENT_PATH.read_text(encoding="utf-8")

    print("Current directory:", os.getcwd())
    print("GOOGLE_API_KEY =", os.getenv("GOOGLE_API_KEY"))
    print("OPENROUTER_API_KEY =", os.getenv("OPENROUTER_API_KEY"))
    print("PROVIDER =", PROVIDER)

    client = OpenAI(
        api_key=provider["api_key"],
        base_url=provider["base_url"],
    )

    messages = [
        {
            "role": "system",
            "content": "Extract structured information from documents.",
        },
        {
            "role": "user",
            "content": document_text,
        },
    ]

    print("=" * 60)
    print(f"Provider : {PROVIDER}")
    print(f"Model    : {provider['model']}")
    print("=" * 60)
    print()

    try:
        response = client.chat.completions.create(
            model=provider["model"],
            messages=messages,
            tools=[EXTRACT_DOCUMENT_TOOL],
            tool_choice="auto",
            temperature=0,
        )

        message = response.choices[0].message

        if message.tool_calls:
            tool_call = message.tool_calls[0]
            arguments = json.loads(tool_call.function.arguments)

            print("\nExtracted Information")
            print("----------------------")
            print(arguments)
        else:
            print(message.content)

        print("\n")
        print("=" * 60)
        print("Completed Successfully!")
        print("=" * 60)

    except Exception as error:
        print("\nError:")
        print(error)


if __name__ == "__main__":
    main()