import os
from openai import OpenAI

def load_env(env_path):
    if os.path.exists(env_path):
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' in line:
                    k, v = line.split('=', 1)
                    k = k.strip()
                    v = v.strip().strip("'").strip('"')
                    os.environ[k] = v

load_env(".env")

api_key = os.environ.get("OPENAI_API_KEY", "")
base_url = "https://api.freemodel.dev/v1" # forced /v1

models_to_test = ["gpt-oss-120b", "gpt-5.5", "gpt-5.4", "gpt-5.4-mini"]

for model in models_to_test:
    try:
        print(f"\n--- Testing model: {model} ---")
        client = OpenAI(api_key=api_key, base_url=base_url)
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Say hello!"}],
            max_tokens=10
        )
        print(f"Success! Response: {response.choices[0].message.content}")
    except Exception as e:
        print(f"Failed for model {model}: {e}")
