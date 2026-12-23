import streamlit as st

FAQ = [
    (["refund", "రీఫండ్"], "Refunds usually take 5-7 working days after approval."),
    (["payment", "deducted", "చెల్లింపు"], "If money was deducted without an order, raise a Payment ticket with the transaction details."),
    (["delivery", "order", "డెలివరీ"], "Check the order status. If it is past the expected date, raise a Delivery ticket."),
    (["login", "password", "లాగిన్"], "Use 'Forgot password' on the login page. If it still fails, raise a Login ticket."),
    (["account", "ఖాతా"], "You can update account details from your profile settings."),
    (["product", "ఉత్పత్తి"], "Product details are listed on the product page. Raise a Product ticket for anything else."),
]

def reply(question):
    q = question.lower()
    for words, answer in FAQ:
        if any(w in q for w in words):
            return answer
    return "Sorry, I don't have an answer for that. Please create a ticket."

def show():
    st.caption("Rule-based FAQ bot. Answers are sample company policies.")
    question = st.chat_input("Ask about refunds, payment, delivery, login...")
    if question:
        st.chat_message("user").write(question)
        st.chat_message("assistant").write(reply(question))
