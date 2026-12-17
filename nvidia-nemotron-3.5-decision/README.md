# NVIDIA Nemotron 3.5 Decision

Ask whether a proposed tool action is safe to run without human approval using `nvidia/nemotron-3.5-decision-8b` and NVIDIA's `/v1/systemone` endpoint.

[Back to the repository overview](../README.md)

## Setup and run

From the repository root, use Python 3.10 or later and an NVIDIA API key with access to the model.

### Windows PowerShell

```powershell
cd nvidia-nemotron-3.5-decision
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:NVIDIA_API_KEY = "your_nvidia_api_key"
.\.venv\Scripts\python.exe 01_quickstart.py
```

### macOS or Linux

```bash
cd nvidia-nemotron-3.5-decision
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export NVIDIA_API_KEY="your_nvidia_api_key"
.venv/bin/python 01_quickstart.py
```

## Example

[01_quickstart.py](./01_quickstart.py) asks a `noul` question named `safe_to_run` about overwriting an approved quarterly report with an unreviewed version when no backup exists. It supplies explicit true/false criteria, sends the request with a 30-second timeout, raises HTTP errors, and prints the JSON response with indentation.

Edit `state`, `instructions`, and `criteria` in the script to try another decision. The example sends the scenario to the API; it does not modify any reports.

`NVIDIA_API_KEY` must be set in the process environment; this script does not load `.env` files. Missing credentials raise `KeyError`, and request or HTTP errors propagate to the terminal. Running the sample requires network access and model access.
