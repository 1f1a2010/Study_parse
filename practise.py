import ollama

response = ollama.chat(
    model='phi3',
    messages=[{'role': 'user', 'content': 'List 3 facts about Mercury the element'}]
)

print(response['message']['content'])