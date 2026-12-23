import streamlit as st
import plotly.express as px
from database.db import all_tickets
from analysis.query_analysis import kpis, count_by, monthly

def show():
    df = all_tickets()
    values = kpis(df)
    cols = st.columns(3)
    for i, (label, value) in enumerate(values.items()):
        cols[i % 3].metric(label, value)
    st.plotly_chart(px.line(monthly(df).reset_index(), x="month", y="tickets", title="Monthly trend", markers=True))
    st.plotly_chart(px.bar(count_by(df, "category").reset_index(), x="category", y="tickets", title="Queries by category"))
