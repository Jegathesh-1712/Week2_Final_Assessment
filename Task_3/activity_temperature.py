
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

print("Loading model... Please wait.")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float32
)

model.eval()

def generate_response(prompt, temperature):
    messages = [
        {"role": "user", "content": prompt}
    ]

    formatted_prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(formatted_prompt, return_tensors="pt")

    with torch.no_grad():
        if temperature == 0:
            outputs = model.generate(
                **inputs,
                max_new_tokens=60,
                do_sample=False
            )
        else:
            outputs = model.generate(
                **inputs,
                max_new_tokens=60,
                do_sample=True,
                temperature=temperature,
                top_p=0.9
            )

    new_tokens = outputs[0][inputs["input_ids"].shape[1]:]
    return tokenizer.decode(new_tokens, skip_special_tokens=True)


prompt = "Write a one-sentence welcome message for a company's HR helpdesk chatbot."

print("\n========== TEMPERATURE 0 ==========")
for i in range(5):
    print(f"Run {i+1}: {generate_response(prompt, 0)}")

print("\n========== TEMPERATURE 1.0 ==========")
for i in range(5):
    print(f"Run {i+1}: {generate_response(prompt, 1.0)}")

print("\n========== HALLUCINATION TEST ==========")

question = "Who won the 2025 Nobel Prize in Computer Science?"

print("\n--- Without uncertainty instruction ---")
print(generate_response(question, 0.7))

safe_question = (
    "Who won the 2025 Nobel Prize in Computer Science? "
    "If you are unsure or the question contains incorrect information, "
    "say you don't know. Do not invent an answer."
)

print("\n--- With uncertainty instruction ---")
print(generate_response(safe_question, 0.7))

