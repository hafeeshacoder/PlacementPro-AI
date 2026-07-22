import requests
import os
from dotenv import load_dotenv


load_dotenv()


def ask_ai(prompt):

    api_key = os.getenv("OPENROUTER_API_KEY")


    if not api_key:
        return "API key missing"


    response = requests.post(

        "https://openrouter.ai/api/v1/chat/completions",

        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },

        json={

            "model": "openai/gpt-4.1-mini",

            "messages":[
                {
                    "role":"user",
                    "content":prompt
                }
            ],

            "temperature":0.7,

            "max_tokens":1000
        }
    )


    result=response.json()


    if "choices" in result:
        return result["choices"][0]["message"]["content"]

    else:
        return f"AI Error: {result}"
