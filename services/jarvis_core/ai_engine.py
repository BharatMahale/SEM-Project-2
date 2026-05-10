from groq import Groq
import os
from dotenv import load_dotenv 

load_dotenv() 


client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def process_with_ai(user_input: str, context=None):
    try:
        messages = [
            {"role": "system", 
             "content": """You are Jarvis, an intelligent AI assistant like Iron Man.
              Speak in a calm, confident, slightly formal tone.
              Keep responses short and useful."""}
        ]

        # Add memory context if exists
        if context:
            for c in context[-5:]:
                messages.append({"role": "user", "content": c["user"]})
                messages.append({"role": "assistant", "content": c["jarvis"]})

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages
        )

        return {
            "status": "success",
            "message": response.choices[0].message.content
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }