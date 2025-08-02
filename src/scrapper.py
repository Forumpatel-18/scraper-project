import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import snscrape.modules.twitter as sntwitter
import datetime

def collect_tweets(hashtags,max_tweets=2000):
    print("entered")
    since=(datetime.datetime.utcnow() - datetime.timedelta(days=1)).strftime('%Y-%m-%d')
    query= "OR".join([f"#{tag}" for tag in hashtags]) + f" since:{since} lang:en"

    tweets=[]
    for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
        if i >= max_tweets:
            break
        tweets.append({
            "username": tweet.user.username,
            "timestamp": tweets.date.isoformat(),
            "content" : tweet.content,
            "likes" : tweets.likeCount,
            "retweets":tweet.retweetCount,
            "hashtags":tweet.hashtags,
            "mentions":[u.username for u in tweet.mentionedUsers] if tweet.mentionedUsers else []

        })

    return tweets