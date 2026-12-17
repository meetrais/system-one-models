"""Evaluate text or structured JSON with Choice, Score, and Noul questions."""

import argparse
import json

from decision_client import evaluate


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--json", action="store_true", help="Send structured JSON state instead of text."
    )
    args = parser.parse_args()

    message = "Database connection pool exhausted on production cluster."
    body = {
        "state": (
            {"message": message, "environment": "production", "component": "database"}
            if args.json
            else message
        ),
        "questions": {
            "queue": {
                "type": "choice",
                "instructions": "Pick owner.",
                "criteria": {"infra": "Servers/DB", "app": "Code bugs"},
            },
            "priority": {
                "type": "score",
                "instructions": "Rate urgency.",
                "criteria": ["Low", "Medium", "High"],
            },
            "escalate": {
                "type": "noul",
                "instructions": "Page on-call engineer?",
            },
        },
    }
    print(json.dumps(evaluate(body), indent=2))


if __name__ == "__main__":
    main()
