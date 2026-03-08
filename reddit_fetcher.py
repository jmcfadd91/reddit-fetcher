import requests
import json

# Fetch top 5 posts from r/Python
url = 'https://www.reddit.com/r/Python/top.json'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

try:
    response = requests.get(url, headers=headers, params={'limit': 5}, timeout=10)
    response.raise_for_status()
    
    data = response.json()
    posts = data['data']['children']
    
    print("Top 5 Posts from r/Python:\n")
    print("=" * 80)
    
    for i, post in enumerate(posts, 1):
        post_data = post['data']
        title = post_data['title']
        author = post_data['author']
        score = post_data['score']
        post_url = post_data['url']
        
        print(f"\n{i}. {title}")
        print(f"   Author: {author}")
        print(f"   Score: {score}")
        print(f"   URL: {post_url}")
    
    print("\n" + "=" * 80)
    
except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")
