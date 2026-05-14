import requests

# Project configuration using the provided Hugging Face token
API_URL = "https://huggingface.co/?activityType=like&feedType=following"
HEADERS = {"Authorization": "Bearer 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"}

def get_sentiment(text):
    """Sends text to Hugging Face and returns the sentiment result."""
    payload = {"inputs": text}
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    
    if response.status_code == 200:
        # Returns the top result: {'label': 'POSITIVE', 'score': 0.99}
        return response.json()[0][0]
    else:
        return {"error": f"API Error {response.status_code}"}

if __name__== "__main__":
    print("--- Agile Sentiment Analysis Tool ---")
    review = input("Enter customer feedback: ")
    result = get_sentiment(review)
    
    if "error" in result:
        print(result["error"])
    else:
        print(f"Analysis: {result['label']} (Confidence: {result['score']:.2%})")
