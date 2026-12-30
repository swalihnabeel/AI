# Step 1: Import required libraries

import os
from dotenv import load_dotenv
from groq import Groq


# Step 2: Load environment variables

load_dotenv()


# Step 3: Get API key

api_key = os.getenv("GROQ_API_KEY")


# Step 4: Create Groq client

client = Groq(api_key=api_key)


# Step 5: Send a message to the AI

response = client.chat.completions.create(

    model="openai/gpt-oss-120b",

    messages=[
        {
            "role": "user",
            "content": "Explain Artificial Intelligence in simple words."
        }
    ]
)


# Step 6: Display AI response

print(response.choices[0].message.content)