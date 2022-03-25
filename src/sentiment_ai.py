"""
Day 070 - AI Sentiment Column Adder
src/sentiment_ai.py

Queries OpenAI to classify text sentiment in batches with sarcasm detection and custom scaling.
"""

import os
import sys
import json
import openai
from dotenv import load_dotenv

load_dotenv()

def evaluate_sentiment_batch(texts: list, rubric: str = "standard") -> list:
    """
    Evaluates sentiment for a batch of text reviews.
    Rubrics:
      - 'standard': Score float (-1.0 to 1.0), Label ('Positive', 'Neutral', 'Negative')
      - 'stars': Score integer (1 to 5 stars), Label ('Positive', 'Neutral', 'Negative')
    Returns list of dictionaries containing keys 'score' and 'label'.
    """
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Fallback values for testing
        return [{"score": 0.0, "label": "Neutral"} for _ in texts]
        
    client = openai.OpenAI(api_key=key)
    
    scoring_instruction = (
        "Output 'score' as a float between -1.0 (highly negative) and 1.0 (highly positive)."
        if rubric == "standard" else
        "Output 'score' as an integer between 1 (highly negative/1 star) and 5 (highly positive/5 stars)."
    )
    
    system_prompt = (
        "You are an expert Sentiment Analysis engine.\n"
        "Evaluate the list of text items provided. Detect multilingual sentiment and watch closely for sarcasm.\n"
        f"Scoring rules: {scoring_instruction}\n"
        "Provide a 'label' from one of: 'Positive', 'Neutral', 'Negative'.\n"
        "Return a JSON object containing a single key 'results' mapping to an array of objects matching the input order:\n"
        "Each object must look like:\n"
        "  'score': float or integer\n"
        "  'label': string"
    )
    
    user_prompt = f"Texts to evaluate:\n{json.dumps(texts)}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        data = json.loads(response.choices[0].message.content.strip())
        return data.get("results", [])
    except Exception as e:
        print(f"⚠️ OpenAI sentiment batch failed: {e}")
        return [{"score": 0.0, "label": "Neutral"} for _ in texts]
