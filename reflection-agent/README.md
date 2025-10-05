# Reflection Agent

## Prerequisites

- Python 3.11
- Poetry
- An Azure OpenAI resource with a deployed GPT-style chat model

## Environment configuration

Create a `.env` file in the project root with the following variables:

```
AZURE_OPENAI_ENDPOINT="https://<your-resource-name>.openai.azure.com/"
AZURE_OPENAI_API_KEY="<your-azure-openai-api-key>"
AZURE_OPENAI_API_VERSION="2024-02-01"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-chat-deployment>"
```

Adjust the values to match your Azure OpenAI setup.

## Running

Install dependencies and run the demo entry point:

```powershell
poetry install
poetry run python main.py
```

The script currently prints a greeting and includes a commented example of how to invoke the LangGraph pipeline. Uncomment and tailor the example to start experimenting with the reflection workflow.
