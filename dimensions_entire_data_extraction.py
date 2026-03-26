import dimcli
import pandas as pd
import os
import time
from dotenv import load_dotenv
import requests

# load environment variables
load_dotenv()
API_KEY = os.getenv("DIMENSIONS_API_KEY")
if not API_KEY:
    raise ValueError("Please set DIMENSIONS_API_KEY in your .env file")

# login
dimcli.login(key=API_KEY, endpoint="https://app.dimensions.ai/api/dsl/v2")
dsl = dimcli.Dsl()

all_pubs = []
limit = 500  # safer batch size
skip = 0
total_count = None

while True:
    query = f"""
    search publications
    where research_orgs.name="University of Mississippi"
    and research_orgs.city_name="Oxford"
    and year >= 2018
    and year <= 2025
    return publications[
        title+year+doi+publisher+authors+research_orgs+journal
    ]
    limit {limit} skip {skip}
    """
    
    try:
        res = dsl.query(query)
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error at skip={skip}: {e}, retrying in 10s...")
        time.sleep(10)
        continue  # retry the same batch

    pubs = res.json.get("publications", [])
    if not pubs:
        break
    
    # flatten journal object
    for pub in pubs:
        if 'journal' in pub and isinstance(pub['journal'], dict):
            pub['journal_title'] = pub['journal'].get('title', None)
            del pub['journal']

    all_pubs.extend(pubs)
    
    skip += limit
    if total_count is None:
        total_count = res.json.get("_stats", {}).get("total_count", None)
    
    print(f"Downloaded {len(all_pubs)}/{total_count or '?'} publications so far...")
    
    # optional: save periodically in case of crash
    if len(all_pubs) % 5000 == 0:
        pd.DataFrame(all_pubs).to_pickle("um_publications_partial.pkl")

# final save
df = pd.DataFrame(all_pubs)
df.to_pickle("um_publications_2018_2025.pkl")
print("Total records downloaded:", len(df))