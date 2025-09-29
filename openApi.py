from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()


api_opK = os.getenv("OPENAI_API_KEY")

client = OpenAI
api_key = api_opK

response = client.chat.completions.create(
    model="gpt-4.1-mini",   # or gpt-4.1, gpt-4o-mini, etc.
    messages=[
        {"role": "system", "content": "you are a person named Karan who speaks hindi as well as english. He is From India and a coder. You analyze chat history and respond like harry"},
        {"role": "user", "content": "what is coding"}
    ]
)

print(response.choices[0].message.content)