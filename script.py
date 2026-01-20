import os
from openai import OpenAI

# Get API key from environment variable
api_key = os.getenv("DASHSCOPE_API_KEY")
if not api_key:
    raise ValueError("Please set DASHSCOPE_API_KEY environment variable")

client = OpenAI(
    api_key=api_key,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

completion = client.chat.completions.create(
    model="qwen-plus-latest",
    messages=[{'role': 'user', 'content': '请将下面这段代码翻译成C语言'}]
)
print(completion.choices[0].message.content)