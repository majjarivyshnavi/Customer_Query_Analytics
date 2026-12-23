import re
from datetime import date
import streamlit as st
from database.db import run, read, next_id

def show():
    with st.form("customer", clear_on_submit=True):
        name = st.text_input("Customer name")
        email = st.text_input("Email").strip().lower()
        city = st.text_input("City")
        ok = st.form_submit_button("Register customer")
    if ok:
        if not name.strip() or not city.strip():
            st.error("Enter both name and city")
        elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            st.error("Enter a valid email address")
        elif len(read("SELECT 1 FROM customers WHERE email=?", (email,))):
            st.error("This email is already registered")
        else:
            cid = next_id("customers", "customer_id", "C")
            run("INSERT INTO customers VALUES(?,?,?,?,?)", (cid, name.strip(), email, city.strip().title(), date.today().isoformat()))
            st.success(f"Customer registered with ID {cid}")
    st.dataframe(read("SELECT * FROM customers ORDER BY rowid DESC"), hide_index=True)
