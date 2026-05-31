from ollama import ChatResponse, chat

with open("output.txt", "r") as f:
    lines = f.read()

prompt = "Does this transcript contain any sensitive data such as telephone numbers, e-mail addresses, addresses? Output the response as JSON with one field being sensitive_detected as a boolean \n" + lines

response: ChatResponse = chat(model='gemma4', messages=[
  {
    'role': 'user',
    'content': prompt,
  },
])

print(response.message.content)