
# =====================================
# TASK 2: EMBEDDINGS AND SEMANTIC SEARCH
# =====================================

import numpy as np
from sentence_transformers import SentenceTransformer

# Step 1: Create 12 FAQ questions

faqs = [
    # HR FAQs
    {
        "department": "HR",
        "question": "What is the annual leave policy?",
        "answer": "Employees receive annual leave according to company policy."
    },
    {
        "department": "HR",
        "question": "How can I apply for sick leave?",
        "answer": "Employees can apply for sick leave through the HR portal."
    },
    {
        "department": "HR",
        "question": "What are the work from home rules?",
        "answer": "Employees must get manager approval to work from home."
    },
    {
        "department": "HR",
        "question": "How can I update my personal details?",
        "answer": "Contact the HR department to update personal information."
    },

    # IT FAQs
    {
        "department": "IT",
        "question": "How do I reset my password?",
        "answer": "Use the password reset option on the company login page."
    },
    {
        "department": "IT",
        "question": "What should I do if my laptop is not working?",
        "answer": "Contact the IT support team for technical assistance."
    },
    {
        "department": "IT",
        "question": "How can I connect to the company VPN?",
        "answer": "Install the company VPN application and sign in."
    },
    {
        "department": "IT",
        "question": "How do I report a software issue?",
        "answer": "Create a support ticket with the IT helpdesk."
    },

    # Payroll FAQs
    {
        "department": "Payroll",
        "question": "When is the monthly salary credited?",
        "answer": "Salary is credited on the last working day of each month."
    },
    {
        "department": "Payroll",
        "question": "How can I download my payslip?",
        "answer": "Employees can download payslips from the payroll portal."
    },
    {
        "department": "Payroll",
        "question": "Why was my salary deducted?",
        "answer": "Salary deductions may occur due to leave or tax adjustments."
    },
    {
        "department": "Payroll",
        "question": "How can I update my bank account details?",
        "answer": "Contact the payroll department to update bank details."
    }
]

print("Total FAQs:", len(faqs))

for faq in faqs:
    print(faq["department"], "-", faq["question"])

# Step 2: Generate embeddings

print("\nGenerating FAQ embeddings...")

# Load the sentence transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Extract FAQ questions
faq_questions = [faq["question"] for faq in faqs]

# Convert questions into numerical embeddings
faq_embeddings = model.encode(faq_questions)

print("Embeddings generated successfully!")
print("Total FAQ embeddings:", len(faq_embeddings))
print("Embedding shape:", faq_embeddings.shape)

# Step 3: Implement cosine similarity using NumPy

def cosine_similarity(a, b):
    dot_product = np.dot(a, b)

    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    similarity = dot_product / (norm_a * norm_b)

    return float(similarity)


# Test cosine similarity

similarity_score = cosine_similarity(
    faq_embeddings[0],
    faq_embeddings[1]
)

print("\nCosine Similarity Test")
print("Similarity Score:", similarity_score)

# Step 4: Implement semantic search

def semantic_search(query, top_k=3):

    # Convert user query into an embedding
    query_embedding = model.encode([query])[0]

    # Calculate similarity with all FAQ embeddings
    scores = []

    for i, faq_embedding in enumerate(faq_embeddings):
        score = cosine_similarity(query_embedding, faq_embedding)
        scores.append((i, score))

    # Sort results by highest similarity
    scores.sort(key=lambda x: x[1], reverse=True)

    # Return top matching FAQs
    results = []

    for index, score in scores[:top_k]:
        results.append({
            "question": faqs[index]["question"],
            "answer": faqs[index]["answer"],
            "department": faqs[index]["department"],
            "similarity": round(score, 4)
        })

    return results


# Test semantic search

print("\nSemantic Search Test")

query = "I cannot log in"

results = semantic_search(query, top_k=3)

for result in results:
    print("\nQuestion:", result["question"])
    print("Answer:", result["answer"])
    print("Department:", result["department"])
    print("Similarity:", result["similarity"])

# Step 5: Implement keyword search

def keyword_search(query):

    query_words = query.lower().split()

    results = []

    for faq in faqs:
        question = faq["question"].lower()

        # Count matching query words
        match_count = sum(
            1 for word in query_words if word in question
        )

        if match_count > 0:
            results.append({
                "question": faq["question"],
                "answer": faq["answer"],
                "department": faq["department"],
                "matches": match_count
            })

    # Sort by number of matching words
    results.sort(
        key=lambda x: x["matches"],
        reverse=True
    )

    return results


# Test keyword search

print("\nKeyword Search Test")

query = "salary"

keyword_results = keyword_search(query)

for result in keyword_results:
    print("\nQuestion:", result["question"])
    print("Answer:", result["answer"])
    print("Department:", result["department"])
    print("Matching words:", result["matches"])

# Step 6: Test all three assessment queries

test_queries = [
    "I cannot log in",
    "when is salary credited",
    "work from home rules"
]

print("\n========== SEARCH COMPARISON ==========")

for query in test_queries:

    print("\nUser Query:", query)

    # Keyword search
    print("\n--- Keyword Search ---")
    keyword_results = keyword_search(query)

    if keyword_results:
        for result in keyword_results[:3]:
            print("-", result["question"])
    else:
        print("No matching results found.")

    # Semantic search
    print("\n--- Semantic Search ---")
    semantic_results = semantic_search(query, top_k=3)

    for result in semantic_results:
        print(
            "-",
            result["question"],
            "| Similarity:",
            result["similarity"]
        )

    print("\n" + "=" * 45)

# Step 7: Save search comparison results

import csv

with open("Task_2/comparison_results.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Query",
        "Keyword result",
        "Semantic result"
    ])

    for query in test_queries:

        keyword_results = keyword_search(query)
        semantic_results = semantic_search(query, top_k=3)

        keyword_answer = (
            keyword_results[0]["question"]
            if keyword_results else "No match"
        )

        semantic_answer = (
            semantic_results[0]["question"]
            if semantic_results else "No match"
        )

        writer.writerow([
            query,
            keyword_answer,
            semantic_answer
        ])

print("\nComparison results saved successfully!")
