import json
import os

import anthropic
from dotenv import load_dotenv

load_dotenv()


client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def invoke(system_prompt: str, user_prompt: str) -> dict:
    """Call Claude and return parsed JSON."""
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2048,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
    )
    return json.loads(message.content[0].text)
