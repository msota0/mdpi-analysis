import dimcli

from dotenv import load_dotenv
import os
# load environment variables
load_dotenv()

API_KEY = os.getenv("DIMENSIONS_API_KEY")
if not API_KEY:
    raise ValueError("Please set DIMENSIONS_API_KEY in your .env file")

# login to Dimensions
dimcli.login(key=API_KEY, endpoint="https://app.dimensions.ai/api/dsl/v2")

# create DSL client
dsl = dimcli.Dsl()

data = dsl.query("""
search publications
where research_orgs.name="University of Mississippi"
return publications[title+year+publisher]
limit 5
""")

print(data.json)