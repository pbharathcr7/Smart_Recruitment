import os
import re
import json
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

class ResumeAnalyzer:
    def __init__(self):
        load_dotenv()
        api_key = os.getenv("GOOGLE_API_KEY")
        model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        self.llm = ChatGoogleGenerativeAI(model=model_name, google_api_key=api_key)
        self.prompt = (
            "You are an HR assistant. Evaluate this resume based on the job description and the required skills. "
            "Score the resume on relevance, experience, skills match, and formatting. "
            "The output should only be in JSON format with a maximum score of 10. Do not give any other explanation. "
            "Resume: {resume_text} "
            "Job description: {job_description} "
            "Skills: {required_skills} "
        )

    def analyze(self, resume_text, job_description, required_skills) -> dict:
        prompt_filled = self.prompt.format(
            resume_text=resume_text,
            job_description=job_description,
            required_skills=required_skills
        )
        try:
            result = self.llm.invoke(prompt_filled)
            # Try to extract JSON from the result
            match = re.search(r'\{.*\}', result.content.replace('\n', ''))
            if match:
                return json.loads(match.group())
            else:
                return {"error": "No JSON found in model output."}
        except Exception as e:
            return {"error": f"Failed to analyze resume: {str(e)}"}
