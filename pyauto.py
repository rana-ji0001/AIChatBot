import pyautogui
import time
import pyperclip
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()


api_opK = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_opK)


def last_message_not_rana(chat_history: str) -> bool:
    # Take the last non-empty line
    lines = [l for l in chat_history.split("\n") if l.strip()]
    if not lines:
        return False
    return "राणा 🐺:" not in lines[-1]


# Give yourself 3 seconds to open the correct window
time.sleep(1)
# Step 1: Click at (1192, 1168)
pyautogui.click(1192, 1168)
time.sleep(1)  # small pause
while True:

    # Step 2: Drag from (538, 170) to (1840, 1018)
    pyautogui.moveTo(888, 295)
    pyautogui.dragTo(1016, 1026, duration=1, button="left")

    # Step 3: Copy (Ctrl+C)
    pyautogui.hotkey("ctrl", "c")
    time.sleep(0.5)

    # Step 4: Store copied text in a variable
    chat_history = pyperclip.paste()

    # Print or use the variable
    print("Copied Text:\n", chat_history)
    if last_message_not_rana(chat_history):
        response = client.chat.completions.create(
            model="gpt-4.1-mini",  # or gpt-4.1, gpt-4o-mini, etc.
            messages=[
                {
                    "role": "system",
                    "content": "you are a person named राणा 🐺 who speaks hindi as well as english."\
                    "You are from India and you are a frank guy with good humour.You analyze chat history and respond like राणा 🐺."\
                    "Output should be the next chat response (text mesaage only)",
                },
                {"role": "user", "content": chat_history},
            ],
        )

        response = response.choices[0].message.content
        pyperclip.copy(response)

        # -------- Step B: Paste text somewhere else --------
        # Click at (1055, 1055)
        pyautogui.click(1055, 1055)
        time.sleep(0.5)

        # Paste (Ctrl+V)
        pyautogui.hotkey("ctrl", "v")

        # Press Enter
        pyautogui.press("enter")
