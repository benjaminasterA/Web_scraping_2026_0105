import requests

url = "https://books.toscrape.com/"
response = requests.get(url, timeout=20)
response.raise_for_status()

html = response.text
