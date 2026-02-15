from fastapi import FastAPI
from pydantic import BaseModel
from prompt import build_prompt
from llm_service import call_llm
from utils import clean_text, parse_output

app = FastAPI()   # 👈 THIS LINE IS CRITICAL

class TextRequest(BaseModel):
    text: str

@app.post("/analyze")
def analyze_text(request: TextRequest):
    cleaned_text = clean_text(request.text)
    prompt = build_prompt(cleaned_text)
    llm_output = call_llm(prompt)
    sentiment, summary = parse_output(llm_output)

    return {
        "sentiment": sentiment,
        "summary": summary
    }
