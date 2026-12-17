"""Send Microsoft Decision requests using Microsoft Entra ID."""

import os

import requests
from azure.identity import DefaultAzureCredential


def evaluate(body: dict) -> dict:
    """Evaluate a request and return its named answers."""
    endpoint = os.environ.get("AZURE_ENDPOINT", "").strip().rstrip("/")
    if not endpoint:
        raise ValueError("Set AZURE_ENDPOINT to your Foundry resource endpoint.")

    payload = {
        **body,
        "model": os.environ.get("DEPLOYMENT_NAME", "my-decision-deploy"),
    }
    with DefaultAzureCredential() as credential:
        token = credential.get_token(
            "https://cognitiveservices.azure.com/.default"
        ).token
        response = requests.post(
            f"{endpoint}/providers/microsoft/v1/systemone",
            headers={"Authorization": f"Bearer {token}"},
            json=payload,
            timeout=30,
        )
    response.raise_for_status()
    return response.json()["answers"]
