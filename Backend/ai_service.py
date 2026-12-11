import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Create Groq client
def get_groq_client():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key is missing")

    return Groq(api_key=api_key)


# Generate AI response
def generate_response(user_message):

    client = get_groq_client()

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Give clear and simple answers."
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content
