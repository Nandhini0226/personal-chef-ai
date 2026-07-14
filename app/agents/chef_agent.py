import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.prompts.prompts import CHEF_PROMPT

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.3,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

def ask_chef(query: str):

    prompt = f"""
{CHEF_PROMPT}

User Question:
{query}
"""

    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        text = ""
        for block in response.content:
            if block.get("type") == "text":
                text += block.get("text", "")
        return text

    return response.content