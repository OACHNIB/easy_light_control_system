import ollama
response = ollama.chat(model='ollama3.1', messages=({'role':'user','content':'你好，ollama!'},))
print(response['message']['content'])