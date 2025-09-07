import requests
from celery import shared_task
from django.conf import settings
from .models import Post
import logging
from datetime import datetime, timezone


logger = logging.getLogger(__name__)
@shared_task
def fetch_reddit_posts():
    logger.info("🚀 Task is running: fetching Reddit posts...")
    print("🚀 Task is running: fetching Reddit posts...")
    client_id = "gjzyofyJZlcZSkR1BuKlAA"
    client_secret = "vtzY7Cf5xLlzVY0u5LWZhl4pJQnTHQ"

    # Authentication
    auth = requests.auth.HTTPBasicAuth(client_id, client_secret)

    data = {
        'grant_type': 'password',
        'username': 'eagle221b',
        'password': 'akhil@290'
    }

    headers = {'User-Agent': 'projpers/0.0.1'}

    res = requests.post(
        'https://www.reddit.com/api/v1/access_token',
        auth=auth,
        data=data,
        headers=headers
    )

    #print(res.json())
    token = res.json()['access_token']
    
    if not token:
        print("Could not fetch token")
        return
    
    headers = {
        'Authorization': f"bearer {token}",
        'User-Agent': 'projpers/0.0.1'
    }

    subreddits = ["cricket","violin","mma"]
    for subreddit in subreddits:
        url = f"https://oauth.reddit.com/r/{subreddit}/new"

        response = requests.get(url, headers=headers, params={"limit": 5})
        if response.status_code != 200:
            print("Failed to fetch posts:", response.json())
            return
        # posts = response.json()
        
        

        posts = response.json().get("data", {}).get("children", [])
        # for post in posts:
        #     print('###############################')
        #     print(post['data'])
            
        # Save posts to DB
        for post in posts:
            data = post["data"]
            Post.objects.get_or_create(
                post_id=data["id"],
                defaults={
                    "title": data["title"],
                    "selftext": data.get("selftext", ""),
                    "created_utc": datetime.fromtimestamp(data["created_utc"], tz=timezone.utc),
                    "url": data["url"],
                    "subreddit": data["subreddit"],
                    "author": data["author"],
                    "score": data["score"],
                }
            )
