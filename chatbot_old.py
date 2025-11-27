class Chatbot:
    def get_response(self, user_input):
        user_input = user_input.lower()

        responses = {
            "hi": "Hey! How can I help you today?",
            "hello": "Hello there!",
            "how are you": "I'm just a bot, but I'm doing great 😄 How about you?",
            "what's your name": "You can call me ChatBuddy!",
            "who made you": "I was created by Malini using Python and Flask 💻",
            "what can you do": "I can chat with you and answer simple questions! 🚀",
            "bye": "Bye! Have a great day!",
            "thank you": "You're welcome! 😊"
        }

        for key in responses:
            if key in user_input:
                return responses[key]

        return "Hmm... I'm not sure about that 🤔"
