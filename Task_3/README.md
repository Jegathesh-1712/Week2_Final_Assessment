
# Task 3 – LLM Evaluation

## Activity 1 – Token Counting
Used the tiktoken library to calculate word counts, token counts, and words per token for four text samples.

## Activity 2 – Cost Estimation
Estimated monthly API costs using 300 chats per day, with 1,200 input tokens and 300 output tokens per chat.

## Activity 3 – Temperature Experiment
Used a local language model to generate five responses at temperature 0 and five responses at temperature 1.0.

**Observation:** Temperature 0 produced more consistent responses, while temperature 1.0 produced more varied responses.


### Activity 4 – Hallucination Test

**Question:** Who won the 2025 Nobel Prize in Computer Science?

**Without uncertainty instruction:** The model generated an answer with unsupported names and details.

**With uncertainty instruction:** The model still generated an unsupported answer instead of admitting uncertainty.

**Conclusion:** The experiment shows that language models can produce incorrect information confidently. Adding an instruction to say "I don't know" may help, but it does not guarantee factual accuracy. Important information should always be verified using reliable sources.