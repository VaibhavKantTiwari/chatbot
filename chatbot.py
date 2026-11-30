import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
client = genai.Client()

while True:
    question = input("You: ")

    if question.lower() == "quit":
        break

    answer = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=question
    )

    print("Gemini:", answer.text)