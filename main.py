from textblob import TextBlob
from newspaper import Article

# Section 1: Define the URL of the article to analyze

# url='https://en.wikipedia.org/wiki/Lingchi'

# article=Article(url)

# article.download()
# article.parse()
# article.nlp()

# text =article.summary
# print(text)

# Section 2: Get own text input from the user
with open('input.txt', 'r') as file:
    text = file.read()

blob=TextBlob(text)
sentiment=blob.sentiment.polarity
print("Sentiment Polarity:", sentiment)