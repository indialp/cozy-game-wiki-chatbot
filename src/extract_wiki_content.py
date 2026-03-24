import requests
import time

#fetch all pages

def fetch_all_page_names(url):
    params = {
    "action": "query",
    "generator": "allpages",
    "gaplimit": 50,
    "gapnamespace": 0,
    "gapfilterredir": "nonredirects",
    "prop": "revisions|info",
    "rvprop": "content",
    "rvslots": "main",
    "inprop": "url",
    "format": "json"
    }

    all_pages = []

    while True:
        response = requests.get(url, params=params).json()

        for page in response["query"]["pages"].values():
            title = page["title"]
            content = page["revisions"][0]["slots"]["main"]["*"]
            all_pages.append((title, content))

        #signifies there is more data to extract
        if "continue" in response:
            #updates api request to know what page next batch should start with
            params["gapcontinue"] = response["continue"]["gapcontinue"]
            time.sleep(0.2) #small space between requests
        else:
            break
        
    return all_pages


