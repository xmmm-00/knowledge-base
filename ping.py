import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI(api_key=os.getenv("LLM_API_KEY"),
 base_url=os.getenv("LLM_BASE_URL"))
resp = client.chat.completions.create(
 model=os.getenv("LLM_MODEL"),
 messages=[{"role": "user", "content": "用一句话解释什么是 RAG"}],
 temperature=0,
)
print(resp.choices[0].message.content)
print("tokens:", resp.usage.total_tokens)