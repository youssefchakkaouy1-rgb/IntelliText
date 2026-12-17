
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/aclImdb")

def load_reviews(split):
    reviews = []
    
    for sentiment in ["pos", "neg"]:
        folder = DATA_DIR / split / sentiment
        
        for file in folder.glob("*.txt"):
            text = file.read_text(encoding="utf-8")
            
            reviews.append({
                "review": text,
                "sentiment": sentiment,
                "label": 1 if sentiment == "pos" else 0
            })
    
    return reviews


# Load train and test
train_data = load_reviews("train")
test_data = load_reviews("test")

train_df = pd.DataFrame(train_data)
test_df = pd.DataFrame(test_data)

print("Train shape:", train_df.shape)
print("Test shape:", test_df.shape)

print("\nFirst 5 reviews:")
print(train_df.head())

print("\nSentiment distribution:")
print(train_df["sentiment"].value_counts())

# Save datasets
train_df.to_csv("data/train.csv", index=False)
test_df.to_csv("data/test.csv", index=False)

print("\nDatasets saved successfully!")

print("-"*50)
print("Train shape: " , train_df.shape)
print("Train shape: " , test_df.shape)

print("Columns in Test Data: ")
print(test_df.columns)


print("Columns in Train Data: ")
print(train_df.columns)


print(train_df.isnull().sum())
print("Negative Sentiment: ")
print(train_df["sentiment"].value_counts() / train_df.shape[0] *100)

print(train_df.iloc[0])


