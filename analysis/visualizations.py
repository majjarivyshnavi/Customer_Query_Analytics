"""Saves Matplotlib charts into the reports folder."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from database.db import all_tickets
from analysis.query_analysis import count_by, monthly, agent_performance

def main():
    df = all_tickets()
    for name, series in {"by_category": count_by(df, "category"), "by_priority": count_by(df, "priority"),
                         "monthly_trend": monthly(df), "agent_performance": agent_performance(df)}.items():
        fig, ax = plt.subplots(figsize=(9, 5))
        series.plot(kind="line" if name == "monthly_trend" else "bar", ax=ax, color="#0F6E78")
        ax.set_title(name.replace("_", " ").title()); ax.set_ylabel("Tickets")
        fig.tight_layout(); fig.savefig(ROOT / "reports" / f"{name}.png"); plt.close(fig)
    print("Charts saved in reports/")

if __name__ == "__main__":
    main()
