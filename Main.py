"""
🤖 WhatsApp Chat Reply Bot (Gemini + PyAutoGUI)
-------------------------------------------------
A fun little bot I made that automatically reads your WhatsApp chats,
sends them to Google's Gemini AI, and replies back like a real person 😄

⚠️ Note:
- You’ll have to adjust the screen coordinates according to your WhatsApp window.
- Make sure you have your Gemini API key inside a `.env` file as GEMINI_API_KEY.
"""

import pyautogui
import pyperclip
import time
import google.generativeai as genai
import sys
import io
import os
from dotenv import load_dotenv

# --- Fix encoding issues for emojis ---
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

# --- Load environment variables ---
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("❌ Error: Gemini API key not found. Please add it in .env file.")
    exit()

# --- Configure Gemini model ---
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

print("👉 Bring your WhatsApp chat window to the front... starting in 3 seconds")
time.sleep(3)

# --- Step 1: Focus WhatsApp window ---
pyautogui.click(950, 1055)
time.sleep(1)

# --- Step 2: Select chat text ---
pyautogui.moveTo(678, 310)
pyautogui.mouseDown()
pyautogui.moveTo(1584, 932, duration=1)
pyautogui.mouseUp()
time.sleep(0.5)

# --- Step 3: Copy selected chat ---
pyautogui.hotkey("ctrl", "c")
time.sleep(0.5)
chat_text = pyperclip.paste()

if not chat_text.strip():
    print("❌ No chat text detected. Try adjusting coordinates.")
    exit()

print("✅ Copied Chats:\n")
print(chat_text)

# --- Step 4: Send chat to Gemini for a reply ---
print("\n🤖 Generating reply from Gemini...\n")
response = model.generate_content(
    f"These are my chats:\n{chat_text}\n\nPlease reply naturally as if you are continuing the conversation."
)
reply_text = response.text.strip()
print("✅ Gemini's Reply:\n", reply_text)

# --- Step 5: Paste and send reply in WhatsApp ---
pyperclip.copy(reply_text)
pyautogui.click(838, 984)
time.sleep(0.5)
pyautogui.hotkey("ctrl", "v")
time.sleep(0.3)
pyautogui.press("enter")

print("\n🎉 Reply sent successfully!")
