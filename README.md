# 🤖 FAQ_Chatbot

An NLP-based FAQ chatbot that uses TF-IDF vectorization and cosine similarity to retrieve the most relevant answer from a predefined FAQ knowledge base.

## 📌 Project Overview

FAQ_Chatbot is a retrieval-based chatbot designed to answer frequently asked questions.

The system processes a user's question, compares it with questions and variations stored in the FAQ dataset, and returns the most relevant answer.

If the similarity score is below a predefined threshold, the chatbot provides a fallback response instead of returning an unrelated answer.


## 🖥️ Demo

The chatbot provides an interactive Streamlit interface where users can ask questions and receive answers from the FAQ knowledge base.

![FAQ Chatbot Demo](screenshots/chatbot_demo.png)

## ✨ Features

- Natural Language Processing based FAQ retrieval
- Text preprocessing
- TF-IDF vectorization
- Cosine similarity matching
- Question variations for improved matching
- Confidence-based fallback handling
- Interactive Streamlit web interface
- Chat history
- Clear chat functionality
- FAQ matching details
- Basic chatbot evaluation

## 🧠 How It Works

The chatbot follows this pipeline:

User Question
        ↓
Text Preprocessing
        ↓
TF-IDF Vectorization
        ↓
Cosine Similarity
        ↓
Best Matching FAQ
        ↓
Confidence Check
        ↓
Answer / Fallback Response

## 🛠️ Technologies Used

- Python
- Scikit-learn
- Streamlit
- JSON
- Natural Language Processing
- TF-IDF
- Cosine Similarity

## 📂 Project Structure

```text
FAQ_Chatbot/
│
├── chatbot/
│   ├── __init__.py
│   ├── chatbot.py
│   └── preprocessing.py
│
├── data/
│   └── faqs.json
│
├── app.py
├── evaluate_chatbot.py
├── test_chatbot.py
├── requirements.txt
├── README.md
└── .gitignore



## ⚙️ Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
```

Move into the project directory:

```bash
cd FAQ_Chatbot
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing

Run the chatbot test:

```bash
python test_chatbot.py
```

Run the evaluation:

```bash
python evaluate_chatbot.py
```

## 📊 Evaluation

The current FAQ retrieval system was evaluated using the questions and variations present in the FAQ dataset.

Current evaluation:

- Total test queries: **44**
- Correct predictions: **43**
- Incorrect predictions: **1**
- Accuracy: **97.73%**
- Average similarity: **1.000**

One admission-related query was incorrectly matched with another admission-related FAQ because the two questions contained similar vocabulary.

This is a known limitation of the current TF-IDF-based retrieval approach.

## ⚠️ Limitations

- The chatbot works with the available FAQ knowledge base.
- TF-IDF primarily relies on word-level similarity.
- Questions with very similar vocabulary can sometimes be confused.
- The chatbot does not generate new answers; it retrieves answers from the existing FAQ dataset.
- The knowledge base needs to be updated when new FAQs are added.

## 🚀 Future Improvements

Possible future improvements include:

- Better semantic similarity using sentence embeddings
- Improved intent classification
- More extensive FAQ datasets
- Better handling of spelling mistakes
- Multilingual support
- Deployment as a public web application
- User feedback collection
- Improved conversation context

## 👨‍💻 Author

**Harsh Vardhan Singh**
