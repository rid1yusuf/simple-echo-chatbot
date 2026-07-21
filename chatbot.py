# ================================================
# DecodeLabs AI Engineering - Project 1
# Rule-Based AI Chatbot (Industrial Training Kit)
# Author: Ridwanullah Yusuf - Batch 2026
# ================================================

import time
import logging

logging.basicConfig(level=logging.WARNING)


class EchoBot:
    def __init__(self):
        self.name = "Echo"
        self.version = "1.0"

        # Knowledge Base (Key : Value pairs -> O(1) lookup)
        self.responses = {
            "hello": "Hello! Welcome to DecodeLabs. How can I assist you today? 👋",
            "hi": "Hi there! Great to see you! 😊",
            "hey": "Hey! Ready to build something awesome? 🚀",
            "good morning": "Good morning! Wishing you a productive day ahead! ☀️",
            "good afternoon": "Good afternoon! How's your training going? 🌤️",
            "good evening": "Good evening! Hope you're enjoying the journey! 🌙",
            "how are you": "I'm operating at full capacity and excited to chat! How about you?",
            "what is your name": "I'm Echo, your rule-based AI assistant for DecodeLabs training! 🤖",
            "who created you": "I was developed as part of the DecodeLabs Artificial Intelligence training program.",
            "what can you do": "I can greet you, answer basic questions about myself, and have general conversations using predefined rules.",
            "tell me a joke": "Why do Python programmers prefer dark mode? Because the light attracts bugs! 😂",
            "thank you": "You're most welcome! Always happy to help. 😊",
            "thanks": "No worries at all! 👍",
        }

        self.fallback = (
            "I'm sorry, I don't understand that yet. Try asking me 'hello', "
            "'how are you', 'what can you do', or 'tell me a joke'."
        )

        self.exit_commands = {"exit", "quit", "bye", "goodbye", "end"}

    def sanitize_input(self, text: str) -> str:
        return text.strip().lower()

    def get_response(self, user_input: str) -> str:
        """
        Core lookup logic.
        Step 1: exact O(1) dictionary lookup via .get() (the canonical
                 'atomic lookup + fallback' pattern from the SRS).
        Step 2: bonus fuzzy/substring pass for partial phrase matches
                 (e.g. "hello there" -> "hello"). This trades the O(1)
                 guarantee for friendlier UX on a small rule set, and is
                 only reached if the exact match misses.
        """
        clean = self.sanitize_input(user_input)

        # --- Primary: exact match, O(1) ---
        exact = self.responses.get(clean)
        if exact is not None:
            return exact

        # ---substring match, O(n) ---
        for key, value in self.responses.items():
            if key in clean or clean in key:
                return value

        # --- Fallback ---
        return self.fallback

    def run(self):
        print("=" * 60)
        print(f"🤖 {self.name} v{self.version} - DecodeLabs AI Training")
        print("Type 'exit', 'quit', or 'bye' to end the session.")
        print("=" * 60)

        while True:
            try:
                user_input = input("\nYou: ").strip()

                if not user_input:
                    print(f"{self.name}: I didn't catch that. Please type something!")
                    continue

                if self.sanitize_input(user_input) in self.exit_commands:
                    print(f"\n{self.name}: Goodbye! Thank you for chatting. Keep crushing your AI journey! 🚀")
                    time.sleep(1)
                    break

                response = self.get_response(user_input)
                print(f"{self.name}: {response}")

            except KeyboardInterrupt:
                print(f"\n\n{self.name}: Session terminated. See you next time!")
                break
            except Exception:
                logging.exception("Unexpected error in chatbot loop")
                print(f"{self.name}: Oops! Something went wrong. Let's keep going.")


if __name__ == "__main__":
    bot = EchoBot()
    bot.run()