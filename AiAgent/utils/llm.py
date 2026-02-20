# import os, time
# from dotenv import load_dotenv
# from google import genai
# import config
#
# load_dotenv()
#
# client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
#
# SYSTEM_PROMPT = """
# You are part of an automated AI marketing campaign generator.
# Always follow instructions carefully and produce clean structured output.
# """
#
# def ask_llm(prompt):
#     for attempt in range(config.MAX_RETRIES):
#         try:
#             response = client.models.generate_content(
#                 model="gemini-2.0-flash",
#                 contents=SYSTEM_PROMPT + "\n\n" + prompt,
#             )
#             return response.text
#
#         except Exception as e:
#             print(f"⚠️ LLM Error (attempt {attempt+1}): {e}")
#             time.sleep(2)
#
#     return "ERROR: Failed after retries"
#
#
# from openai import OpenAI
#
# grok_client = OpenAI(
#     api_key=os.getenv("GROK_API_KEY"),
#     base_url="https://api.x.ai/v1",
# )
#
# def ask_grok(prompt):
#     response = grok_client.chat.completions.create(
#         model="grok-imagine-video",
#         messages=[{"role": "user", "content": prompt}],
#     )
#     return response.choices[0].message.content

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

def ask_llm(prompt):
    print("🧠 Using OpenRouter Llama3...")

    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )

    return response.choices[0].message.content

# Special LLM for landing page
def ask_landing_llm(prompt):
    print("🌐 Using Arcee Trinity for HTML...")
    return call_model("arcee-ai/trinity-large-preview:free", prompt)

# Generic model caller
def call_model(model, prompt):
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )
    return response.choices[0].message.content
