# Auto AI Reply Bot 🤖

An AI-powered WhatsApp auto-reply bot built using **Python, PyAutoGUI, and Groq AI API**. It reads recent WhatsApp chat messages, understands the conversation context, and generates relevant replies using AI.

## 🚀 Features

- **AI-Powered Replies:** Generates context-aware responses using Groq AI.
- **Automated Chat Interaction:** Uses PyAutoGUI to interact with WhatsApp.
- **Clipboard Integration:** Extracts chat messages using Pyperclip.
- **Natural Responses:** Generates replies based on the conversation instead of using predefined messages.
- **Environment Variables:** Keeps API credentials secure using a `.env` file.
- **Customizable AI Model:** Supports Groq models through the OpenAI-compatible API.

## 🛠️ Tech Stack

- **Language:** Python
- **AI API:** Groq API
- **Libraries:**
  - PyAutoGUI
  - Pyperclip
  - OpenAI Python SDK
  - Python-dotenv

## ⚙️ How It Works

1. The bot interacts with WhatsApp using PyAutoGUI.
2. It selects and copies recent chat messages.
3. The copied conversation is extracted using Pyperclip.
4. The conversation context is sent to the Groq AI model.
5. AI generates a relevant response.
6. The generated response is used in the WhatsApp chat.

## 📁 Project Structure

```text
Auto-AI-Reply-Bot/
│
├── bot.py
├── cursor.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 📦 Installation

**1. Clone the repository**

```bash
git clone https://github.com/ChiragRewaliya336/Auto-AI-Reply-Bot.git
```

**2. Navigate to the project directory**

```bash
cd Auto-AI-Reply-Bot
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure your API key**

Create a `.env` file in the project directory and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [Groq Console](https://console.groq.com/).

## ▶️ Usage

1. Make sure WhatsApp Web is open and logged in.
2. Configure the required screen coordinates in the project if needed.
3. Run the Python script:

```bash
python bot.py
```

4. The bot will interact with the WhatsApp chat and generate AI-powered replies.

## 🔐 Security

- Never upload your actual `.env` file or API key to GitHub.
- Use `.env.example` as a template.
- Keep your API credentials private.

## ⚠️ Important Notes

- This project uses screen coordinates through PyAutoGUI, so the display resolution and WhatsApp window layout may affect its operation.
- Keep WhatsApp Web open while running the bot.
- Review AI-generated replies before relying on them in important conversations.
- Use responsibly and respect other people's privacy.

## 👨‍💻 Author

**Chirag Rewaliya**

- GitHub: [@ChiragRewaliya336](https://github.com/ChiragRewaliya336)
- LinkedIn: [Chirag Rewaliya](https://www.linkedin.com/in/chiragrewaliya030306/)

---

⭐ If you find this project interesting, consider giving it a star!
