import datetime
import json

# --- PROJECT 1: ENHANCED RULE-BASED CHATBOT ---
# Requirements: Pattern matching, Intents, Knowledge Base, Interaction, Logging [cite: 29, 30, 31, 32]

class SyntecxChatbot:
    def __init__(self):
        # Knowledge base for domain-specific questions 
        self.knowledge_base = {
            "ai": "Artificial Intelligence is a field of CS that aims to create systems capable of performing tasks that typically require human intelligence.",
            "machine learning": "ML is a subset of AI that focuses on the use of data and algorithms to imitate the way humans learn.",
            "syntecxhub": "Syntecxhub is a platform that provides internship projects in Web Dev, UI/UX, Data Science, and AI[cite: 9, 10].",
            "internship": "Interns must complete at least one project per task to get a certificate[cite: 49, 51].",
            "contact": "You can reach out at info@syntecxhub.com or visit www.syntecxhub.com[cite: 58, 59]."
        }
        self.log_file = "chat_history.txt"

    def log_chat(self, user_text, bot_text):
        """Logs the conversation with a timestamp to a text file[cite: 32, 33]."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_file, "a") as f:
            f.write(f"[{timestamp}] User: {user_text}\n")
            f.write(f"[{timestamp}] Bot: {bot_text}\n\n")

    def get_response(self, text):
        """Processes user input using simple pattern matching[cite: 29, 30]."""
        text = text.lower()

        # Intent: Greetings
        if any(word in text for word in ["hi", "hello", "hey", "salam"]):
            return "Hello! I am your Syntecxhub Assistant. How can I help you with your AI internship today?"

        # Intent: Help
        elif "help" in text or "commands" in text:
            return "I can help you with AI concepts, internship details, or contact info. Try asking 'What is AI?'"

        # Intent: Small Talk
        elif "how are you" in text:
            return "I'm functioning perfectly! Ready to help you with your Project 1."

        # Intent: Domain Knowledge (Looping through knowledge base) 
        for key in self.knowledge_base:
            if key in text:
                return self.knowledge_base[key]

        # Intent: Exit
        if "bye" in text or "exit" in text:
            return "Goodbye! Don't forget to upload your code to GitHub."

        # Default fallback response
        return "I'm sorry, I don't have information on that. Could you please rephrase or ask about AI/Syntecxhub?"

    def start_chat(self):
        """Main loop for the interactive console[cite: 32]."""
        print("--- SYNTECXHUB AI CHATBOT ACTIVE ---")
        print("(Type 'exit' or 'bye' to quit)")
        
        while True:
            user_input = input("You: ").strip()
            if not user_input:
                continue
                
            response = self.get_response(user_input)
            print(f"Bot: {response}")
            
            self.log_chat(user_input, response)
            
            if any(word in user_input.lower() for word in ["bye", "exit"]):
                break

if __name__ == "__main__":
    bot = SyntecxChatbot()
    bot.start_chat()