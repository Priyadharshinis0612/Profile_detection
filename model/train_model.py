import pandas as pd
from datetime import datetime
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
df = pd.read_csv("model/twitter_dataset.csv")

# Feature engineering
df["follower_following_ratio"] = df["followers"] / (df["following"] + 1)
df["description_length"] = df["description"].fillna("").apply(len)
df["account_age_days"] = df["account_created"].apply(lambda x: (datetime.now() - pd.to_datetime(x)).days)

# Select features
X = df[["followers", "following", "tweet_count", "verified", "follower_following_ratio", "description_length", "account_age_days"]]
y = df["label"]

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model/model.pkl")
print("Model trained and saved as model.pkl")
