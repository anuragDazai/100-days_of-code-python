import requests
from bs4 import BeautifulSoup

response = requests.get("https://news.ycombinator.com/show")
yc_page = response.text

soup = BeautifulSoup(yc_page, "html.parser")
# print(response.status_code)
# print(yc_page[:500])
# print(soup.title)
item_dict = {}
title_list = soup.select(".titleline a") # retuns the anchor tag for the title of the post
# all_href = [tag.get("href") for tag in soup.find_all(name="a")]
# print(all_href)
# print(title_list)
for tag in title_list:
    upvotes = tag.find_parent(name="tr").find_next_sibling(name="tr").select(".score") # it first goes upward in the parent tree to find the parent tr tag and then goes down to the next sibling tr tag and then selects the score class from it
    item_dict[tag.getText()] = [tag.get("href"), int(upvotes[0].getText().split(" ")[0]) if len(upvotes) > 0 else 0] # it gets the text of the anchor tag and then gets the href attribute of the anchor tag and then gets the text of the score class and splits it to get the number of upvotes. If there are no upvotes, it sets the value to 0.

current_max = max(item_dict.items(), key=lambda x: x[1][1]) # it gets the maximum value from the dictionary based on the number of upvotes
print(f"Title: {current_max[0]}\nLink: {current_max[1][0]}\nUpvotes: {current_max[1][1]}")

# print(item_dict)
