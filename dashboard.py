# import streamlit as st
# import pandas as pd

# st.set_page_config(layout="wide")

# df = pd.read_pickle("df_ready.pkl")


# # ---------------------------------------------------------------------------
# # Helper: check one author dict against UM Oxford using structured fields
# # (avoids false positives from str(author) which can match 'oxford' in
# #  journal names, email domains, or other unrelated metadata)
# # ---------------------------------------------------------------------------

# def _author_is_um_oxford(author: dict) -> bool:
#     if not isinstance(author, dict):
#         return False
#     affils = author.get("affiliations") or author.get("affiliation") or []
#     if not isinstance(affils, list):
#         return False
#     for aff in affils:
#         if not isinstance(aff, dict):
#             continue
#         org_name = aff.get("name", "").lower()
#         city     = aff.get("city_name", "").lower()
#         if "university of mississippi" in org_name and "oxford" in city:
#             return True
#     return False


# # ---------------------------------------------------------------------------
# # UM author position: 1-based index in the FULL author list (not just top-5)
# # ---------------------------------------------------------------------------

# def um_author_position(authors):
#     if not isinstance(authors, list):
#         return pd.NA
#     for idx, author in enumerate(authors, start=1):
#         if _author_is_um_oxford(author):
#             return idx
#     return pd.NA


# def um_author_details(authors):
#     """Return (position, name, affiliation) for the first UM Oxford author."""
#     if not isinstance(authors, list):
#         return pd.NA, "", ""

#     for idx, author in enumerate(authors, start=1):
#         if not _author_is_um_oxford(author):
#             continue

#         name = ""
#         affil = ""

#         if isinstance(author, dict):
#             fn = author.get("first_name", "")
#             ln = author.get("last_name", "")
#             name = (fn + " " + ln).strip()

#             affils = author.get("affiliations") or author.get("affiliation") or []
#             if isinstance(affils, list) and len(affils) > 0:
#                 affil_names = [
#                     a.get("name", "")
#                     for a in affils
#                     if isinstance(a, dict) and a.get("name")
#                 ]
#                 affil = ", ".join(affil_names).strip()
#             elif isinstance(affils, str):
#                 affil = affils

#         return idx, name, affil

#     return pd.NA, "", ""


# # Always recompute using structured-field functions so any cached columns in the
# # pickle (computed with the old str() approach) are replaced with correct values.
# df[["UM_author_position", "UM_author_name", "UM_author_affiliation"]] = df["authors"].apply(
#     lambda x: pd.Series(
#         um_author_details(x),
#         index=["UM_author_position", "UM_author_name", "UM_author_affiliation"]
#     )
# )

# st.title("University of Mississippi (Oxford) Publications Dashboard")

# # -----------------------
# # Filters
# # -----------------------

# st.sidebar.header("Filters")

# mdpi_filter = st.sidebar.checkbox("MDPI publications only")
# um_anywhere_filter = st.sidebar.checkbox("UM author anywhere")
# top5_filter = st.sidebar.checkbox("UM author in top 5")

# year_range = st.sidebar.slider(
#     "Year Range",
#     int(df["year"].min()),
#     int(df["year"].max()),
#     (int(df["year"].min()), int(df["year"].max()))
# )

# # -----------------------
# # Apply filters
# # -----------------------

# filtered = df.copy()

# filtered = filtered[
#     (filtered["year"] >= year_range[0]) &
#     (filtered["year"] <= year_range[1])
# ]

# if mdpi_filter:
#     filtered = filtered[filtered["is_mdpi"]]

# if um_anywhere_filter:
#     filtered = filtered[filtered["UM_anywhere"]]

# if top5_filter:
#     filtered = filtered[filtered["UM_top5"]]

# # -----------------------
# # Metrics
# # -----------------------

# col1, col2, col3 = st.columns(3)

# col1.metric("Total Publications", len(filtered))
# col2.metric("UM Anywhere", int(filtered["UM_anywhere"].sum()))
# col3.metric("UM in Top 5 Authors", int(filtered["UM_top5"].sum()))

# st.divider()

# # -----------------------
# # Publications per year
# # -----------------------

# st.subheader("Publications per Year")

# year_counts = filtered.groupby("year").size()

# st.bar_chart(year_counts)

# # -----------------------
# # Prepare display table
# # -----------------------

# filtered_display = filtered.copy()

# # Copy UM data fields for filtered subset
# for col in ["UM_author_position", "UM_author_name", "UM_author_affiliation"]:
#     if col in filtered.columns:
#         filtered_display[col] = filtered[col]
#     else:
#         if col == "UM_author_position":
#             filtered_display[col] = filtered["authors"].apply(um_author_position)
#         else:
#             filtered_display[col] = ""

# # Convert authors list → readable string
# if "authors" in filtered_display.columns:
#     def format_authors(authors):
#         if not isinstance(authors, list):
#             return ""

#         names = []
#         for a in authors:
#             first = a.get("first_name", "")
#             last = a.get("last_name", "")

#             full = f"{first} {last}".strip()

#             if full:
#                 names.append(full)

#         return ", ".join(names)

#     filtered_display["authors"] = filtered_display["authors"].apply(format_authors)
# # Convert research_orgs → readable string
# if "research_orgs" in filtered_display.columns:
#     filtered_display["research_orgs"] = filtered_display["research_orgs"].apply(
#         lambda x: ", ".join([o.get("name", "") for o in x]) if isinstance(x, list) else ""
#     )

# # -----------------------
# # Download Section
# # -----------------------

# st.subheader("Download Data")

# # Download filtered dataset
# filtered_csv = filtered_display.to_csv(index=False).encode("utf-8")

# st.download_button(
#     label="Download FILTERED data (CSV)",
#     data=filtered_csv,
#     file_name="um_publications_filtered.csv",
#     mime="text/csv"
# )

# # Download full dataset
# full_csv = df.to_csv(index=False).encode("utf-8")

# st.download_button(
#     label="Download FULL dataset (CSV)",
#     data=full_csv,
#     file_name="um_publications_full.csv",
#     mime="text/csv"
# )

# st.divider()

# # -----------------------
# # Data table
# # -----------------------

# st.subheader("Publication Records")

# st.dataframe(
#     filtered_display[
#         [
#             "title",
#             "year",
#             "publisher",
#             "journal_title",
#             "doi",
#             "authors_count",
#             "UM_anywhere",
#             "UM_top5",
#             "UM_author_position",
#             "UM_author_name",
#             "UM_author_affiliation",
#             "is_mdpi"
#         ]
#     ],
#     use_container_width=True
# )

# def format_authors(authors):
#     if not isinstance(authors, list):
#         return ""

#     names = []

#     for a in authors:
#         first = a.get("first_name", "")
#         last = a.get("last_name", "")
#         name = f"{first} {last}".strip()

#         affils = a.get("affiliations", [])

#         orgs = []
#         for aff in affils:
#             org = aff.get("name", "")
#             if org:
#                 orgs.append(org)

#         if orgs:
#             names.append(f"{name} ({'; '.join(orgs)})")
#         else:
#             names.append(name)

#     return ", ".join(names)

# filtered_display["authors"] = filtered_display["authors"].apply(format_authors)

import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

df = pd.read_pickle("df_ready.pkl")


# ---------------------------------------------------------------------------
# Helper: check one author dict against UM Oxford using structured fields
# (avoids false positives from str(author) which can match 'oxford' in
#  journal names, email domains, or other unrelated metadata)
# ---------------------------------------------------------------------------

def _author_is_um_oxford(author: dict) -> bool:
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


# ---------------------------------------------------------------------------
# UM author position: 1-based index in the FULL author list (not just top-5)
# ---------------------------------------------------------------------------

def um_author_position(authors):
    if not isinstance(authors, list):
        return pd.NA
    for idx, author in enumerate(authors, start=1):
        if _author_is_um_oxford(author):
            return idx
    return pd.NA


def um_author_details(authors):
    """Return (position, name, affiliation) for the first UM Oxford author."""
    if not isinstance(authors, list):
        return pd.NA, "", ""

    for idx, author in enumerate(authors, start=1):
        if not _author_is_um_oxford(author):
            continue

        name = ""
        affil = ""

        if isinstance(author, dict):
            fn = author.get("first_name", "")
            ln = author.get("last_name", "")
            name = (fn + " " + ln).strip()

            affils = author.get("affiliations") or author.get("affiliation") or []
            if isinstance(affils, list) and len(affils) > 0:
                affil_names = [
                    a.get("name", "")
                    for a in affils
                    if isinstance(a, dict) and a.get("name")
                ]
                affil = ", ".join(affil_names).strip()
            elif isinstance(affils, str):
                affil = affils

        return idx, name, affil

    return pd.NA, "", ""


# Always recompute using structured-field functions so any cached columns in the
# pickle (computed with the old str() approach) are replaced with correct values.
df[["UM_author_position", "UM_author_name", "UM_author_affiliation"]] = df["authors"].apply(
    lambda x: pd.Series(
        um_author_details(x),
        index=["UM_author_position", "UM_author_name", "UM_author_affiliation"]
    )
)

st.title("University of Mississippi (Oxford) Publications Dashboard")

# -----------------------
# Filters
# -----------------------

st.sidebar.header("Filters")

# Get unique publishers for flexible selection
publishers = sorted(df["publisher"].dropna().unique())
selected_publishers = st.sidebar.multiselect(
    "Select Publishers",
    publishers,
    default=["MDPI"]  # Default to MDPI for backward compatibility
)

um_anywhere_filter = st.sidebar.checkbox("UM author anywhere")
top5_filter = st.sidebar.checkbox("UM author in top 5")

year_range = st.sidebar.slider(
    "Year Range",
    int(df["year"].min()),
    int(df["year"].max()),
    (int(df["year"].min()), int(df["year"].max()))
)

# -----------------------
# Apply filters
# -----------------------

filtered = df.copy()

filtered = filtered[
    (filtered["year"] >= year_range[0]) &
    (filtered["year"] <= year_range[1])
]

if selected_publishers:
    filtered = filtered[filtered["publisher"].isin(selected_publishers)]

if um_anywhere_filter:
    filtered = filtered[filtered["UM_anywhere"]]

if top5_filter:
    filtered = filtered[filtered["UM_top5"]]

# -----------------------
# Metrics
# -----------------------

col1, col2, col3 = st.columns(3)

col1.metric("Total Publications", len(filtered))
col2.metric("UM Anywhere", int(filtered["UM_anywhere"].sum()))
col3.metric("UM in Top 5 Authors", int(filtered["UM_top5"].sum()))

st.divider()

# -----------------------
# Publications per year
# -----------------------

st.subheader("Publications per Year")

year_counts = filtered.groupby("year").size()

st.bar_chart(year_counts)

# -----------------------
# Prepare display table
# -----------------------

filtered_display = filtered.copy()

# Copy UM data fields for filtered subset
for col in ["UM_author_position", "UM_author_name", "UM_author_affiliation"]:
    if col in filtered.columns:
        filtered_display[col] = filtered[col]
    else:
        if col == "UM_author_position":
            filtered_display[col] = filtered["authors"].apply(um_author_position)
        else:
            filtered_display[col] = ""

# Convert authors list → readable string
if "authors" in filtered_display.columns:
    def format_authors(authors):
        if not isinstance(authors, list):
            return ""

        names = []
        for a in authors:
            first = a.get("first_name", "")
            last = a.get("last_name", "")

            full = f"{first} {last}".strip()

            if full:
                names.append(full)

        return ", ".join(names)

    filtered_display["authors"] = filtered_display["authors"].apply(format_authors)
# Convert research_orgs → readable string
if "research_orgs" in filtered_display.columns:
    filtered_display["research_orgs"] = filtered_display["research_orgs"].apply(
        lambda x: ", ".join([o.get("name", "") for o in x]) if isinstance(x, list) else ""
    )

# -----------------------
# Download Section
# -----------------------

st.subheader("Download Data")

# Download filtered dataset
filtered_csv = filtered_display.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download FILTERED data (CSV)",
    data=filtered_csv,
    file_name="um_publications_filtered.csv",
    mime="text/csv"
)

# Download full dataset
full_csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download FULL dataset (CSV)",
    data=full_csv,
    file_name="um_publications_full.csv",
    mime="text/csv"
)

st.divider()

# -----------------------
# Data table
# -----------------------

st.subheader("Publication Records")

st.dataframe(
    filtered_display[
        [
            "title",
            "year",
            "publisher",
            "journal_title",
            "doi",
            "authors_count",
            "UM_anywhere",
            "UM_top5",
            "UM_author_position",
            "UM_author_name",
            "UM_author_affiliation",
            "is_mdpi"
        ]
    ],
    use_container_width=True
)

def format_authors(authors):
    if not isinstance(authors, list):
        return ""

    names = []

    for a in authors:
        first = a.get("first_name", "")
        last = a.get("last_name", "")
        name = f"{first} {last}".strip()

        affils = a.get("affiliations", [])

        orgs = []
        for aff in affils:
            org = aff.get("name", "")
            if org:
                orgs.append(org)

        if orgs:
            names.append(f"{name} ({'; '.join(orgs)})")
        else:
            names.append(name)

    return ", ".join(names)

filtered_display["authors"] = filtered_display["authors"].apply(format_authors)