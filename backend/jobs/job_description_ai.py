from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from datetime import datetime, timedelta
import json
import os
import re

load_dotenv()

def generate_job_description(msg):
    api_key = os.getenv("GOOGLE_API_KEY")
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    model = ChatGoogleGenerativeAI(model=model_name, google_api_key=api_key)

    today_date = datetime.now()
    deadline_date = today_date + timedelta(days=7)
    formatted_deadline = deadline_date.strftime("%d/%m/%Y")

    prompt = (
        f"Generate a job description for the following in JSON format only. "
        f"Job Title, Job Description, Department, Job Location, Employment Type, Salary Range (starting with 'RS'), "
        f"Application Deadline (use {formatted_deadline} in DD/MM/YYYY format), Required Qualifications, Preferred Qualifications, Responsibilities. "
        f"Do not include json word at beginning.\n"
        f"Job Title: {msg}"
    )
    try:
        result = model.invoke(prompt)
        # Try to extract JSON from the result
        match = re.search(r'\{.*\}', result.content.replace('\n', ''))
        if match:
            return json.loads(match.group())
        else:
            return {"error": "No JSON found in model output."}
    except Exception as e:
        return {"error": f"Failed to generate job description: {str(e)}"}