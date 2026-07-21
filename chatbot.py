# ================================================
# DecodeLabs AI Engineering - Project 1
# Rule-Based AI Chatbot (Industrial Training Kit)
# Author: [Your Name] - Batch 2026
# ================================================

import sys
import time

class DecodeBot:
    def __init__(self):
        self.name = "DecodeBot"
        self.version = "1.0"
        
        # Knowledge Base - Easily expandable
        self.responses = {
            "hello": "Hello! Welcome to DecodeLabs. How can I assist you today? 👋",
            "hi": "Hi there! Great to see you! 😊",
            "hey": "Hey! Ready to build something awesome? 🚀",
            
            "good morning": "Good morning! Wishing you a productive day ahead! ☀️",
            "good afternoon": "Good afternoon! How's your training going? 🌤️",
            "good evening": "Good evening! Hope you're enjoying the journey! 🌙",
            
            "how are you": "I'm operating at full capacity and excited to chat! How about you?",
            "what is your name": f"I'm {self.name}, your rule-based AI assistant for DecodeLabs training! 🤖",
            "who created you": "I was developed as part of the DecodeLabs Artificial Intelligence training program.",
            
            "thank you": "You're most welcome! Always happy to help. 😊",
            "thanks": "No worries at all! 👍",
            
            "what can you do": "I can greet you, answer basic questions about myself, and have general conversations using predefined rules.",
            "tell me a joke": "Why do Python programmers prefer dark mode? Because the light attracts bugs! 😂",
        }
        
        self.exit_commands = {"exit", "quit", "bye", "goodbye", "end"}
    
    def sanitize_input(self, text: str) -> str:
        """Clean and normalize user input"""
        return text.strip().lower()
    
    def get_response(self, user_input: str) -> str:
        """Get appropriate response using dictionary lookup"""
        clean = self.sanitize_input(user_input)
        
        # Direct match
        if clean in self.responses:
            return self.responses[clean]
        
        # Partial matching for better UX
        for key in self.responses:
            if key in clean or clean in key:
                return self.responses[key]
        
        # Fallback response
        return "I'm sorry, I don't understand that yet. Try asking me 'hello', 'how are you', 'what can you do', or 'tell me a joke'."
    
    def run(self):
        print("=" * 60)
        print(f"🤖 {self.name} v{self.version} - DecodeLabs AI Training")
        print("Type 'exit', 'quit', or 'bye' to end the session.")
        print("=" * 60)
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if not user_input:
                    print("DecodeBot: I didn't catch that. Please type something!")
                    continue
                
                if self.sanitize_input(user_input) in self.exit_commands:
                    print(f"\nDecodeBot: Goodbye! Thank you for chatting. Keep crushing your AI journey! 🚀")
                    time.sleep(1)
                    break
                
                response = self.get_response(user_input)
                print(f"DecodeBot: {response}")
                
            except KeyboardInterrupt:
                print("\n\nDecodeBot: Session terminated. See you next time!")
                break
            except Exception as e:
                print("DecodeBot: Oops! Something went wrong. Let's keep going.")


# ====================== MAIN ======================
if __name__ == "__main__":
    bot = DecodeBot()
    bot.run()