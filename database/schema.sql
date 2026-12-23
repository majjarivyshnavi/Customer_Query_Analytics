CREATE TABLE IF NOT EXISTS customers(
  customer_id TEXT PRIMARY KEY, customer_name TEXT NOT NULL, email TEXT UNIQUE NOT NULL,
  city TEXT NOT NULL, registration_date TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS agents(
  agent_id TEXT PRIMARY KEY, agent_name TEXT, department TEXT, experience_level TEXT);
CREATE TABLE IF NOT EXISTS tickets(
  ticket_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES customers(customer_id),
  category TEXT, query_description TEXT, priority TEXT, status TEXT,
  created_date TEXT, resolved_date TEXT, agent_id TEXT REFERENCES agents(agent_id));
CREATE TABLE IF NOT EXISTS categories(name TEXT PRIMARY KEY, telugu_name TEXT);
CREATE TABLE IF NOT EXISTS priorities(name TEXT PRIMARY KEY);
