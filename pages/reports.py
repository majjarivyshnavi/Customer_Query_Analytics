from io import BytesIO
import pandas as pd
import streamlit as st
from database.db import all_tickets
from analysis.query_analysis import kpis, count_by, monthly, agent_performance

def build_report(df):
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as xl:
        pd.DataFrame(kpis(df).items(), columns=["Metric", "Value"]).to_excel(xl, sheet_name="Summary", index=False)
        count_by(df, "category").to_excel(xl, sheet_name="Category")
        monthly(df).to_excel(xl, sheet_name="Monthly")
        agent_performance(df).to_excel(xl, sheet_name="Agents")
        df.to_excel(xl, sheet_name="Tickets", index=False)
        for sheet in xl.book.worksheets:
            for column in sheet.columns:
                sheet.column_dimensions[column[0].column_letter].width = 22
    return buffer.getvalue()

def show():
    df = all_tickets()
    st.write(f"Report covers {len(df)} tickets.")
    st.download_button("Download Excel report", build_report(df), "support_report.xlsx")
