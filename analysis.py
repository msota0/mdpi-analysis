# # import pandas as pd

# # df = pd.read_pickle("um_publications_2018_2025.pkl")

# # # Function to check if UM is in top 5 authors
# # def um_in_top5(authors):
# #     if not isinstance(authors, list):
# #         return False
# #     top5 = authors[:5]
# #     for a in top5:
# #         affils = a.get("affiliation") or a.get("affiliations") or []
# #         for org in affils:
# #             if (
# #                 "university of mississippi" in org.get("name", "").lower() 
# #                 and "oxford" in org.get("city_name", "").lower()
# #             ):
# #                 return True
# #     return False

# # df['UM_in_top5'] = df['authors'].apply(um_in_top5)

# # # Mark MDPI publications
# # df['is_mdpi'] = df['publisher'].apply(lambda x: str(x).lower() == "mdpi")

# # # Extract journal title safely
# # if 'journal' in df.columns:
# #     df['journal_title'] = df['journal'].apply(
# #         lambda x: x.get('title') if isinstance(x, dict) else ""
# #     )
# # else:
# #     df['journal_title'] = ""

# # df.to_pickle("df_ready.pkl")
# # print("Processed data saved. Total records:", len(df))

# import pandas as pd

# df = pd.read_pickle("um_publications_2018_2025.pkl")

# # --- check if UM Oxford appears in any author
# def um_anywhere(authors):

#     if not isinstance(authors, list):
#         return False

#     for author in authors:

#         text = str(author).lower()

#         if "university of mississippi" in text and "oxford" in text:
#             return True

#     return False


# # --- check if UM Oxford appears in top 5 authors
# def um_top5(authors):

#     if not isinstance(authors, list):
#         return False

#     for author in authors[:5]:

#         text = str(author).lower()

#         if "university of mississippi" in text and "oxford" in text:
#             return True

#     return False


# # create flags
# df["UM_anywhere"] = df["authors"].apply(um_anywhere)
# df["UM_top5"] = df["authors"].apply(um_top5)

# # MDPI publisher flag
# df["is_mdpi"] = df["publisher"].astype(str).str.lower() == "mdpi"


# # --- simple stats
# print("Total publications:", len(df))
# print("UM anywhere in authors:", df["UM_anywhere"].sum())
# print("UM in top 5 authors:", df["UM_top5"].sum())

# print("MDPI with UM anywhere:", df[df["is_mdpi"] & df["UM_anywhere"]].shape[0])
# print("MDPI with UM top5:", df[df["is_mdpi"] & df["UM_top5"]].shape[0])


# # save processed file
# df.to_pickle("df_ready.pkl")

# import pandas as pd

# df = pd.read_pickle("um_publications_2018_2025.pkl")

# # Function to check if UM is in top 5 authors
# def um_in_top5(authors):
#     if not isinstance(authors, list):
#         return False
#     top5 = authors[:5]
#     for a in top5:
#         affils = a.get("affiliation") or a.get("affiliations") or []
#         for org in affils:
#             if (
#                 "university of mississippi" in org.get("name", "").lower() 
#                 and "oxford" in org.get("city_name", "").lower()
#             ):
#                 return True
#     return False

# df['UM_in_top5'] = df['authors'].apply(um_in_top5)

# # Mark MDPI publications
# df['is_mdpi'] = df['publisher'].apply(lambda x: str(x).lower() == "mdpi")

# # Extract journal title safely
# if 'journal' in df.columns:
#     df['journal_title'] = df['journal'].apply(
#         lambda x: x.get('title') if isinstance(x, dict) else ""
#     )
# else:
#     df['journal_title'] = ""

# df.to_pickle("df_ready.pkl")
# print("Processed data saved. Total records:", len(df))

import pandas as pd
 
df = pd.read_pickle("um_publications_2018_2025.pkl")
 
 
def _author_is_um_oxford(author: dict) -> bool:
    """
    Return True only when an author's affiliation explicitly lists
    'University of Mississippi' as the organisation name AND 'Oxford'
    as the city.  Using structured fields avoids false positives that
    arise from calling str(author) – which would match 'oxford' in
    unrelated metadata such as journal names or email domains.
    """
    if not isinstance(author, dict):
        return False
 
    affils = author.get("affiliations") or author.get("affiliation") or []
    if not isinstance(affils, list):
        return False
 
    for aff in affils:
        if not isinstance(aff, dict):
            continue
        org_name = (aff.get("name") or "").lower()
        city     = (aff.get("city") or "").lower()
        if "university of mississippi" in org_name and "oxford" in city:
            return True
 
    return False
 
 
# --- check if UM Oxford appears in any author
def um_anywhere(authors):
    if not isinstance(authors, list):
        return False
    return any(_author_is_um_oxford(a) for a in authors)
 
 
# --- check if UM Oxford appears in top 5 authors
def um_top5(authors):
    if not isinstance(authors, list):
        return False
    return any(_author_is_um_oxford(a) for a in authors[:5])
 
 
# create flags
df["UM_anywhere"] = df["authors"].apply(um_anywhere)
df["UM_top5"] = df["authors"].apply(um_top5)
 
# MDPI publisher flag
df["is_mdpi"] = df["publisher"].astype(str).str.lower() == "mdpi"
 
 
# --- simple stats
print("Total publications:", len(df))
print("UM anywhere in authors:", df["UM_anywhere"].sum())
print("UM in top 5 authors:", df["UM_top5"].sum())
 
print("MDPI with UM anywhere:", df[df["is_mdpi"] & df["UM_anywhere"]].shape[0])
print("MDPI with UM top5:", df[df["is_mdpi"] & df["UM_top5"]].shape[0])
 
 
# save processed file
df.to_pickle("df_ready.pkl")