import json
import random
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords

# Download NLTK data files (only first time)
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('stopwords')

# Initialize tools
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# Load intents from JSON
with open("intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)["intents"]

class Chatbot:
    def preprocess(self, text):
        words = nltk.word_tokenize(text.lower())
        words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
        return words

    def get_response(self, user_input):
        user_words = self.preprocess(user_input)
        
        # Match user input with patterns
        for intent in intents:
            for pattern in intent["patterns"]:
                pattern_words = self.preprocess(pattern)
                if any(word in user_words for word in pattern_words):
                    return random.choice(intent["responses"])
        
        return "Sorry, I didn’t quite get that 😅. Could you rephrase?"

# Create chatbot instance
chatbot = Chatbot()
