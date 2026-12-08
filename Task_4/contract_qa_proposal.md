
# Technical Proposal: Contract Question-Answering System

## 1. Problem Statement

The organisation needs a system that can answer questions from a 60-page contract accurately. Users should be able to ask questions in natural language and receive answers supported by relevant contract information.

## 2. Recommended Approach

I recommend using Retrieval-Augmented Generation (RAG).

The system will:
1. Upload and extract text from the 60-page contract.
2. Divide the document into smaller text sections.
3. Convert the sections into embeddings.
4. Store the embeddings in a vector database.
5. Convert the user's question into an embedding.
6. Retrieve the most relevant contract sections.
7. Use a language model to generate an answer based only on the retrieved information.
8. Display the answer with relevant page references.

If the contract does not contain the answer, the system should clearly say that the information was not found.

## 3. Data Requirements

- The original 60-page contract in PDF format.
- Extracted contract text with page numbers.
- Document sections and relevant metadata.
- User questions for testing.
- Verified answers prepared by a legal expert for evaluation.

## 4. Evaluation Metrics and Targets

| Metric | Target |
|---|---|
| Answer accuracy | At least 90% |
| Retrieval relevance | At least 90% |
| Citation correctness | At least 95% |
| Unsupported answers | Below 5% |
| Response time | Under 10 seconds per question |

These are proposed targets and should be validated during testing.

## 5. Estimated Build Time

| Development Stage | Estimated Time |
|---|---|
| Document preparation | 1 day |
| Text extraction and chunking | 1 day |
| Embedding and vector database setup | 1 day |
| RAG implementation | 2 days |
| Testing and evaluation | 2 days |
| Total | 7 working days |

## 6. Key Trade-offs

**Advantages:**
- Answers are based on the actual contract.
- Relevant page references improve traceability.
- Users can ask questions in natural language.
- The contract can be updated when a new version is available.

**Limitations:**
- Poor-quality scanned documents may affect text extraction.
- Incorrect retrieval can lead to incomplete answers.
- Setup and maintenance require additional effort.
- Legal experts must verify important answers.

## 7. Human Review and Safety

- A legal professional must verify important contract interpretations.
- The system must not invent missing contract information.
- Confidential contract data must be protected.
- AI-generated answers must not replace professional legal advice.

## 8. Conclusion

A RAG-based contract question-answering system is a suitable approach because it retrieves relevant information from the actual contract before generating answers. It improves document accessibility, saves manual searching time and provides traceable answers. Human review remains essential for legal decisions.
