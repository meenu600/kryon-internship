from getpass import getpass
from openai import OpenAI

token = getpass("Paste your HuggingFace token (nothing will show as you type): ")
client = OpenAI(base_url="https://router.huggingface.co/v1", api_key=token)

models = [
    "openai/gpt-oss-120b",
    "openai/gpt-oss-120b:cheapest",
    "Qwen/Qwen3-30B-A3B-Instruct-2507",
    "deepseek-ai/DeepSeek-V3.2",
]

for model in models:
    try:
        r = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "In 2 sentences, what is a token in a large language model?"}],
            max_tokens=200,
        )
        print(f"WORKED with model={model}")
        print(r.choices[0].message.content)
        break
    except Exception as e:
        print(f"Failed with {model}: {str(e)[:300]}")
