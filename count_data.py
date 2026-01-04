"""Count data occurrences on datatalks.club"""
import requests

url = "https://datatalks.club/"
jina_url = f"https://r.jina.ai/{url}"

response = requests.get(jina_url)
content = response.text.lower()
count = content.count("data")

print(f'The word "data" appears {count} times on {url}')
