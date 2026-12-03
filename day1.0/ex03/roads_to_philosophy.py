
import sys
import requests
from bs4 import BeautifulSoup


def make_url(search):
    """Turns terminal input into a Wikipedia URL."""

    return "https://en.wikipedia.org/wiki/" + search.strip().replace(" ", "_")


def get_page(url):
    """Downloads and parses the HTML page."""

    headers = {"User-Agent": "DjangoPiscine (student project)"}

    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code == 404:
        raise Exception("Error: article not found.")

    if response.status_code != 200:
        raise Exception("Error: unable to reach Wikipedia.")
    return BeautifulSoup(response.text, "html.parser")


def get_title(soup):
    """Finds and returns the main title of the page."""

    title = soup.find("h1", id="firstHeading")

    if title is None:
        raise Exception("Error: page title not found.")

    return title.get_text(" ", strip=True)


def build_link(href):
    """Converts a Wikipedia link into a full URL."""

    if href.startswith("https://en.wikipedia.org/wiki/"):
        return href

    if href.startswith("./"):
        return "https://en.wikipedia.org/wiki/" + href[2:]

    return "https://en.wikipedia.org" + href


def valid_link(href):
    """Checks if a link leads to another Wikipedia article."""

    if href is None:
        return False

    # Remove the URL prefix to isolate the article name
    if href.startswith("https://en.wikipedia.org/wiki/"):
        article = href[len("https://en.wikipedia.org/wiki/"):]

    elif href.startswith("/wiki/"):
        article = href[len("/wiki/"):]

    elif href.startswith("./"):
        article = href[2:]

    else:
        return False

    # Reject links that do not lead to another article
    return (
        article != ""
        and ":" not in article
        and "%3a" not in article.lower()
        and "#" not in article
        and "?" not in article
    )


def get_redirect(soup):
    """Looks for an explicit redirection inside the HTML."""

    redirect = soup.find(class_="redirectMsg")

    if redirect is None:
        redirect = soup.find(class_="redirectText")

    if redirect is not None:
        for link in redirect.find_all("a"):
            href = link.get("href")

            if valid_link(href):
                return build_link(href)

    return None



def get_first_link(soup):
    """Finds the first valid link in the article introduction."""

    content = soup.find(id="mw-content-text")

    if content is None:
        return None

    for element in content.find_all(["p", "h2"]):

        # Ignore elements inside tables
        if element.find_parent("table") is not None:
            continue

        # Stop at the end of the introduction
        if element.name == "h2":
            break

        # Find the first valid article link
        for link in element.find_all("a"):
            href = link.get("href")

            if valid_link(href):
                return build_link(href)

    return None


def roads_to_philosophy():
    """Follows Wikipedia articles until Philosophy,
        a dead end or an infinite loop is reached."""

    if len(sys.argv) != 2:
        raise Exception("Error: expected one search argument.")

    search = sys.argv[1].strip()

    if search == "":
        raise Exception("Error: empty search.")

    visited = []
    url = make_url(search)

    while True:
        soup = get_page(url)
        title = get_title(soup)

        # Check for an infinite loop
        if title in visited:
            print("It leads to an infinite loop !")
            return

        visited.append(title)
        print(title)

        # Check if Philosophy is reached
        if title.lower() == "philosophy":
            print(
                str(len(visited))
                + " roads from "
                + search
                + " to philosophy !"
            )
            return

        # Check for an HTML redirection
        redirect = get_redirect(soup)

        if redirect is not None:
            url = redirect
            continue

        # Find the next article
        url = get_first_link(soup)

        if url is None:
            print("It's a dead end !")
            return


if __name__ == '__main__':
    try:
        roads_to_philosophy()
    except Exception as error:
        print(error)


# python3 -m venv venv
# source venv/bin/activate
# pip install -r requirement.txt
# python3 roads_to_philosophy.py "42 (number)"
