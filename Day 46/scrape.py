import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta


def get_music_list():
    """
    Returns a list containing the Billboard Top 100 song titles
    for the chosen date.
    """

    print("Choose a date from 1 Feb 2026 to 18 Apr 2026.")

    month_input = input("Month (MM): ").zfill(2)
    day_input = input("Day (DD): ").zfill(2)

    date_input = f"2026-{month_input}-{day_input}"

    # Convert string to datetime object
    date = datetime.strptime(date_input, "%Y-%m-%d")

    # Find the Saturday corresponding to the selected week
    days_until_saturday = (5 - date.weekday()) % 7
    chart_date = date + timedelta(days=days_until_saturday)

    # Build the URL
    url = (
        f"https://appbrewery.github.io/bakeboard-hot-100/"
        f"{chart_date.strftime('%Y-%m-%d')}/"
    )

    # Download the webpage
    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Extract song titles
    song_list = [
        title.get_text(strip=True)
        for title in soup.select(".chart-entry__title")
    ]

    return song_list


