import requests ,time,json
from urllib.parse import urlparse

BASE="https://en.wikipedia.org/w/api.php"

def fetch_wikipedia_page(page_title):
    params={
        "action":"query", "prop":"extracts", "explaintext":1,
        "titles": page_title, "format":"json", "redirects":1
    }
    r=requests.get(BASE,params=params)
    data=r.json()
    page = next(iter(data['query']['pages'].values()))
    return page.get('extract','')


if __name__=="__main__":
    titles=[
        "Artificial Intelligence",
        "Machine Learning",
        "Deep Learning",
        "Reinforcement Learning",
        "Natural Language Processing",
        "Computer Vision",
        "Robotics",
        "Quantum Computing",
        "Blockchain",
        "Internet of Things",
    ]
    outdir='Data/raw/wikipidia_text.txt'
    import os 
    os.makedirs(os.path.dirname(outdir),exist_ok=True)
    for t in titles:
        text = fetch_wikipedia_page(t)
        fn = os.path.join(outdir, t.replace(" ", "_") + ".txt")
        with open(fn, "w", encoding="utf-8") as f:
            f.write(text)
        time.sleep(1)  # polite