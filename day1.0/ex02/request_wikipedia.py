import sys
import requests
import json
import dewiki


def get_headers():
    """Request id for wikipedia"""

    return {
        "User-Agent": "DjangoPiscine (student project)"
    }

def build_filename(search):
    """ Create filename search.wiki"""

    return search.strip().replace(" ", "_") + ".wiki"


def find_exact_title(query):
    """Check if an article exists with the exact title."""

    url = "https://fr.wikipedia.org/w/api.php"

    params = {
        "action": "query",
        "titles": query,
        "redirects": 1,
        "format": "json"
    }

    response = requests.get(
        url, params=params, headers=get_headers(), timeout=10
    )

    if response.status_code != 200:
        raise Exception("Error: server problem")

    data = json.loads(response.text)
    pages = data.get("query", {}).get("pages", {})

    for page in pages.values():
        if "missing" not in page and "invalid" not in page:
            return page["title"]

    return None



def search_wikipedia(query):
    """Search Wikipedia and handle spelling suggestions."""

    # First check if the exact article exists
    title = find_exact_title(query)

    if title is not None:
        return title

    # Otherwise, use Wikipedia's search engine
    url = "https://fr.wikipedia.org/w/api.php"

    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srinfo": "totalhits|suggestion|rewrittenquery",
        "srenablerewrites": 1,
        "format": "json",
        "utf8": 1
    }

    response = requests.get(
        url, params=params, headers=get_headers(), timeout=10
    )

    if response.status_code != 200:
        raise Exception("Error: server problem")

    data = json.loads(response.text)

    if "query" not in data:
        raise Exception("Error: invalid query")

    search_info = data["query"].get("searchinfo", {})
    suggestion = search_info.get("suggestion")

    # Search again with the corrected spelling
    if suggestion and suggestion.lower() != query.lower():

        params["srsearch"] = suggestion

        response = requests.get(
            url, params=params, headers=get_headers(), timeout=10
        )

        if response.status_code != 200:
            raise Exception("Error: server problem")

        data = json.loads(response.text)

    results = data.get("query", {}).get("search", [])

    if len(results) == 0:
        raise Exception("Error: no result found")

    return results[0]["title"]




def get_page_content(title):
    """ Get the page content of "title" through a query and returns it"""

    url = "https://fr.wikipedia.org/w/api.php"

    params = {
        "action": "query",
        "prop": "revisions",
        "titles": title,
        "rvprop": "content",
        "rvslots": "main",
        "format": "json",
        "utf8": 1
    }

    response = requests.get(
        url, params=params, headers=get_headers()
    )

    if response.status_code != 200:
        raise Exception("Error: server problem")

    data = json.loads(response.text)
    pages = data["query"]["pages"]

    #Searching for our pages id in wikipedia ID-Keyed dictionary
    for page_id in pages:
        page = pages[page_id]

        if "missing" in page:
            raise Exception("Error: page not found")

        return page["revisions"][0]["slots"]["main"]["*"] #Extract raw wiki page

    raise Exception("Error: no content found")


def write_result(query, content):
    """ Build filename, create file, fill it with dewikified content"""

    filename = build_filename(query)
    cleaned = dewiki.from_string(content)   #make wiki format into a readable text

    with open(filename, "w", encoding="utf-8") as file:
        file.write(cleaned)


def request_wikipedia():
    """ Get user input, search wikipedia API, get best match, fetch raw article
        clean wiki markup, save to file.wiki"""

    if len(sys.argv) != 2:
        raise Exception("Error: expected one search argument")

    query = sys.argv[1].strip()

    if query == "":
        raise Exception("Error: empty search")

    title = search_wikipedia(query)
    content = get_page_content(title)
    write_result(query, content)


if __name__ == '__main__':
    try:
        request_wikipedia()
    except Exception as error:
        print(error)

#python3 -m venv venv
#source venv/bin/activate
#pip install -r requirement.txt
#python3 request_wikipedia.py "chocolatine"