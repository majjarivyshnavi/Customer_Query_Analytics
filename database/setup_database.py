"""Creates sample (synthetic) data, cleans it and builds the SQLite database.
WARNING: running this again deletes anything you added in the app."""
import random, sys
from datetime import date, timedelta
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from database.db import DB, connect
from analysis.data_cleaning import clean

random.seed(42)
TODAY = date(2026, 12, 23)
CATS = {"Payment": ("చెల్లింపు", "Payment deducted but order not confirmed"),
        "Refund": ("రీఫండ్", "Refund not received"),
        "Delivery": ("డెలివరీ", "Order delivery is delayed"),
        "Login": ("లాగిన్", "Unable to login to account"),
        "Product": ("ఉత్పత్తి", "Need product information"),
        "Account": ("ఖాతా", "Want to update account details")}
CITIES = ["Hyderabad", "Vijayawada", "Visakhapatnam", "Ongole", "Guntur", "Bengaluru", "Chennai"]
FIRST = ["Ravi", "Sita", "Kiran", "Lakshmi", "Arjun", "Divya", "Suresh", "Priya", "Naveen", "Swathi"]
LAST = ["Kumar", "Reddy", "Rao", "Devi", "Sharma"]

def day(d): return d.isoformat()

customers = []
for i in range(1, 101):
    name = f"{random.choice(FIRST)} {random.choice(LAST)}"
    customers.append([f"C{i:03d}", name, f"customer{i}@example.com", random.choice(CITIES),
                      day(TODAY - timedelta(random.randint(366, 700)))])
agents = [[f"A{i:03d}", n, "Customer Support", lvl] for i, (n, lvl) in enumerate(
    [("Anjali", "Fresher"), ("Rahul", "Junior"), ("Meena", "Senior"), ("Vikram", "Junior"), ("Farah", "Senior")], 1)]
tickets = []
for i in range(1, 1001):
    cat = random.choices(list(CATS), [28, 22, 24, 10, 9, 7])[0]
    pri = "High" if cat in ("Payment", "Refund") else random.choice(["Medium", "Low"])
    made = TODAY - timedelta(random.randint(0, 364))
    done = made + timedelta(random.randint(0, 7))
    resolved = random.random() < 0.75 and done <= TODAY
    tickets.append([f"CQ{i:03d}", f"C{random.randint(1,100):03d}", cat, CATS[cat][1], pri,
                    "Resolved" if resolved else "Pending", day(made), day(done) if resolved else "",
                    f"A{random.randint(1,5):03d}"])

cdf = pd.DataFrame(customers, columns="customer_id customer_name email city registration_date".split())
adf = pd.DataFrame(agents, columns="agent_id agent_name department experience_level".split())
tdf = pd.DataFrame(tickets, columns="ticket_id customer_id category query_description priority status created_date resolved_date agent_id".split())
# make the raw file messy on purpose, so there is something to clean
raw = pd.concat([tdf, tdf.sample(20, random_state=1)], ignore_index=True)
raw.loc[raw.sample(15, random_state=2).index, "priority"] = None

data = ROOT / "data"
cdf.to_csv(data / "customers.csv", index=False)
adf.to_csv(data / "agents.csv", index=False)
raw.to_csv(data / "tickets_raw.csv", index=False)
tdf = clean(raw)
tdf.to_csv(data / "tickets.csv", index=False)

DB.unlink(missing_ok=True)
con = connect()
con.executescript((ROOT / "database" / "schema.sql").read_text(encoding="utf-8"))
for df, table in [(cdf, "customers"), (adf, "agents"), (tdf, "tickets")]:
    df.to_sql(table, con, if_exists="append", index=False)
con.executemany("INSERT INTO categories VALUES(?,?)", [(k, v[0]) for k, v in CATS.items()])
con.executemany("INSERT INTO priorities VALUES(?)", [("High",), ("Medium",), ("Low",)])
con.commit(); con.close()
print(f"Database ready: {len(cdf)} customers, {len(tdf)} tickets")
