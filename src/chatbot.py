import json
import random
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class AdvancedChatbot:
    def __init__(self):
        # Load intents
        base = os.path.dirname(os.path.abspath(__file__))
        intents_path = os.path.join(base, "..", "data", "intents.json")
        with open(intents_path, "r") as f:
            data = json.load(f)

        self.intents = data["intents"]
        self.context_memory = ""    # stores recent conversation

        # Prepare training data
        self.tags = []
        training_sentences = []

        for intent in self.intents:
            for pattern in intent["patterns"]:
                training_sentences.append(pattern)
                self.tags.append(intent["tag"])

        # Create TF-IDF model
        self.vectorizer = TfidfVectorizer()
        self.X = self.vectorizer.fit_transform(training_sentences)

    def get_intent(self, user_text):
        texts = [user_text]
        input_vec = self.vectorizer.transform(texts)

        similarities = cosine_similarity(input_vec, self.X)
        best_index = similarities.argmax()
        best_score = similarities[0][best_index]

        if best_score < 0.40:  # threshold for fallback
            return "fallback"

        return self.tags[best_index]

    def respond(self, user_text):
        # Update context memory
        self.context_memory = user_text

        intent = self.get_intent(user_text)

        for data in self.intents:
            if data["tag"] == intent:
                return random.choice(data["responses"])

        return "I'm not sure I understood that. Could you clarify?"
