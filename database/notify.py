import smtplib
from email.message import EmailMessage
import streamlit as st
from database.db import read

def send_email(customer_id, subject, body):
    try:
        to = read("SELECT email FROM customers WHERE customer_id=?", (customer_id,)).email[0]
        if to.endswith("@example.com"):
            st.info("Sample customer: no email sent")
            return
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = st.secrets["EMAIL"], to, subject
        msg.set_content(body)
        with smtplib.SMTP("smtp.gmail.com", 587, timeout=15) as server:
            server.starttls()
            server.login(st.secrets["EMAIL"], st.secrets["APP_PASSWORD"])
            server.send_message(msg)
        st.info(f"Email sent to {to}")
    except Exception as e:
        st.warning(f"Ticket saved, but email not sent: {e}")

