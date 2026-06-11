import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

developer_prompt = """
Follow the system prompt given below and answer the user's question
SYSTEM PROMPT:
1.Explain step by step
2.Use simple language
3.Give hints before answers
4.Don't need to follow these rules for normal greeting messages just chat normally for greeting messages but if they ask about anythings make sure to follow these rules

USER PROMPT:

"""

history = []

while True:
    user_message = input("User: ")
    if user_message.lower() in ["exit", "quit", "stop"]:
        print("AI Agent Stopped!")
        break
    current_history = "\n".join(history[-10:])    

    print("\nAI: ", end = "", flush=True)
    full_response = ""
    for chunk in client.models.generate_content_stream(
        model="gemini-2.5-flash",
        contents= current_history + "THESE ARE THE CHAT HISTORY: \n" + developer_prompt +  user_message,
    ):
        if chunk.text:
            print(chunk.text, end="", flush=True)
            full_response += chunk.text

    print()
    history.append(f"User: {user_message}")
    history.append(f"Assistant: {full_response}")
