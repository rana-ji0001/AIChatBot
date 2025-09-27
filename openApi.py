from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()


api_opK = os.getenv("OPENAI_API_KEY")

def aiProcess(command):
    client = OpenAI(
    api_key = api_opK
)
    response = client.chat.completions.create(
        model="gpt-4.1-mini",   # or gpt-4.1, gpt-4o-mini, etc.
        messages=[
            {"role": "system", "content": "you are a AI named Alina skilled in task like Alexa and Google Assistant give short responses"},
            {"role": "user", "content": "what is coding"}
        ]
    )

    return response.choices[0].message.content