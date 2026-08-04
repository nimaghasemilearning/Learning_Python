from bs4 import BeautifulSoup
import lxml
import requests

response = requests.get("https://appbrewery.github.io/news.ycombinator.com/")
yc_web_page = response.text

soup = BeautifulSoup(yc_web_page, "html.parser")
articles = soup.findAll(name="a", class_="storylink")
article_texts = []
article_links = []
for article_tag in articles:
    article_link = article_tag.get("href")
    article_links.append(article_link)
    article_text = article_tag.getText()
    article_texts.append(article_text)
article_upvotes = [int(score.getText().split()[0]) for score in soup.findAll(name= "span", class_= "score")]

print(article_texts)
print(article_links)
print(article_upvotes)














# with open("F:\python/100 days of python/day45/bs4-start/website.html") as file:
#     content = file.read()

# soup = BeautifulSoup(content, 'html.parser')
# # print(soup.title.string)

# # print(soup.h1.string)
# # print(soup.prettify())

# # all_anchor_tag = soup.findAll("a")
# # print(all_anchor_tag)

# # for tag in all_anchor_tag:
# #     print(tag.get("href"))

# heading = soup.find(name="h1", id="name")
# print(heading)