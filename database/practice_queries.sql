-- SELECT + WHERE + ORDER BY
SELECT ticket_id, category, created_date FROM tickets
WHERE status='Pending' AND priority='High' ORDER BY created_date;
-- GROUP BY
SELECT category, COUNT(*) AS total FROM tickets GROUP BY category ORDER BY total DESC;
-- Resolution rate
SELECT ROUND(100.0*SUM(status='Resolved')/COUNT(*),2) AS resolution_rate FROM tickets;
-- Average resolution days
SELECT ROUND(AVG(julianday(resolved_date)-julianday(created_date)),2) FROM tickets WHERE status='Resolved';
-- Monthly trend
SELECT substr(created_date,1,7) AS month, COUNT(*) FROM tickets GROUP BY month ORDER BY month;
-- JOIN: agent performance
SELECT a.agent_name, COUNT(*) AS resolved FROM tickets t JOIN agents a ON a.agent_id=t.agent_id
WHERE t.status='Resolved' GROUP BY a.agent_id ORDER BY resolved DESC;
-- JOIN: city-wise queries
SELECT c.city, COUNT(*) AS total FROM tickets t JOIN customers c USING(customer_id) GROUP BY c.city ORDER BY total DESC;
-- Repeat customers
SELECT customer_id, category, COUNT(*) AS times FROM tickets GROUP BY customer_id, category HAVING times>1 ORDER BY times DESC;
