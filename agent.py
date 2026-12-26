

import os
from dotenv import load_dotenv
from google import genai

from rag import AgricultureRAG
from weather import get_weather
from crop_recommendation import recommend_crop

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


class AgricultureAgent:

    def __init__(self):

        self.rag = AgricultureRAG()

        self.client = None

        if API_KEY:
            self.client = genai.Client(
                api_key=API_KEY
            )

    def ask_question(self, question):

        context = self.rag.get_context(question)

        if not self.client:
            return (
                "Gemini API key is missing.\n\n"
                f"Relevant agriculture information:\n{context}"
            )

        prompt = f"""
        You are an AI Smart Agriculture Assistant.

        Answer farmers in simple language.

        Relevant agricultural knowledge:
        {context}

        Farmer's question:
        {question}

        Provide:
        1. Explanation
        2. Practical suggestions
        3. Important precautions

        Do not invent agricultural facts.
        """

        try:
            response = self.client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text or "No response generated."

        except Exception as e:
            return f"Gemini API error: {str(e)}"

    def crop_advice(
        self,
        nitrogen,
        phosphorus,
        potassium,
        ph,
        temperature,
        humidity,
        rainfall
    ):

        return recommend_crop(
            nitrogen,
            phosphorus,
            potassium,
            ph,
            temperature,
            humidity,
            rainfall
        )

    def weather_advice(self, city):

        return get_weather(city)

