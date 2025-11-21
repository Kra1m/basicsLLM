import requests
import json

url = "https://api.openai.com/v1/chat/completions"

headers= {
    "Content-Type": "application/json",
    "Authorization": "Bearer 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"}

data = {
    "model": "gpt-4o-mini",
    "messages": [
        {"role": "user", "content": "Explain what is token in LLM"},
    ]
}

response = requests.post(url, headers=headers, json=data)

result = response.json()


print(result["choices"][0]["message"]["content"])