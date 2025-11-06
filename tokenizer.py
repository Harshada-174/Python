import nltk
from nltk.tokenize import word_tokenize, sent_tokenize

# Download tokenizer data (run only once)
nltk.download('punkt')

# Example text
text = "Hello, world! How are you?"

# Word Tokenization
words = word_tokenize(text)
print("Word Tokenization:", words)

# Sentence Tokenization
sentences = sent_tokenize(text)
print("Sentence Tokenization:", sentences)

# Line (Sentence) Tokenization Example
sentence_data = "The first sentence is about Python. The second: about Django. You can learn Python, Django, and Data Analysis here."
nltk_tokens = sent_tokenize(sentence_data)
print("Line/Sentence Tokenization:", nltk_tokens)

# Word Tokenization Example
word_data = "It originated from the idea that there are readers who prefer learning new skills from the comforts of their drawing rooms."
nltk_tokens = word_tokenize(word_data)
print("Word Tokenization:", nltk_tokens)
