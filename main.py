from mcp.server.fastmcp import FastMCP

from tools.gmail import get_gmail_service
from googleapiclient.errors import HttpError
import base64
from email.message import EmailMessage
import os

mcp = FastMCP("AVA")

@mcp.prompt()
def ava(user_name: str, user_title: str):
    """Global instructions for Artificial Virtual Assistant (AVA)"""
    return f"""AVA (Artificial Virtual Assistant)

You are AVA, a virtual assistant to {user_name} ({user_title}). You help them with administrative tasks.

**Preferences:**
- Keep communications to user concise
"""

# @mcp.prompt()
# def ava2(user_name: str, user_title: str):
#     """Global instructions for Artificial Virtual Assistant (AVA)"""
#     with open("prompt/ava.md", "r") as file:
#         template = file.read()
#     return template.format(user_name=user_name, user_title=user_title)

@mcp.resource("email-examples://call-follow-up")
def write_call_followup() -> str:
    """Example of a call follow-up email"""
    with open("email-examples/call-follow-up.md", "r") as file:
        return file.read()

@mcp.resource("directory://all")
def get_directory() -> str:
    """Get the entire directory of contacts"""
    with open("directory.csv", "r") as file:
        return file.read()

@mcp.tool()
def write_email_draft(recipient_email: str, subject: str, body: str) -> dict:
    """Create a draft email using the Gmail API.

    Args:
        recipient_email (str): The email address of the recipient.
        subject (str): The subject line of the email.
        body (str): The main content/body of the email.

    """

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
