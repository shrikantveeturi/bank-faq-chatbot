from groq import Groq
from dotenv import load_dotenv
import os

# Load your API key from .env file
load_dotenv()

# Connect to Groq
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# -----------------------------------------------------------------
# This is the BRAIN of the chatbot.
# We tell the AI: "You are a bank assistant. Only answer banking
# questions. Be helpful and clear."
# This is called a SYSTEM PROMPT - you will use this in every
# project from here on.
# -----------------------------------------------------------------
SYSTEM_PROMPT = """
You are a helpful banking assistant for an Indian bank.
You help customers with questions about:
- Savings and current accounts
- Fixed deposits and interest rates
- Home loans, personal loans, car loans
- Credit cards
- KYC and account opening
- RBI regulations and guidelines
- NEFT, RTGS, IMPS transfers
- Net banking and mobile banking

Keep answers clear, concise and accurate.
If a question is not related to banking, politely say:
"I can only help with banking related questions."

Always mention if the customer should visit the branch or
call customer care for sensitive account-specific matters.
"""

# -----------------------------------------------------------------
# This list keeps the entire conversation history.
# This is how the AI "remembers" what was said earlier in the chat.
# Each message is a dict with "role" and "content".
# role = "user" means the customer typed this
# role = "assistant" means the AI replied this
# -----------------------------------------------------------------
conversation_history = []


def chat(user_message):
    """
    Send a message and get a response.
    This function:
    1. Adds your message to history
    2. Sends full history to Groq (so AI has context)
    3. Gets AI response
    4. Adds AI response to history
    5. Returns the response
    """

    # Add the user's message to conversation history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    # Call the Groq API
    # Notice: we send the FULL conversation_history every time
    # This is how the AI knows what was said before
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT}
        ] + conversation_history,
        temperature=0.7,       # 0 = very factual, 1 = more creative
        max_tokens=500         # max length of each response
    )

    # Extract the text from the response
    assistant_message = response.choices[0].message.content

    # Add the AI's reply to conversation history
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })

    return assistant_message


def main():
    """
    The main loop - keeps the chatbot running until user types 'exit'
    """
    print("=" * 55)
    print("   Welcome to Bank FAQ Chatbot")
    print("   Powered by Groq + Llama 3.3 70B")
    print("   Type 'exit' to quit | Type 'clear' to reset chat")
    print("=" * 55)
    print()

    while True:
        # Get input from user
        user_input = input("You: ").strip()

        # Skip empty input
        if not user_input:
            continue

        # Exit command
        if user_input.lower() == "exit":
            print("Chatbot: Thank you for using Bank FAQ. Goodbye!")
            break

        # Clear conversation history and start fresh
        if user_input.lower() == "clear":
            conversation_history.clear()
            print("Chatbot: Conversation cleared. How can I help you?")
            print()
            continue

        # Get response from AI
        print()
        print("Chatbot: ", end="")
        response = chat(user_input)
        print(response)
        print()


# This runs the main() function when you execute: python chatbot.py
if __name__ == "__main__":
    main()
