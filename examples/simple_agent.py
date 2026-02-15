"""
Simple Agent Example

A basic example to get started with building an AI agent.
"""

from anthropic import Anthropic
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()


def create_simple_agent():
    """Create a simple conversational agent using Claude."""
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    print("Simple Agent Example")
    print("=" * 50)

    user_message = "What are the key components of an agentic AI system?"

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": user_message}
        ]
    )

    print(f"\nUser: {user_message}")
    print(f"\nAgent: {response.content[0].text}")


if __name__ == "__main__":
    create_simple_agent()
