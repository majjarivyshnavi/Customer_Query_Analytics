from datetime import date
import streamlit as st
from database.db import run, read, next_id, names, all_tickets
from database.notify import send_email

def suggest_priority(text):
    t = text.lower()
    if any(w in t for w in ["payment", "deducted", "refund", "fraud", "urgent", "డబ్బు"]):
        return "High"
    if any(w in t for w in ["delivery", "login", "delay", "password"]):
        return "Medium"
    return "Low"

def add():
    people = read("SELECT customer_id, customer_name FROM customers")
    agents = read("SELECT agent_id, agent_name FROM agents")
    telugu = dict(read("SELECT name, telugu_name FROM categories").values.tolist())
    who = st.selectbox("Customer", people.customer_id + " - " + people.customer_name)
    category = st.selectbox("Category", list(telugu), format_func=lambda c: f"{c} / {telugu[c]}" if telugu[c] else c)
    text = st.text_area("Query description")
    levels = names("priorities")
    suggested = suggest_priority(text)
    st.caption(f"Suggested priority: {suggested}")
    priority = st.selectbox("Priority", levels, index=levels.index(suggested) if suggested in levels else 0)
    agent = st.selectbox("Agent", agents.agent_id + " - " + agents.agent_name)
    if st.button("Create ticket"):
        if not who or not text.strip():
            st.error("Select a customer and describe the query")
            return
        tid = next_id("tickets", "ticket_id", "CQ")
        run("INSERT INTO tickets VALUES(?,?,?,?,?,?,?,?,?)", (tid, who.split(" - ")[0], category, text.strip(),
            priority, "Pending", date.today().isoformat(), None, agent.split(" - ")[0]))
        st.success(f"Ticket {tid} created")
        send_email(who.split(" - ")[0], f"Ticket {tid} created", f"We received your {category} query. Your ticket ID is {tid}.")

def manage():
    status = st.selectbox("Show", ["Pending", "Resolved", "All"])
    df = all_tickets()
    if status != "All":
        df = df[df.status == status]
    st.dataframe(df, hide_index=True)
    if df.empty:
        return
    tid = st.selectbox("Ticket to update", df.ticket_id)
    row = df[df.ticket_id == tid].iloc[0]
    levels = names("priorities")
    new_status = st.selectbox("Status", ["Pending", "Resolved"], index=int(row.status == "Resolved"), key=f"s{tid}")
    priority = st.selectbox("Priority", levels, index=levels.index(row.priority) if row.priority in levels else 0, key=f"p{tid}")
    if st.button("Save changes"):
        resolved = None
        if new_status == "Resolved":
            resolved = row.resolved_date if row.status == "Resolved" else date.today().isoformat()
        run("UPDATE tickets SET status=?, priority=?, resolved_date=? WHERE ticket_id=?", (new_status, priority, resolved, tid))
        st.success(f"Ticket {tid} updated")
        if row.status != "Resolved" and new_status == "Resolved":
            send_email(row.customer_id, f"Ticket {tid} resolved", f"Your ticket {tid} has been resolved.")

def search():
    tid = st.text_input("Ticket ID (example: CQ001)").strip().upper()
    if tid:
        df = all_tickets()
        found = df[df.ticket_id == tid]
        if found.empty:
            st.warning("No ticket with this ID")
        else:
            st.table(found.iloc[0].fillna("-").astype(str).rename("Details"))
