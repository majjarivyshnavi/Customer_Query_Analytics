# Build the Power BI dashboard (Windows, Power BI Desktop)
## Load data
1. Get data > Text/CSV > load data/tickets.csv, customers.csv, agents.csv.
2. Model view: link tickets[customer_id] to customers[customer_id], and tickets[agent_id] to agents[agent_id].
3. Check created_date and resolved_date are of type Date.
## Measures (Modeling > New measure, one at a time)
    Total Queries = COUNTROWS(tickets)
    Resolved = CALCULATE([Total Queries], tickets[status]="Resolved")
    Pending = CALCULATE([Total Queries], tickets[status]="Pending")
    Resolution Rate = DIVIDE([Resolved], [Total Queries])
    Avg Resolution Days = AVERAGEX(FILTER(tickets, tickets[status]="Resolved"), DATEDIFF(tickets[created_date], tickets[resolved_date], DAY))
Format Resolution Rate as a percentage.
## Pages
1. Overview: 4 cards (Total, Resolved, Pending, Resolution Rate).
2. Query Analysis: bar by category, donut by priority, line by created_date (month), bar by query_description.
3. Performance: agent_name vs Resolved, Avg Resolution Days card, Pending by category, Resolution Rate by agent.
4. Customer Analysis: city vs Total Queries, table of customer_name + category + Total Queries, category slicer.
Save as powerbi/customer_analytics_dashboard.pbix
