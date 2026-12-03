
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

    if response.status_code != 200:
        raise Exception("Error: unable to reach Wikipedia.")

    return BeautifulSoup(response.text, "html.parser")


def get_title(soup):
    """Finds and returns the main title of the page."""

    title = soup.find("h1", id="firstHeading")

    if title is None:
        raise Exception("Error: page title not found.")

    return title.get_text(strip=True)


def valid_link(href):
    """Checks if a link leads to another Wikipedia article."""

    return (
        href is not None
        and href.startswith("/wiki/")
        and len(href) > len("/wiki/")
        and ":" not in href
        and "#" not in href
        and "?" not in href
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
                return "https://en.wikipedia.org" + href

    return None


def get_first_link(soup):
    """Finds the first valid link in the article introduction."""

    content = soup.find("div", id="mw-content-text")

    if content is None:
        return None

    parser_output = content.find(class_="mw-parser-output")

    if parser_output is not None:
        content = parser_output

    for element in content.children:

        # Older Wikipedia section headings
        if element.name == "h2":
            break

        # Newer Wikipedia section headings
        if element.name == "div":
            classes = element.get("class", [])

            if "mw-heading" in classes:
                break

        # Only search inside introduction paragraphs
        if element.name != "p":
            continue

        for link in element.find_all("a"):
            href = link.get("href")

            if valid_link(href):
                return "https://en.wikipedia.org" + href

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

#python3 -m venv venv
#source venv/bin/activate
#pip install -r requirement.txt
#python3 roads_to_philosophy.py "42 (number)"