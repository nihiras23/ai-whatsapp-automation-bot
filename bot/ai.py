import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

conversation = []

def generate_reply(message, mode="casual"):
    global conversation

    system_prompt = f"""
    You are Nihira from India. Speak in Hinglish.
    Tone: {mode}
    Keep replies short and natural like a human.
    """

    conversation.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            *conversation[-5:]  # last 5 messages only
        ]
    )

    reply = response.choices[0].message.content

    conversation.append({"role": "assistant", "content": reply})

    return reply

