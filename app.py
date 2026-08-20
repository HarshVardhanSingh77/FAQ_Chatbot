import streamlit as st

from chatbot.chatbot import FAQChatbot


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)


# --------------------------------------------------
# Load chatbot
# --------------------------------------------------

@st.cache_resource
def load_chatbot():
    return FAQChatbot("data/faqs.json")


bot = load_chatbot()


# --------------------------------------------------
# Session state
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("🤖 FAQ Chatbot")

st.caption(
    "Your intelligent FAQ assistant powered by NLP, "
    "TF-IDF and cosine similarity."
)


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.header("About")

    st.write(
        "This chatbot uses Natural Language Processing "
        "to find the most relevant answer from an FAQ "
        "knowledge base."
    )

    st.divider()

    st.subheader("Technologies")

    st.write("🐍 Python")
    st.write("🧠 NLP")
    st.write("📊 TF-IDF")
    st.write("📐 Cosine Similarity")
    st.write("🎈 Streamlit")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# --------------------------------------------------
# Display previous messages
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            if message.get("question"):

                with st.expander("🔎 Matching details"):
                    st.write(
                        f"**Matched FAQ:** "
                        f"{message['question']}"
                    )

                    st.write(
                        f"**Similarity score:** "
                        f"{message['score']:.3f}"
                    )


# --------------------------------------------------
# Chat input
# --------------------------------------------------

user_question = st.chat_input(
    "Ask a question about the FAQ..."
)


# --------------------------------------------------
# Process user question
# --------------------------------------------------

if user_question:

    # Display user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):
        st.markdown(user_question)


    # Get chatbot response
    result = bot.get_response(user_question)


    # Store assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["answer"],
            "question": result["question"],
            "score": result["score"]
        }
    )


    # Display assistant response
    with st.chat_message("assistant"):

        st.markdown(result["answer"])

        if result["question"]:

            with st.expander("🔎 Matching details"):

                st.write(
                    f"**Matched FAQ:** "
                    f"{result['question']}"
                )

                st.write(
                    f"**Similarity score:** "
                    f"{result['score']:.3f}"
                )