"""Ask a yes/no question using Gemini Decision 2 on the v1beta Decisions API."""

from decision_client import create_client, print_result


def main() -> None:
    message = "The blue mug I ordered on Monday arrived cracked on Wednesday."
    with create_client() as client:
        result = client.decisions.create(
            model="gemini-decision-2",
            input=message,
            questions={
                "is_damaged": {
                    "type": "noul",
                    "instructions": "Did the item arrive damaged?",
                },
            },
        )
    print(f"model: gemini-decision-2\ninput: {message}\n")
    print_result(result)


if __name__ == "__main__":
    main()
