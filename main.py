from transformers import pipeline

classifier = pipeline("sentiment-analysis")
text = input("Enter a sentence to analyze: ")
result = classifier(text)[0]

print(f"\nSentiment: {result['label']}")
print(f"Confidence: {result['score']:.2f}")
