# System One model samples

Python examples for turning messages into typed decisions: classify a request, score an issue, or estimate whether a condition is true.

## Choose a collection

| Collection | Examples | Setup guide |
| --- | --- | --- |
| Jev / TypeSafe | Urgency detection, support triage, lead qualification, and an interactive classifier using `Noul`, `Choice`, and `Score`. | [Jev README](./jev-code-samples/README.md) |
| JevEval / DeepEval | Custom single-turn, conversation, and trajectory evaluation with weighted Jev questions. | [JevEval README](./JevEval/README.md) |
| OpenAI Decisions API | Urgency detection, department routing, severity scoring, and multiple questions in one request using `predicate`, `choice`, and `score`. | [OpenAI Decisions README](./openai-decisions-api/README.md) |
| Gemini Decisions API | Gemini Decision 1 and 2 yes/no checks, department routing, severity scoring, support triage, and mixed-media claims using `noul`, `choice`, and `score`. | [Gemini Decisions README](./gemini-decisions-api/README.md) |
| NVIDIA Nemotron 3.5 Decision | Tool-action safety check using `noul` with explicit true/false criteria. | [NVIDIA Nemotron README](./nvidia-nemotron-3.5-decision/README.md) |
| Microsoft Decision | Text/JSON incident triage with `choice`, `score`, and `noul`, plus a Decision 1.1 parcel image check using Entra ID. | [Microsoft Decision README](./microsoft-decision/README.md) |

Each collection has its own dependencies and setup instructions. The collections can be run independently.

## Getting started

1. Install Python with `pip` and virtual environment support.
2. Open a terminal at the repository root and choose a collection above.
3. Follow its Windows PowerShell or macOS/Linux setup instructions.
4. Configure the relevant provider's API key or Azure identity as described in the collection's setup guide.
5. Run the first sample, then explore the other scripts.

The scripts require network access and credentials for the chosen provider. The first three Jev samples, all OpenAI samples, and Gemini text samples use messages defined in the source code. The interactive Jev sample accepts messages in the terminal; the Gemini media sample accepts command-line arguments.

## Repository layout

- [jev-code-samples/](./jev-code-samples/): four scripts, `jev_client.py`, `requirements.txt`, and `.env.example`.
- [JevEval/](./JevEval/): eight evaluation scripts covering custom rubrics, conversations, and trajectories, plus offline tests and setup instructions.
- [openai-decisions-api/](./openai-decisions-api/): four scripts, `decision_client.py`, `requirements.txt`, and `.env.example`.
- [gemini-decisions-api/](./gemini-decisions-api/): eight scripts covering Gemini Decision 1 and 2, `decision_client.py`, offline tests, `requirements.txt`, and `.env.example`.
- [nvidia-nemotron-3.5-decision/](./nvidia-nemotron-3.5-decision/): a tool-action safety quickstart, `requirements.txt`, and setup instructions.
- [microsoft-decision/](./microsoft-decision/): text/JSON and image examples, an Entra ID request helper, `requirements.txt`, and setup instructions.
- [LICENSE](./LICENSE): Apache License 2.0.

## Configuration

Jev requires `TYPESAFE_API_KEY`; the OpenAI samples require `OPENAI_API_KEY`; the Gemini samples require `GEMINI_API_KEY`. Copy the appropriate `.env.example` only if you do not already have a `.env` file in that folder, then replace the placeholder key.

The NVIDIA Nemotron sample requires `NVIDIA_API_KEY` in the process environment and does not load `.env` files.

The Microsoft Decision samples use `DefaultAzureCredential`, require `AZURE_ENDPOINT`, and accept `DEPLOYMENT_NAME` (default `my-decision-deploy`). They read process environment variables and do not load `.env` files.

The client and JevEval helpers load configuration in this order, preserving values already set:

1. Environment variables in the current process.
2. The sample collection's `.env` file.
3. The repository root `.env` file, which fills in missing values.

Environment file paths are resolved relative to the helper file. Each collection's README lists optional settings and troubleshooting steps.
