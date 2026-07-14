"""
Run this file first, before starting any lab, to confirm your connection
to Azure OpenAI is working.

How to run:
    python check_connection.py

Expected output:
    ✅ Connected! The model responded: "..."
"""

from azure_client import ask_simple

if __name__ == "__main__":
    try:
        reply = ask_simple("Reply with exactly: Connection successful.")
        print("✅ Connected! The model responded:", reply)
    except Exception as e:
        print("❌ Something went wrong. Here's the error:")
        print(e)
        print("\nSee the Troubleshooting section in SETUP.md for how to fix this.")
