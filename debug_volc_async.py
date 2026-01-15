from openai import AsyncOpenAI
import asyncio
import os

# Configuration from the user/sidebar
API_KEY = "d8311ce4-8b8a-4678-9f9e-350cbd22ab63"
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"
MODEL = "deepseek-v3-2-251201"

async def main():
    print(f"Testing Async connection to {BASE_URL} with model {MODEL}...")
    try:
        client = AsyncOpenAI(
            api_key=API_KEY,
            base_url=BASE_URL
        )

        response = await client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": "Async Hello!"}],
            max_tokens=10
        )
        
        print("✅ Async Success!")
        print("Response:", response.choices[0].message.content)

    except Exception as e:
        print("❌ Async Failed!")
        print("Error:", str(e))

if __name__ == "__main__":
    asyncio.run(main())
