import requests
import time
import mwparserfromhell

TIMEOUT = 30  # seconds
MAX_RETRIES = 3

#main function called from chatbot page
def extract_data(url):
    pages = fetch_all_page_names(url)
    pages = clean_all_pages(pages)
    return pages

#gets all page names then attemps to return list of page content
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
    last_continue = None

    while True:
        # --- Retry loop ---
        for attempt in range(MAX_RETRIES):
            try:
                raw = requests.get(url, params=params, timeout=TIMEOUT)
                print(f"Status code: {raw.status_code}")
                print(f"Response preview: {raw.text[:200]}")
                response = raw.json()
                break
            except Exception as e:
                print(f"Request failed (attempt {attempt + 1}/{MAX_RETRIES}): {e}")
                if attempt == MAX_RETRIES - 1:
                    raise
                time.sleep(2 ** attempt)

        # --- Parse pages ---
        query = response.get("query", {})
        for page in query.get("pages", {}).values():
            if "revisions" not in page:
                continue
            content = page["revisions"][0]["slots"]["main"]["*"]
            all_pages.append(content)

        print(f"Fetched {len(all_pages)} pages so far...")

        # --- Continuation check ---
        if "continue" not in response:
            print("Done — no more pages.")
            break

        cont = response["continue"]
        print(f"Continue block: {cont}")

        new_continue = cont.get("gapcontinue", "")

        # Guard against infinite loop
        if new_continue == last_continue:
            print(f"WARNING: gapcontinue token unchanged ('{new_continue}'). Stopping to avoid infinite loop.")
            break

        last_continue = new_continue
        params["gapcontinue"] = new_continue
        params["continue"] = cont.get("continue", "gapcontinue||")

        time.sleep(2)

    return all_pages

#clean content 
def clean_content(text):
    code = mwparserfromhell.parse(text)
    cleaned = code.strip_code()
    
    noise_prefixes = (
        "Category:", "de:", "es:", "fr:", "it:", "ja:", "ko:",
        "hu:", "pt:", "ru:", "tr:", "zh:", "History"
    )
    
    lines = cleaned.splitlines()
    lines = [l for l in lines if not l.strip().startswith(noise_prefixes)]
    lines = [l for l in lines if l.strip()]  # remove blank lines

    # Throw away pages that are too short to be useful
    if len("\n".join(lines)) < 100:
        return ""
    
    return "\n".join(lines)

#clean pages and return list of content
def clean_all_pages(text):
    cleaned_pages = []
    for i, page in enumerate(text):
        cleaned = clean_content(page)
        cleaned_pages.append(cleaned)
    return cleaned_pages