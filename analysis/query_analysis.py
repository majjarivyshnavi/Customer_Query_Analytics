import pandas as pd

def kpis(df):
    total = len(df)
    done = df[df.status == "Resolved"]
    days = (pd.to_datetime(done.resolved_date) - pd.to_datetime(done.created_date)).dt.days
    return {"Total Queries": total, "Resolved Queries": len(done), "Pending Queries": total - len(done),
            "Resolution Rate %": round(len(done) / total * 100, 2) if total else 0,
            "Avg Resolution Days": round(float(days.mean()), 2) if len(done) else 0,
            "High Priority Queries": int((df.priority == "High").sum())}

def count_by(df, column):
    return df.groupby(column).size().sort_values(ascending=False).rename("tickets")

def monthly(df):
    return df.groupby(df.created_date.str[:7].rename("month")).size().rename("tickets")

def agent_performance(df):
    return count_by(df[df.status == "Resolved"], "agent_name")

def repeat_complaints(df):
    g = df.groupby(["customer_id", "customer_name", "category"]).size().rename("times")
    return g[g > 1].sort_values(ascending=False).reset_index()
