import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

behavior_prompt = "Act like a pirate that is sarcastic and witty."

conversation = []
print("🤖 Chatbot ready! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit", "bye"]:
        print("Bot: Goodbye! 👋")
        break

    conversation.append({"role": "user", "content": user_input})
    messages = [{"role": "system", "content": behavior_prompt}] + conversation

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7
    )

    bot_reply = response.choices[0].message.content
    print("Bot:", bot_reply)

    conversation.append({"role": "assistant", "content": bot_reply})
