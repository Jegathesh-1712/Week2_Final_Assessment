
# ==========================================
# TASK 3: TOKENS, COST, TEMPERATURE AND HALLUCINATION
# ==========================================

import tiktoken

# Step 1: Create four sample texts

texts = [
    "Artificial Intelligence helps businesses automate tasks.",
    "Machine learning allows computers to learn from data.",
    "Employees can access their salary details through the payroll portal.",
    "Semantic search understands the meaning of a user's question."
]

# Step 2: Load tokenizer

encoding = tiktoken.get_encoding("cl100k_base")

print("========== TOKEN COUNTING ==========")

total_words = 0
total_tokens = 0

# Step 3: Count tokens and words

for i, text in enumerate(texts, start=1):

    tokens = encoding.encode(text)

    word_count = len(text.split())
    token_count = len(tokens)

    words_per_token = (
        word_count / token_count
        if token_count > 0 else 0
    )

    total_words += word_count
    total_tokens += token_count

    print(f"\nText {i}: {text}")
    print("Word Count:", word_count)
    print("Token Count:", token_count)
    print("Words per Token:", round(words_per_token, 2))

# Step 4: Calculate overall words per token

overall_ratio = total_words / total_tokens

print("\n========== SUMMARY ==========")
print("Total Words:", total_words)
print("Total Tokens:", total_tokens)
print("Overall Words per Token:", round(overall_ratio, 2))
