import streamlit as st
from database.db import run, names

def show():
    for table, label in [("categories", "category"), ("priorities", "priority")]:
        st.subheader(table.title())
        current = names(table)
        st.write(", ".join(current))
        new = st.text_input(f"New {label}").strip().title()
        if st.button(f"Add {label}") and new:
            if new in current:
                st.error("It already exists")
            else:
                sql = "INSERT INTO categories(name) VALUES(?)" if table == "categories" else "INSERT INTO priorities VALUES(?)"
                run(sql, (new,))
                st.rerun()
        old = st.selectbox(f"Remove {label}", current)
        if st.button(f"Remove {label}") and len(current) > 1:
            run(f"DELETE FROM {table} WHERE name=?", (old,))
            st.rerun()
