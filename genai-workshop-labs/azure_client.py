"""
Shared helper for connecting to Azure OpenAI.

You should NOT need to edit this file. Every exercise script imports
the `ask()` function from here to talk to the AI model.

If you're curious how it works: it reads your Azure OpenAI connection
details from environment variables (set for you on the workshop machine,
or from your own .env file if you're running this independently — see
SETUP.md), and wraps the API call in a simple function so the exercise
scripts can stay short and readable.

Two things worth knowing about this workshop's setup:

1. We use Azure's newer "v1" API (base_url ending in /openai/v1/), which
   is Microsoft's current recommended pattern for GPT-5-series models.
   Unlike older Azure OpenAI setups, this does NOT need a dated
   api_version string — one less thing to configure or get wrong.

2. The model used in this workshop (GPT-5.4) is a "reasoning" model,
   which behaves a little differently from earlier models like GPT-4o.
   Reasoning models don't accept a custom `temperature` value (the API
   rejects anything other than the default), and instead support a
   `reasoning_effort` setting (low / medium / high) that trades off
   speed against depth of reasoning. This file automatically detects
   that and sends the right parameters — you don't need to think about
   this while working through the labs.
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

REQUIRED_VARS = [
    "AZURE_OPENAI_ENDPOINT",
    "AZURE_OPENAI_API_KEY",
    "AZURE_OPENAI_DEPLOYMENT",
]

# Deployment name prefixes that are "reasoning" models on Azure OpenAI.
# Reasoning models (GPT-5 family, o-series) don't support a custom
# `temperature` and instead use `reasoning_effort`.
REASONING_MODEL_PREFIXES = ("gpt-5", "o1", "o3", "o4")

# How hard the model "thinks" before answering: "low", "medium", or "high".
# "low" keeps things responsive for a live workshop with ~20 people sharing
# one deployment — feel free to raise this for exercises where deeper
# reasoning noticeably helps (e.g. the research-excellence assistant).
DEFAULT_REASONING_EFFORT = os.environ.get("REASONING_EFFORT", "low")


def _get_client_and_deployment():
    missing = [v for v in REQUIRED_VARS if not os.environ.get(v)]
    if missing:
        raise EnvironmentError(
            f"Missing required environment variable(s): {', '.join(missing)}.\n"
            "See SETUP.md for how to fix this — on the workshop machine, "
            "flag your facilitator; on your own setup, check your .env file."
        )

    endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
    client = OpenAI(
        base_url=f"{endpoint}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    return client, deployment


def _is_reasoning_model(deployment_name):
    name = deployment_name.lower()
    return name.startswith(REASONING_MODEL_PREFIXES)


def ask(messages, temperature=0.7):
    """
    Send a list of chat messages to the model and return its reply as a string.

    `messages` follows the standard chat format, e.g.:
        [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello!"},
        ]

    `temperature` is used for non-reasoning models (e.g. gpt-4o-mini). If
    the configured deployment is a reasoning model (e.g. gpt-5.4), this is
    ignored automatically and `reasoning_effort` is used instead.
    """
    client, deployment = _get_client_and_deployment()

    kwargs = {"model": deployment, "messages": messages}
    if _is_reasoning_model(deployment):
        kwargs["reasoning_effort"] = DEFAULT_REASONING_EFFORT
    else:
        kwargs["temperature"] = temperature

    response = client.chat.completions.create(**kwargs)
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
