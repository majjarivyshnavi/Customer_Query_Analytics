import streamlit as st
from database.db import all_tickets
from analysis.query_analysis import count_by, monthly, agent_performance, repeat_complaints

def show():
    df = all_tickets()
    for title, series in [("Category distribution", count_by(df, "category")), ("Priority", count_by(df, "priority")),
                          ("Monthly trend", monthly(df)), ("Resolved by agent", agent_performance(df)),
                          ("City-wise queries", count_by(df, "city")),
                          ("Pending by category", count_by(df[df.status == "Pending"], "category"))]:
        st.subheader(title)
        st.bar_chart(series)
    st.subheader("Repeat complaints")
    st.dataframe(repeat_complaints(df), hide_index=True)
