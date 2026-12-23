# Customer Query Management & Analytics System
Python, SQLite, SQL, Pandas, Matplotlib, Plotly, Streamlit, Excel (Power BI: see powerbi/POWERBI_STEPS.md)

## Run
    pip install -r requirements.txt
    python database/setup_database.py
    python analysis/visualizations.py
    python excel/make_excel_analysis.py
    streamlit run app.py
Demo login: admin / admin123

Note: running setup_database.py again resets the database. All data is synthetic sample data.

## Email notifications (optional)
1. Turn on 2-Step Verification in Google, then create an App Password.
2. Copy .streamlit/secrets.toml.example to .streamlit/secrets.toml and fill in both values.
3. Restart the app. Emails go out when a ticket is created or resolved. Never upload secrets.toml.

## Features
Login, dashboard, customers, tickets, search, analytics, Excel reports, FAQ chatbot, settings, priority suggestion, Telugu + English categories.

## Excel pivot table (manual, 2 minutes)
Open excel/excel_analysis.xlsx > Data sheet > Insert > Pivot Table. Rows: category, Columns: status, Values: count of ticket_id.

## Test checklist
- [ ] Wrong password is rejected
- [ ] Add customer; duplicate or invalid email is rejected
- [ ] Add query, then find it in Search
- [ ] Resolve it in Manage Tickets and see the dashboard change
- [ ] Download the Excel report
- [ ] Ask the chatbot about refunds
- [ ] Add and remove a category

## Limitations
Single demo login, rule-based chatbot and priority suggestion.
