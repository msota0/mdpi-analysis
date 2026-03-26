import dimcli
import pandas as pd
import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()
API_KEY = os.getenv("DIMENSIONS_API_KEY")
if not API_KEY:
    raise ValueError("Please set DIMENSIONS_API_KEY in your .env file")

# login
dimcli.login(key=API_KEY, endpoint="https://app.dimensions.ai/api/dsl/v2")
dsl = dimcli.Dsl()

# DSL query — use city_name instead of city
query = """
search publications
where research_orgs.name="University of Mississippi"
and research_orgs.city_name="Oxford"
return publications[
    title+year+doi+publisher+authors+research_orgs+journal
]
limit 1000
"""

# run query
res = dsl.query(query)

if "publications" in res.json:
    data = res.json["publications"]
    # flatten journal object
    for pub in data:
        if 'journal' in pub and isinstance(pub['journal'], dict):
            pub['journal_title'] = pub['journal'].get('title', None)
            del pub['journal']

    df = pd.DataFrame(data)
    df.to_pickle("um_publications.pkl")
    print("Records downloaded:", len(df))
else:
    print("No publications returned. Full response:")
    print(res.json)