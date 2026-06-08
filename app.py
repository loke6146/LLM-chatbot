from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create OpenRouter client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

print("Hello LLM Chatbot")
print("Type 'exit' to quit.\n")

# Conversation memory
messages = [
    {
        "role": "system",
        "content": """
You are a helpful assistant.

Rules:
- Be honest if unsure.
- Do not pretend to have real-time information.
- Be concise and helpful.
- Do not make up facts.
"""
    }
]

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Save user message
    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
    model="deepseek/deepseek-chat-v3-0324",
    messages=messages,
    stream=True
    )

    print("\nAI: ", end="")

    reply = ""

    for chunk in response:
        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)
            reply += content

    print("\n")

    # Save assistant reply
    messages.append({
        "role": "assistant",
        "content": reply
    })