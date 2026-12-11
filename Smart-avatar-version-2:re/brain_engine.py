from ollama import generate

# Streaming response
print("Streaming response:")
while True:
        user_input = input("=EXIT TO STOP=#: ")
        if user_input.lower() == "exit":
                break
        print()
        print("=AI=#: ", end="", flush=True)
        for chunk in generate('qwen2.5:1.5b', user_input, stream=True):
                 print(chunk['response'], end='', flush=True)

        print()  # New line at the end
        print()













