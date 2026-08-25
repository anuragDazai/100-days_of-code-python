import requests
from bs4 import BeautifulSoup

def get_movie_titles(url):
    """
    Fetches movie titles from the given URL.

    Args:
        url (str): The URL of the webpage to scrape.
    """
    try:
        # Send a GET request to the URL
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad responses

        # Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')

        # Find all movie title elements (assuming they are in <h3> tags)
        movie_titles = [title.get_text() for title in soup.select('h3.title')]
        return movie_titles

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return []
    
def make_list(list):
    """
    Makes a file as movies.txt and writes the list of movie titles to it."""
    
    with open("Day 45\\movies.txt", "w", encoding="utf-8") as f:
        for title in list:
            f.write(f"{title}\n")

movie_list = get_movie_titles("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")
# print(movie_list)
list_of_movies = make_list(movie_list)
# print("Movie titles have been written to movies.txt")
