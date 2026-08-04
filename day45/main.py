import requests
from bs4 import BeautifulSoup

URL = "https://www.empireanline.com/movies/feaures/best-movies-2/"

response = requests(URL)
website_html = response.text

soup = BeautifulSoup(website_html, "html.parser")
print(soup.prettify())