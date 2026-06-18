# 🤖 Discord AI Chatbot

An AI-powered Discord bot with NLP-based intent classification, achieving **80–85% accuracy** on test inputs. Built with Python, discord.py, and scikit-learn.

## ✨ Features

- **Intent Classification** — Detects user intent (greetings, help, jokes, weather, etc.) using a TF-IDF + Logistic Regression pipeline
- **Confidence Thresholding** — Falls back gracefully when confidence is low
- **Logging & Error Handling** — Structured logs with both file and console output
- **Slash-ready Commands** — `!ping`, `!help_me`, and extensible command prefix system

## 🗂️ Project Structure

```
discord-ai-chatbot/
├── src/
│   ├── bot.py               # Main bot entry point
│   ├── intent_classifier.py # NLP model (TF-IDF + Logistic Regression)
│   ├── response_handler.py  # Intent → response mapping
│   └── config.py            # Environment config
├── tests/
│   └── test_classifier.py   # Unit tests
├── data/                    # Model artifacts (auto-generated)
├── .env.example
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Crocobeats/discord-ai-chatbot.git
cd discord-ai-chatbot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables
```bash
cp .env.example .env
# Edit .env and add your Discord bot token
```

### 4. Run the bot
```bash
python src/bot.py
```

## 🧠 How It Works

1. User sends a message in Discord
2. The message is preprocessed (lowercased, punctuation stripped)
3. A trained **TF-IDF vectorizer + Logistic Regression** classifier predicts the intent
4. If confidence < 50%, the bot falls back to an "unknown" response
5. A random response is selected from the matching intent pool

## 🧪 Running Tests

```bash
python tests/test_classifier.py
```

## 📦 Tech Stack

- `discord.py` — Discord API wrapper
- `scikit-learn` — ML pipeline (TF-IDF + Logistic Regression)
- `python-dotenv` — Environment management
- `logging` — Structured application logs

## 📄 License

MIT License — feel free to use and extend!
