import json

from chatbot.chatbot import FAQChatbot


# --------------------------------------------------
# Load FAQ dataset
# --------------------------------------------------

with open("data/faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)


# --------------------------------------------------
# Load chatbot
# --------------------------------------------------

bot = FAQChatbot("data/faqs.json")


# --------------------------------------------------
# Evaluation variables
# --------------------------------------------------

total_tests = 0
correct_predictions = 0
failed_tests = []

similarity_scores = []


# --------------------------------------------------
# Test every FAQ question and variation
# --------------------------------------------------

for faq in faqs:

    expected_question = faq["question"]

    # Main question + variations
    test_queries = [
        faq["question"],
        *faq.get("variations", [])
    ]

    for query in test_queries:

        total_tests += 1

        result = bot.get_response(query)

        predicted_question = result["question"]
        score = result["score"]

        similarity_scores.append(score)

        # Check whether chatbot found the correct FAQ
        if predicted_question == expected_question:

            correct_predictions += 1

        else:

            failed_tests.append(
                {
                    "query": query,
                    "expected": expected_question,
                    "predicted": predicted_question,
                    "score": score
                }
            )


# --------------------------------------------------
# Calculate metrics
# --------------------------------------------------

accuracy = (
    correct_predictions / total_tests
) * 100

average_similarity = (
    sum(similarity_scores) / len(similarity_scores)
    if similarity_scores
    else 0
)


# --------------------------------------------------
# Display results
# --------------------------------------------------

print("\n" + "=" * 60)
print("FAQ CHATBOT EVALUATION")
print("=" * 60)

print(f"\nTotal test queries     : {total_tests}")
print(f"Correct predictions   : {correct_predictions}")
print(f"Incorrect predictions : {len(failed_tests)}")

print(f"\nAccuracy              : {accuracy:.2f}%")
print(f"Average similarity   : {average_similarity:.3f}")


# --------------------------------------------------
# Display failed cases
# --------------------------------------------------

if failed_tests:

    print("\n" + "-" * 60)
    print("FAILED TEST CASES")
    print("-" * 60)

    for failure in failed_tests:

        print(f"\nQuery: {failure['query']}")
        print(f"Expected: {failure['expected']}")
        print(f"Predicted: {failure['predicted']}")
        print(f"Similarity: {failure['score']:.3f}")

else:

    print("\n🎉 All test queries were matched correctly!")


print("\n" + "=" * 60)