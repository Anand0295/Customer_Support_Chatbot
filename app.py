"""Customer Support Chatbot - Persistent SQLite Ticket Queue & CSV Export."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Customer Support Chatbot", layout="wide")

DB_PATH = Path(__file__).resolve().parent / "support_tickets.db"


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_code TEXT NOT NULL,
            email TEXT NOT NULL,
            order_id TEXT NOT NULL,
            summary TEXT NOT NULL,
            status TEXT NOT NULL,
            created_utc TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


FAQ = {
    "refund": "To request a refund, provide your order ID. Refunds process within 5-7 business days.",
    "shipping": "Standard shipping takes 3-5 business days. Express shipping takes 1-2 business days.",
    "order": "You can track your order in the Orders section using your registered email.",
    "cancel": "Orders can be canceled within 2 hours of placement from your account dashboard.",
    "password": "Use 'Forgot Password' on the sign-in page to reset your credentials.",
}

POS = {"good", "great", "awesome", "love", "thanks", "thank", "perfect"}
NEG = {"bad", "terrible", "angry", "hate", "problem", "issue", "late", "delay"}


def support_reply(text: str) -> tuple[str, str]:
    low = text.lower()
    for k, v in FAQ.items():
        if k in low:
            return v, "FAQ Match"
    score = sum(1 for w in POS if w in low) - sum(1 for w in NEG if w in low)
    if score < 0:
        return "I am sorry for the inconvenience. Please submit a support ticket in the right panel so our team can resolve this.", "Negative Sentiment"
    if score > 0:
        return "Glad to hear that. Let me know if there is anything else I can help with.", "Positive Sentiment"
    return "I can assist with refunds, shipping, orders, cancellations, and password resets.", "General"


conn = get_conn()

if "support_msgs" not in st.session_state:
    st.session_state.support_msgs = [{"role": "assistant", "content": "Welcome to Customer Support. How can I assist you today?"}]

rows = conn.execute(
    "SELECT ticket_code, email, order_id, summary, status, created_utc FROM tickets ORDER BY id DESC"
).fetchall()

with st.sidebar:
    st.header("Support Desk")
    st.metric("Stored Tickets", len(rows))

st.title("Customer Support Chatbot")
col_chat, col_ticket = st.columns([1.3, 1.0])

with col_chat:
    with st.container(border=True):
        st.subheader("Live Support Chat")
        for m in st.session_state.support_msgs:
            with st.chat_message(m["role"]):
                st.write(m["content"])

        user_msg = st.chat_input("Ask about refunds, shipping, orders, or cancellations...")
        if user_msg:
            st.session_state.support_msgs.append({"role": "user", "content": user_msg})
            ans, intent = support_reply(user_msg)
            st.session_state.support_msgs.append({"role": "assistant", "content": f"[{intent}] {ans}"})
            st.rerun()

with col_ticket:
    with st.container(border=True):
        st.subheader("Create Support Ticket")
        cust_email = st.text_input("Customer Email", value="customer@example.com")
        order_id = st.text_input("Order ID", value="ORD-1042")
        issue_desc = st.text_area("Issue Summary", value="Package delayed beyond expected delivery window.")
        if st.button("Submit Ticket", type="primary", use_container_width=True):
            code = f"TKT-{1001 + len(rows)}"
            ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
            conn.execute(
                "INSERT INTO tickets (ticket_code, email, order_id, summary, status, created_utc) VALUES (?, ?, ?, ?, ?, ?)",
                (code, cust_email, order_id, issue_desc, "Open", ts),
            )
            conn.commit()
            st.rerun()

    if rows:
        with st.container(border=True):
            st.subheader("Persistent Ticket Queue")
            df_t = pd.DataFrame(rows, columns=["Ticket ID", "Email", "Order ID", "Summary", "Status", "Created (UTC)"])
            st.dataframe(df_t, use_container_width=True, hide_index=True)
            st.download_button(
                "Export Tickets (CSV)",
                data=df_t.to_csv(index=False).encode("utf-8"),
                file_name="support_tickets.csv",
                mime="text/csv",
            )
