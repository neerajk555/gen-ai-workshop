# Environment Setup

Follow this once at the start of the workshop. It takes about 5 minutes.

## If you're using the workshop's VS Code environment (most participants)

If you're working in the browser-based VS Code your facilitator gave you a link to, most of this is already done for you. You just need to:

### 1. Open a terminal in VS Code

`Terminal` menu → `New Terminal` (or `` Ctrl+` `` / `` Cmd+` ``).

### 2. Clone this repository

```bash
git clone https://github.com/<your-org>/genai-workshop-labs.git
cd genai-workshop-labs
```

*(Your facilitator will give you the exact URL if it's different from the placeholder above.)*

### 3. Create a Python virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

You'll know it worked if you see `(venv)` at the start of your terminal prompt.

### 4. Install the required packages

```bash
pip install -r requirements.txt
```

### 5. Check your connection to Azure OpenAI

Your facilitator has already set up the Azure OpenAI connection details for you as environment variables on this machine — you should **not** need to create a `.env` file yourself. Confirm it's working:

```bash
python check_connection.py
```

If you see `✅ Connected! The model responded: ...` — you're ready for Lab 1.

If you see an error instead, see **Troubleshooting** below.

---

## If you're running this on your own laptop or Azure resource

If you're setting this up independently (not on the workshop's shared machine), you'll need your own Azure OpenAI resource.

### 1. Clone the repository and set up Python (same as steps 1–4 above)

### 2. Create your own `.env` file

Copy the example file:

```bash
cp .env.example .env
```

Open `.env` in VS Code and fill in your own values:

```
AZURE_OPENAI_ENDPOINT=https://<your-resource-name>.openai.azure.com
AZURE_OPENAI_API_KEY=<your-key>
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini
AZURE_OPENAI_API_VERSION=2024-08-01-preview
```

You can find these values in the Azure Portal, under your Azure OpenAI resource → **Keys and Endpoint**, and under **Model deployments** for the deployment name.

### 3. Run the connection check

```bash
python check_connection.py
```

---

## Troubleshooting

**`ModuleNotFoundError: No module named 'openai'` (or `'dotenv'`)**
Your virtual environment isn't active, or packages didn't install. Run:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**`EnvironmentError: Missing required environment variables...`**
The script can't find your Azure OpenAI connection details.
- On the workshop machine: raise your hand, this is a facilitator-side setup issue.
- On your own machine: check that your `.env` file exists in the repository's root folder (not inside a subfolder) and that all four values are filled in with no extra quotes or spaces.

**`AuthenticationError` or `401` error**
Your API key is wrong or expired. On the workshop machine, flag the facilitator. On your own setup, double-check the key you copied from the Azure Portal.

**`NotFoundError` mentioning the deployment name**
Your `AZURE_OPENAI_DEPLOYMENT` value doesn't match the actual deployment name in your Azure OpenAI resource. Deployment names are set when the model is deployed — check **Model deployments** in the Azure Portal for the exact name (it's often, but not always, the same as the model name).

**The script runs but hangs with no output**
Check your internet connection. If you're on the workshop Wi-Fi and others are having the same issue, it may be a shared quota limit — flag the facilitator.

**I closed my terminal / restarted VS Code and now nothing works**
Just reopen a terminal and reactivate your virtual environment:
```bash
cd genai-workshop-labs
source venv/bin/activate
```
