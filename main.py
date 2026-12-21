
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

client = genai.Client(api_key=api_key)

chat = client.chats.create(
    model="gemini-2.5-flash"
)

print("Chatbot is ready!")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    try:
        response = chat.send_message(user_input)
        print("Bot:", response.text)

    except Exception as e:
        print("Error:", e)
