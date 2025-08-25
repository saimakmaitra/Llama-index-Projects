from transformers import pipeline

generator = pipeline("text-generation", model="EleutherAI/gpt-neo-1.3B")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    result = generator(user_input, max_new_tokens=100, do_sample=True)
    generated = result[0]["generated_text"]

    answer = generated[len(user_input):].strip()
    print("AI:", answer)