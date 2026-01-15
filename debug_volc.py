from openai import OpenAI
import os

# Configuration from the user/sidebar
API_KEY = "d8311ce4-8b8a-4678-9f9e-350cbd22ab63"
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"
MODEL = "deepseek-v3-2-251201"

print(f"Testing connection to {BASE_URL} with model {MODEL}...")

try:
    client = OpenAI(
        api_key=API_KEY,
        base_url=BASE_URL
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "Hello, are you online?"}],
        max_tokens=10
    )
    
    print("✅ Success!")
    print("Response:", response.choices[0].message.content)

except Exception as e:
    print("❌ Failed!")
    print("Error:", str(e))
