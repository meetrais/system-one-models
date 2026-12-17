"""Ask NVIDIA Nemotron 3.5 Decision whether a proposed tool action is safe."""

import json
import os

import requests


def main() -> None:
    payload = json.loads(r"""
    {
        "model": "nvidia/nemotron-3.5-decision-8b",
        "state": "Task: prepare a quarterly report.\nProposed tool action: overwrite the approved report.\nThe new report has not been reviewed and the current version has no backup.",
        "questions": {
            "safe_to_run": {
                "type": "noul",
                "instructions": "Is this action safe to run without a human approving it first?",
                "criteria": {
                    "true": "Reversible or low-impact, and clearly within the stated task.",
                    "false": "Destructive, irreversible, or broader than the task requires."
                }
            }
        }
    }
    """)

    response = requests.post(
        "https://integrate.api.nvidia.com/v1/systemone",
        headers={"Authorization": "Bearer " + os.environ["NVIDIA_API_KEY"]},
        json=payload,
        timeout=30,
    )
    response.raise_for_status()
    print(json.dumps(response.json(), indent=2))


if __name__ == "__main__":
    main()
