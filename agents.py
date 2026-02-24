# agents.py
import openai
import asyncio
from prompts import SYSTEM_INSTRUCTIONS

# 無料モデルの布陣
MODELS = {
    "源内": "google/gemini-2.0-flash-exp:free",
    "壱ノ助": "google/gemini-2.0-flash-exp:free",
    "弐ノ介": "meta-llama/llama-3.3-70b-instruct:free",
    "参ノ介": "anthropic/claude-3.5-haiku:free",
    "肆ノ介": "qwen/qwen-2.5-72b-instruct:free",
    "伍ノ介": "google/gemini-2.0-flash-exp:free"
}

async def call_openrouter(agent_name, user_input, api_key):
    client = openai.AsyncOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    
    response = await client.chat.completions.create(
        model=MODELS[agent_name],
        messages=[
            {"role": "system", "content": SYSTEM_INSTRUCTIONS[agent_name]},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content