import streamlit as st

MA = "https://www.militaryarchives.ie/"
CONTEXT = {
    "Black and Tans": ("1920-21", "British recruits sent to reinforce the RIC during the War of Independence.",
                       "Bureau of Military History"),
    "Truce": ("July 1921", "Ceasefire ending the War of Independence; IRA units regrouped and trained.",
              "Truce Liaison and Evacuation Papers"),
    "Civil War": ("1922-23", "Conflict between Free State forces and anti-Treaty IRA after the Treaty.",
                  "Civil War Operations and Intelligence Reports"),
    "internment": ("1922-25", "Anti-Treaty prisoners held in camps, prisons and barracks.",
                   "Civil War Internment Collection"),
    "1916": ("Easter 1916", "Rising in Dublin; Galway Volunteers mobilised around Athenry.",
             "Military Service Pensions Collection"),
    "pension": ("1920s-40s", "Veterans applied for service pensions and medals, with sworn evidence.",
                "Military Service Pensions Collection"),
    "Athenry": ("1916", "Assembly point for Galway Volunteers during Easter Week.", "Bureau of Military History"),
    "evict": ("1880s", "Land War evictions, often with battering rams, in rural Galway.", "Maps, Plans & Drawings"),
    "Volunteers": ("1913-", "Irish Volunteers formed in 1913.", "The Irish Volunteer (1914-1916)"),
}


def find_context(text: str):
    t = text.lower()
    return [(k, *v) for k, v in CONTEXT.items() if k.lower() in t]


def render_context(text: str):
    for k, when, blurb, coll in find_context(text):
        st.markdown(
            f"<div class='context-banner'><b>{k}</b> &middot; <i>{when}</i><br>{blurb}<br>"
            f"<a class='ext-link-btn' href='{MA}' target='_blank'>Military Archives: {coll} &#8599;</a></div>",
            unsafe_allow_html=True)
