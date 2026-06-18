import random

RESPONSES = {
    "greeting": [
        "Hey there! How can I help you today? 👋",
        "Hello! What's on your mind?",
        "Hi! Ready to assist you! 😊",
    ],
    "farewell": [
        "Goodbye! Have a great day! 👋",
        "See you later! Take care!",
        "Bye! Come back anytime! 😊",
    ],
    "help": [
        "Here's what I can do:\n• Answer questions\n• Tell jokes\n• Check weather info\nType `!help_me` for command list.",
        "I'm here to help! Try asking me something or use `!help_me` for commands.",
    ],
    "weather": [
        "I can't fetch live weather right now, but you can check https://weather.com for updates! ☁️",
        "Weather data isn't connected yet — try a weather site for now! 🌤️",
    ],
    "joke": [
        "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
        "Why did the Python developer wear glasses? Because they couldn't C! 🐍",
        "I told a joke about UDP once. I don't know if anyone got it. 😄",
    ],
    "thanks": [
        "You're welcome! Happy to help! 😊",
        "Anytime! Let me know if you need anything else.",
        "Glad I could help! 🙌",
    ],
    "unknown": [
        "I'm not sure I understood that. Could you rephrase? 🤔",
        "Hmm, that's a tricky one. Try asking differently!",
        "I didn't quite catch that. Can you clarify?",
    ],
}

LOW_CONFIDENCE_THRESHOLD = 0.5


class ResponseHandler:
    def get_response(self, intent: str, confidence: float) -> str:
        if confidence < LOW_CONFIDENCE_THRESHOLD:
            intent = "unknown"
        options = RESPONSES.get(intent, RESPONSES["unknown"])
        return random.choice(options)
