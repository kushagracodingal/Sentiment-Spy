from textblob import TextBlob

print("👋 Welcome to the AI Mood Detector by Kushagra!")
name = input("What's your name? ")
print(f"Nice to meet you, {name}! ")
print("Type 'exit' to quit.\n")

while True:
    sentence = input("📝 Your sentence: ")
    if sentence.lower() == 'exit':
        print(f"Goodbye, {name}! 👋")
        break
    blob = TextBlob(sentence)
    sentiment = blob.sentiment.polarity
    if sentiment > 0:
        print(" You seem to be happy!\n")
    elif sentiment < 0:
        print(" You seem to be sad. Hope you feel better!!\n")
    else:
        print(" Neutral sentiment detected!\n")
