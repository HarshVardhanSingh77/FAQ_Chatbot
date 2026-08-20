import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .preprocessing import preprocess_text


class FAQChatbot:

    def __init__(self, faq_path):
        self.faq_path = Path(faq_path)

        # Load FAQ knowledge base
        with self.faq_path.open("r", encoding="utf-8") as file:
            self.faqs = json.load(file)

        # --------------------------------------------------
        # Prepare questions and their variations
        # --------------------------------------------------

        self.question_texts = []
        self.faq_indices = []

        for index, faq in enumerate(self.faqs):

            # Add the main question
            self.question_texts.append(
                preprocess_text(faq["question"])
            )

            self.faq_indices.append(index)

            # Add question variations
            for variation in faq.get("variations", []):

                self.question_texts.append(
                    preprocess_text(variation)
                )

                self.faq_indices.append(index)

        # --------------------------------------------------
        # TF-IDF Vectorizer
        # --------------------------------------------------

        self.vectorizer = TfidfVectorizer()

        self.question_vectors = self.vectorizer.fit_transform(
            self.question_texts
        )

    # ------------------------------------------------------
    # Get chatbot response
    # ------------------------------------------------------

    def get_response(self, user_query):

        # Handle empty input
        if not user_query or not user_query.strip():
            return {
                "answer": "Please enter a question.",
                "question": None,
                "score": 0.0
            }

        # Preprocess user query
        processed_query = preprocess_text(user_query)

        # Handle meaningless input
        if not processed_query:
            return {
                "answer": "Please enter a meaningful question.",
                "question": None,
                "score": 0.0
            }

        # Convert user query into TF-IDF vector
        query_vector = self.vectorizer.transform(
            [processed_query]
        )

        # Calculate cosine similarity
        similarities = cosine_similarity(
            query_vector,
            self.question_vectors
        )[0]

        # Find the most similar question/variation
        best_index = similarities.argmax()

        best_score = similarities[best_index]

        # Map the matched variation back to its FAQ
        faq_index = self.faq_indices[best_index]

        # Confidence threshold
        if best_score < 0.20:
            return {
                "answer": (
                    "Sorry, I couldn't find a relevant answer "
                    "in my FAQ knowledge base."
                ),
                "question": None,
                "score": best_score
            }

        # Get the corresponding FAQ
        best_faq = self.faqs[faq_index]

        return {
            "answer": best_faq["answer"],
            "question": best_faq["question"],
            "score": best_score
        }