# BaatCheet AI Bot 🤖

BaatCheet AI Bot is a Python-based chat automation bot that reads messages from your screen, analyzes conversations using OpenAI GPT, and replies in the style of "Rana" — mixing Hindi and English naturally.

## Features
- Automatically reads chat messages using **PyAutoGUI**.
- Copies chat history with **Pyperclip** and processes it.
- Generates context-aware replies with **OpenAI GPT-4.1-mini**.
- Only responds to messages from others (ignores Rana’s own messages).
- Auto-pastes responses back into the chat.
- Handles long chat histories efficiently.

## Installation
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd BaatCheetAIBot
(Optional) Create a virtual environment:

bash
Copy code
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Add your OpenAI API key in a .env file:

env
Copy code
OPENAI_API_KEY=your_api_key_here
Usage
Open your chat window (WhatsApp/Desktop/Web).

Run the bot:

bash
Copy code
python pyauto.py
The bot will automatically select the chat, copy messages, generate replies, and paste them in real-time.

Technologies
Python

PyAutoGUI – GUI automation

Pyperclip – Clipboard operations

OpenAI API – Chat completion

dotenv – Environment variable management

Notes
Designed for desktop environments.

Works best when the chat window is in a fixed position.

Ensure your OpenAI API key has sufficient usage limits.