import requests
import time
import mwparserfromhell

#do all
def extract_data(url):
    pages = fetch_all_page_names(url)
    pages = clean_all_pages(pages)
    return pages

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
            all_pages.append(content)

        #signifies there is more data to extract
        if "continue" in response:
            #updates api request to know what page next batch should start with
            params["gapcontinue"] = response["continue"]["gapcontinue"]
            time.sleep(0.2) #small space between requests
        else:
            break
        
    return all_pages

#clean raw wikitext
def clean_content(text):
    code = mwparserfromhell.parse(text)
    return code.strip_code()

#clean all pages
def clean_all_pages(text):
    cleaned_pages = []
    for page in text:
        cleaned = clean_content(page)
        cleaned_pages.append(cleaned)
    return cleaned_pages

# url = "https://stardewvalleywiki.com/mediawiki/api.php"
# sdvpages = fetch_all_page_names(url)
# sdvpages = clean_all_pages(sdvpages)

# svdpages_str = ('\n'.join(''.join(elems) for elems in sdvpages))


# with open("stardewtest2.txt", "w", encoding="utf-8") as f:
#     f.write(svdpages_str)
