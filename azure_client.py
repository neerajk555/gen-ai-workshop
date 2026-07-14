"""
Shared helper for connecting to Azure OpenAI.

You should NOT need to edit this file. Every exercise script imports
the `ask()` function from here to talk to the AI model.

If you're curious how it works: it reads your Azure OpenAI connection
details from environment variables (set for you on the workshop machine,
or from your own .env file if you're running this independently — see
SETUP.md), and wraps the API call in a simple function so the exercise
scripts can stay short and readable.
"""

import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

REQUIRED_VARS = [
    "AZURE_OPENAI_ENDPOINT",
    "AZURE_OPENAI_API_KEY",
    "AZURE_OPENAI_DEPLOYMENT",
    "AZURE_OPENAI_API_VERSION",
]


def _get_client_and_deployment():
    missing = [v for v in REQUIRED_VARS if not os.environ.get(v)]
    if missing:
        raise EnvironmentError(
            f"Missing required environment variable(s): {', '.join(missing)}.\n"
            "See SETUP.md for how to fix this — on the workshop machine, "
            "flag your facilitator; on your own setup, check your .env file."
        )

    client = AzureOpenAI(
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
        api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    )
    deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    return client, deployment


def ask(messages, temperature=0.7):
    """
    Send a list of chat messages to the model and return its reply as a string.

    `messages` follows the standard chat format, e.g.:
        [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello!"},
        ]
    """
    client, deployment = _get_client_and_deployment()
    response = client.chat.completions.create(
        model=deployment,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content


def ask_simple(user_message, system_message=None, temperature=0.7):
    """
    Convenience wrapper for a single-turn question.
    Optionally pass a system_message to set the AI's role/behavior.
    """
    messages = []
    if system_message:
        messages.append({"role": "system", "content": system_message})
    messages.append({"role": "user", "content": user_message})
    return ask(messages, temperature=temperature)
