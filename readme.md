1️⃣ README.md
# 🤖 WhatsApp AI Chatbot (Gemini-based)

This project is an **AI-powered WhatsApp bot** that automatically reads your chat, generates intelligent or natural replies using **Google Gemini AI**, and sends responses back into the chat using **PyAutoGUI automation**.

---

## 🚀 Features

- 💬 Reads WhatsApp Web chats automatically using PyAutoGUI.
- 🧠 Generates context-aware responses using **Google Gemini 1.5 Flash**.
- 📋 Copies and pastes text automatically from and to WhatsApp Web.
- 🤖 Mimics natural conversation flow.
- 🔐 Uses `.env` for storing API keys securely.
- 🧰 Lightweight and easy to set up.

---

## 🧠 Tech Stack

- **Python 3.10+**
- **Google Gemini AI API**
- **PyAutoGUI** – for automation
- **Pyperclip** – for clipboard handling
- **dotenv** – for secure environment variable loading
- **Time & Sys I/O** – for timing and output encoding

---

## ⚙️ Setup Instructions

### 1️⃣ Clone this repository
```bash
git clone https://github.com/yourusername/whatsapp-ai-bot.git
cd whatsapp-ai-bot

2️⃣ Create a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate     # On Windows
source venv/bin/activate  # On Mac/Linux

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Add your Gemini API key

Create a .env file in the root directory:

GEMINI_API_KEY=your_api_key_here

5️⃣ Run the bot
python main.py

🧩 How It Works

Opens WhatsApp Web (manually bring the chat window forward).

Automatically selects chat text and copies it.

Sends the conversation to Gemini for analysis.

Generates a natural response.

Pastes the reply into WhatsApp Web and presses Enter.

🧑‍💻 Skills Developed

Python automation (PyAutoGUI)

API integration (Gemini AI)

Secure environment management

Clipboard & UI interaction

Prompt engineering

Version control (Git/GitHub)

📬 Author

👨‍💻 Devang Saxena
📧 Email: dev62767@gmail.com

🔗 LinkedIn: linkedin.com/in/devangsaxena

⭐ If you like this project, don’t forget to star the repo!