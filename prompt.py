def build_prompt(text):
    return f"""
You are a data analyst.

Analyze the following customer review:
1. Identify sentiment (Positive, Negative, Neutral)
2. Provide a short 2-line summary.

Review:
{text}

Return the output in this format:
Sentiment:
Summary:
"""
