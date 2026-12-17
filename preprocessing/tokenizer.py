from cleaner import clean_text
from nltk import word_tokenize
def tokenize(text):
    tokens = word_tokenize(text)
    return tokens


from nltk.corpus import stopwords
stop_words = stopwords.words("english")
def remove_stopwords(tokens):
    
    tokens = [
        token for token in tokens 
        if token not in stop_words
    ]
    return tokens


from nltk.stem.snowball import EnglishStemmer
stemmer = EnglishStemmer()
def stem_tokens(tokens):
    for i , token in enumerate(tokens):
       tokens[i] = stemmer.stem(token)
    return tokens
    



import pandas as pd
train_data = pd.read_csv("data/train.csv")
test_data = pd.read_csv("data/test.csv")

def preprocess_text(text) :
    text = clean_text(text)
    tokens = tokenize(text)
    tokens = remove_stopwords(tokens)
    tokens = stem_tokens(tokens)

    return tokens


train_data["preprocessed_review"] = train_data["review"].apply(preprocess_text)
test_data["preprocessed_review"] = test_data["review"].apply(preprocess_text)



train_data.to_csv("data/train_processed.csv", index = False)
test_data.to_csv("data/test_processed.csv", index = False)
