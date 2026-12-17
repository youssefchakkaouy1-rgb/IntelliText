from pathlib import Path
DATA_DIR = Path("data/aclIMDB")

# Count reviews
train_pos = len(list((DATA_DIR / "train/pos").glob("*.txt")))
train_neg = len(list((DATA_DIR / "train/neg").glob("*.txt")))

test_pos = len(list((DATA_DIR / "test/pos").glob("*.txt")))
test_neg = len(list((DATA_DIR / "test/neg").glob("*.txt")))

print("===== IMDb Dataset =====")
print("Training Positive:", train_pos)
print("Training Negative:", train_neg)
print("Testing Positive:", test_pos)
print("Testing Negative:", test_neg)

# Read one positive review
review_path = next((DATA_DIR / "train/pos").glob("*.txt"))
review = review_path.read_text(encoding="utf-8")

print("\n===== Example Review =====")
print(review)


train_data = pd.read_csv("data/train_processed.csv")
test_data = pd.read_csv("data/test_processed.csv")
print(train_data.shape)
print(test_data.shape)

print(train_data["preprocessed_review"].isnull().sum())
print(test_data["preprocessed_review"].isnull().sum())

print(train_data["preprocessed_review"].iloc[0])