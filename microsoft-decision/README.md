# Microsoft Decision

Evaluate text, structured JSON, and a parcel photo using `requests` and Microsoft Entra ID authentication through `DefaultAzureCredential`.

[Back to the repository overview](../README.md)

## Setup and run

Use Python 3.10 or later, an Azure subscription, and a Microsoft Decision deployment in Microsoft Foundry. Use **Microsoft-Decision-1.1** for the image example. Your signed-in identity needs permission to call the deployment.

Copy the **resource endpoint** and **deployment name** from your Foundry deployment. The endpoint is the resource base URL, such as `https://your-resource.services.ai.azure.com`; the helper appends `/providers/microsoft/v1/systemone`. The request's `model` is your deployment name.

### Windows PowerShell

From the repository root:

```powershell
cd microsoft-decision
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
az login
$env:AZURE_ENDPOINT = "https://your-resource.services.ai.azure.com"
$env:DEPLOYMENT_NAME = "my-decision-deploy"
.\.venv\Scripts\python.exe 01_quickstart.py
.\.venv\Scripts\python.exe 01_quickstart.py --json
.\.venv\Scripts\python.exe 02_multimodal_image.py "C:\photos\box.jpg"
```

### macOS or Linux

From the repository root:

```bash
cd microsoft-decision
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
az login
export AZURE_ENDPOINT="https://your-resource.services.ai.azure.com"
export DEPLOYMENT_NAME="my-decision-deploy"
.venv/bin/python 01_quickstart.py
.venv/bin/python 01_quickstart.py --json
.venv/bin/python 02_multimodal_image.py /path/to/box.jpg
```

Install the Azure CLI separately if using `az login` for local authentication. In Azure, `DefaultAzureCredential` can use a managed identity with deployment access instead.

## Examples

| Script | Demonstrates |
| --- | --- |
| [01_quickstart.py](./01_quickstart.py) | Routes a production database incident with `choice`, rates urgency with `score`, and asks about escalation with `noul`. Pass `--json` to send a JSON object as state. |
| [02_multimodal_image.py](./02_multimodal_image.py) | Base64-encodes a local JPEG photo, references it as `image:pkg` in structured state, and checks whether the parcel is crushed. Defaults to `box.jpg` in the current directory. Supply your own photo; no image is bundled. |

Both scripts print the response's `answers` object as formatted JSON. Edit the state, instructions, and criteria to try other decisions. A `noul` answer is a probability that the condition is true, rather than a boolean; these examples only print results.

[decision_client.py](./decision_client.py) adds the deployment name and sends the request with a 30-second timeout. It obtains a token for `https://cognitiveservices.azure.com/.default` and checks HTTP status before reading JSON. Authentication, file, HTTP, and response errors propagate to the terminal.

## Configuration

| Variable | Value |
| --- | --- |
| `AZURE_ENDPOINT` | Required Foundry resource base URL. Use the endpoint from your deployment, rather than the `https://azure.com` placeholder. |
| `DEPLOYMENT_NAME` | Deployment name sent as `model`; defaults to `my-decision-deploy`. |

Set these variables in the process environment; the scripts do not load `.env` files. Running the samples requires network access and deployment access. For authentication failures, check your Azure sign-in and the identity's permissions; for HTTP 404, check the resource endpoint and deployment name.

The image example follows the current Microsoft guide's asset object (`type`, `format`, and `data_base64`), replacing the data-URL shorthand in the supplied snippet. It also sends the constructed image request so you can see its answers.

## References

- [Deploy and use Microsoft-Decision-1.1 in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
- [DefaultAzureCredential](https://learn.microsoft.com/python/api/azure-identity/azure.identity.defaultazurecredential)
