# 3-Minute Presentation: Contract Question-Answering System

## 1. Introduction

Good morning everyone.

Today, I am presenting my proposed solution for a Contract Question-Answering System.

The problem is that employees and business teams need to search through lengthy contracts to find specific information. Manually searching a 60-page contract takes time and effort.

## 2. Proposed Solution

My recommended solution is Retrieval-Augmented Generation, also known as RAG.

The system first extracts text from the contract and divides it into smaller sections. It converts these sections into embeddings and stores them in a vector database.

When a user asks a question, the system retrieves the most relevant sections and uses a language model to generate an answer based on that information.

The answer also includes relevant page references so users can verify the information.

## 3. Benefits

The main benefits are:

- Faster contract information retrieval.
- Answers based on the actual contract.
- Relevant page references for verification.
- Reduced manual searching.
- Better accessibility through natural-language questions.

## 4. Evaluation and Human Review

I propose an answer accuracy target of at least 90%, retrieval relevance of at least 90%, and citation correctness of at least 95%.

The estimated development time is seven working days.

A legal professional must review important contract interpretations. The system must not invent answers when information is missing.

## 5. Why Not Just Ask ChatGPT?

We can use ChatGPT to ask general questions, but a dedicated RAG system retrieves information from the organisation's actual contract.

It can provide relevant contract references, control which documents are used, and support a more consistent and traceable workflow.

It also allows the organisation to apply its own security and access controls.

## 6. Conclusion

In conclusion, a RAG-based Contract Question-Answering System can reduce manual searching time and make contract information easier to access.

However, AI should support legal professionals rather than replace their decisions.

Thank you.