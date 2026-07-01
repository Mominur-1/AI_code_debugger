from google import genai
from dotenv import load_dotenv

import os

load_dotenv()

my_api_key = os.getenv("GENAI_API_KEY")

client = genai.Client(api_key=my_api_key)

# Finding error in the code
def error_finding(images, debug_option):

    prompt = """
    You are an expert AI Code Debugger. Analyze the uploaded screenshot of the code error.
    Identify the exact bug or error and explain why it is occurring.
    Provide the explanation in a clear, structured note format using appropriate Markdown headings and bullet points.
    Keep it concise and under 150 words.
    """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )
    return response.text

# Solution Generator
def solution_generator(images, debug_option):
    if debug_option == "Hints":
        prompt = """
        Analyze the uploaded code error screenshot. 
        Provide helpful hints and guiding steps to fix the bug without giving the direct corrected code.
        Format the response in a clean note format using Markdown bullet points. Keep it under 100 words.
        """
    elif debug_option == "Solution with code":
        prompt = """
        Analyze the uploaded code error screenshot.
        Provide the complete corrected code block and a brief explanation of the fix.
        Make sure to wrap the corrected code inside a standard markdown code block .
        Keep the explanation brief and under 150 words.
        """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )
    return response.text