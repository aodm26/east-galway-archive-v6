import streamlit as st

# Placeholder data: edit with verified family relationships before publishing.
PEOPLE = {
    "pat": {"name": "Pat Mannion", "years": "b. 1893", "note": "Narrator, 1982 recording"},
    "paul": {"name": "Paul Mannion", "years": "", "note": "Present 1982"},
    "greg": {"name": "Gregory Mannion", "years": "", "note": "Uilleann pipes, 1982"},
}
PARENT_OF = [("pat", "paul")]
SPOUSES = []


def render_family_tree():
    g = ['digraph{rankdir=TB;bgcolor="transparent";'
         'node[shape=box,style="rounded,filled",fillcolor="#F2F9F5",color="#169B62",'
         'fontname="Helvetica",fontsize=11];edge[color="#C59B27"];']
    for k, p in PEOPLE.items():
        lbl = p["name"] + (f"\\n{p['years']}" if p["years"] else "")
        g.append(f'{k}[label="{lbl}"];')
    g += [f"{a}->{b};" for a, b in PARENT_OF]
    g += [f'{a}->{b}[dir=none,style=dashed];{{rank=same;{a};{b}}}' for a, b in SPOUSES]
    g.append("}")
    st.graphviz_chart("".join(g), use_container_width=True)
    sel = st.selectbox("Person", list(PEOPLE), format_func=lambda k: PEOPLE[k]["name"])
    st.caption(PEOPLE[sel]["note"] or "No notes yet.")
