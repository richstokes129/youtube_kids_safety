from ollama import ChatResponse, chat

text = [""]

with open("output.txt", "r") as f:
    text = f.readlines()

prompt = 'Format the following text into paragraphs, do not change the contents of the text. \n'

for line in text:
    prompt += line

response: ChatResponse = chat(model='gemma4', messages=[
  {
    'role': 'user',
    'content': prompt,
  },
])

formatted_text: str = response.message.content

prompt = 'Generate a YouTube summary from this transcript. Provide only the summary so that I can copy it directly into YouTube \n' +  formatted_text

response: ChatResponse = chat(model='gemma4', messages=[
  {
    'role': 'user',
    'content': prompt,
  },
])

with open("summary.md", "w") as f:
    f.write(response.message.content)


