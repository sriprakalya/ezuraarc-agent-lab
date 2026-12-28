
import os
from dotenv import load_dotenv
from google import genai

# Load the API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)

# Store the complete conversation here
history = []

print("\n===== Gemini Terminal Chat =====")
print("Type 'exit' to end the conversation.\n")

while True:
    user_message = input("You: ")

    if user_message.strip().lower() == "exit":
        print("Chat ended. Goodbye!")
        break

    if not user_message.strip():
        continue

    # Add the user's message to conversation history
    history.append({
        "type": "user_input",
        "content": [{"type": "text", "text": user_message}]
    })

    # Send the complete conversation history to Gemini
    interaction = client.interactions.create(
        model="gemini-helium",
        input=history,
        store=False
    )

    # Save Gemini's response steps in the history
    history.extend(
        step.model_dump() for step in (interaction.steps or [])
    )

    print("\nGemini:", interaction.output_text, "\n")
