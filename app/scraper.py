import requests

def scrape_twitter_profile(username, bearer_token):
    url = f"https://api.twitter.com/2/users/by/username/{username}?user.fields=public_metrics,created_at,verified,description"

    headers = {
        "Authorization": f"Bearer {bearer_token}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        user_data = response.json()['data']
        return {
            "username": user_data['username'],
            "followers": user_data['public_metrics']['followers_count'],
            "following": user_data['public_metrics']['following_count'],
            "tweet_count": user_data['public_metrics']['tweet_count'],
            "account_created": user_data['created_at'],
            "verified": user_data['verified'],
            "description": user_data['description']
        }
    else:
        return {"error": "User not found or API limit reached"}
