
# Activity 2: Monthly AI Cost Estimation

chats_per_day = 300
days_per_month = 30

input_tokens_per_chat = 1200
output_tokens_per_chat = 300

# GPT-5.4 mini pricing per 1 million tokens
input_price = 0.75
output_price = 4.50

# Monthly token usage
monthly_chats = chats_per_day * days_per_month

total_input_tokens = monthly_chats * input_tokens_per_chat
total_output_tokens = monthly_chats * output_tokens_per_chat

# Calculate costs
input_cost = (total_input_tokens / 1_000_000) * input_price
output_cost = (total_output_tokens / 1_000_000) * output_price

total_cost = input_cost + output_cost

# Display results
print("===== MONTHLY AI COST ESTIMATION =====")
print("Model: GPT-5.4 mini")
print("Monthly chats:", monthly_chats)
print("Total input tokens:", total_input_tokens)
print("Total output tokens:", total_output_tokens)
print("Input cost: $", round(input_cost, 2))
print("Output cost: $", round(output_cost, 2))
print("Total monthly cost: $", round(total_cost, 2))
