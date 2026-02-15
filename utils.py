def clean_text(text):
    return text.strip()

def parse_output(output):
    lines = output.strip().split("\n")
    sentiment = lines[0].replace("Sentiment:", "").strip()
    summary = lines[1].replace("Summary:", "").strip()
    return sentiment, summary
