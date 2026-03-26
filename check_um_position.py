import pandas as pd

def um_author_position(authors):
    if not isinstance(authors, list):
        return pd.NA
    for i, author in enumerate(authors, start=1):
        text = str(author).lower()
        if "university of mississippi" in text and "oxford" in text:
            return i
    return pd.NA

def um_anywhere(authors):
    pos = um_author_position(authors)
    if pd.isna(pos):
        return False
    return pos >= 1

def um_top5(authors):
    if not isinstance(authors, list):
        return False
    for author in authors[:5]:
        text = str(author).lower()
        if "university of mississippi" in text and "oxford" in text:
            return True
    return False

# load
df = pd.read_pickle("df_ready.pkl")

# recalc
df["UM_author_position"] = df["authors"].apply(um_author_position)
df["UM_anywhere"] = df["authors"].apply(um_anywhere)
df["UM_top5"] = df["authors"].apply(um_top5)

# check suspicious record
doi = "10.3390/microorganisms14010071"
if doi in df["doi"].values:
    row = df[df["doi"] == doi].iloc[0]
    print("DOI", doi)
    print(" UM_author_position", row["UM_author_position"])
    print(" UM_anywhere", row["UM_anywhere"])
    print(" UM_top5", row["UM_top5"])
    print(" authors[0..10]:", row["authors"][:10])

# optional save if everything looks good
df.to_pickle("df_ready.pkl")