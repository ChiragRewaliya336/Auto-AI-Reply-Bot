import pyautogui
import pyperclip
import time
from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)
pyautogui.FAILSAFE = True
def is_last_message_from_sender(chat_log, sender_name="Chirag"):
    messages = chat_log.strip().splitlines()
    if not messages:
        return False
    if sender_name not in messages[-1]:
        return True
    return False
pyautogui.click(1235, 1043)
time.sleep(1)
while True:
    pyautogui.moveTo(919, 239)
    pyautogui.dragTo(1845, 885, duration=1, button='left')
    time.sleep(0.5)
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5)
    chatHistory = pyperclip.paste()
    pyautogui.click(1039, 987)
    print("Chat History:", chatHistory)
    print(is_last_message_from_sender(chatHistory))
    if is_last_message_from_sender(chatHistory):
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": """
                        You are Chirag. Read the chat and reply to the latest message
                        as Chirag, not as the other person.

                        Match Chirag's casual Hinglish texting style.
                        Reply like a normal Indian college friend.
                        Keep it short, natural and context-aware.
                        Use simple everyday language, not formal or robotic words.
                        Don't explain or repeat the conversation.
                        Return only the message Chirag would send.
                        """
                    },
                    {
                        "role": "user",
                        "content": chatHistory
                    }
                ]
            )
            respond = response.choices[0].message.content.strip()
            print("\nAI Reply:", respond)
            pyperclip.copy(respond)
            pyautogui.click(1029, 947)
            time.sleep(1)
            pyautogui.hotkey('ctrl', 'v')
            time.sleep(1)
            pyautogui.press('enter')
        except Exception as e:
            print("Error:", e)
    else:
        print("Last message is from Chirag. Waiting...")
    time.sleep(2)
