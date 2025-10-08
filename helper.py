from google import genai
from dotenv import load_dotenv
import os
from utils.prompts import FIX_PROMPT, IMPROVE_PROMPT, OPTIMIZE_PROMPT

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def run_llm(prompt_template, code_input):
    prompt = prompt_template.replace("{code}", code_input)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.candidates[0].content.parts[0].text

def fix_code(code_input):
    return run_llm(FIX_PROMPT, code_input)

def improve_code(code_input):
    return run_llm(IMPROVE_PROMPT, code_input)

def optimize_code(code_input):
    return run_llm(OPTIMIZE_PROMPT, code_input)
