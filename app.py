import streamlit as st
from database.db import DB
from pages import dashboard, customers, tickets, analytics, reports, chatbot, settings

st.set_page_config(page_title="Customer Query Management", layout="wide")
if not DB.exists():
    st.error("Database not found. Run: python database/setup_database.py")
    st.stop()

if not st.session_state.get("logged_in"):
    st.title("Admin login")
    with st.form("login"):
        user = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.form_submit_button("Log in"):
            if user == "admin" and password == "admin123":  # demo login only
                st.session_state.logged_in = True
                st.rerun()
            st.error("Wrong username or password")
    st.stop()

PAGES = {"Dashboard": dashboard.show, "Add Customer": customers.show, "Add Query": tickets.add,
         "Manage Tickets": tickets.manage, "Search": tickets.search,
         "Customer Analytics": analytics.show, "Reports": reports.show,
         "Chatbot": chatbot.show, "Settings": settings.show}
choice = st.sidebar.radio("Menu", list(PAGES))
if st.sidebar.button("Log out"):
    st.session_state.logged_in = False
    st.rerun()
st.title(choice)
PAGES[choice]()
