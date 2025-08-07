import joblib
from datetime import datetime
from app.scraper import scrape_twitter_profile

model = joblib.load("model/model.pkl")

def predict_user(username, bearer_token):
    data = scrape_twitter_profile(username, bearer_token)

    if "error" in data:
        return data["error"]

    follower_following_ratio = data['followers'] / (data['following'] + 1)
    description_length = len(data['description'] or "")
    account_age_days = (datetime.now() - datetime.fromisoformat(data['account_created'].replace("Z", ""))).days

    input_data = [[
        data['followers'],
        data['following'],
        data['tweet_count'],
        int(data['verified']),
        follower_following_ratio,
        description_length,
        account_age_days
    ]]

    prediction = model.predict(input_data)[0]
    return "Fake" if prediction == 1 else "Genuine"
