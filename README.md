# Customer Support Chatbot - FAQ & SQLite Ticket Desk

## About Project

Customer Support Chatbot automates first-line customer inquiries across refunds, shipping, order tracking, cancellations, and account access while detecting positive or negative sentiment.

Users can log support tickets directly into a persistent **SQLite** database (`support_tickets.db`) and export the queue as CSV.

## Key Features

- **faq_intents:** Keyword-matched responses for common e-commerce support topics.
- **sentiment_score:** Lexicon-based polarity check flagging frustrated customers.
- **tickets:** Persistent SQLite ticket records with email, order ID, summary, status, and UTC timestamp.

## Potential Applications

- Automated e-commerce customer support triage and ticket intake.
- Support queue logging and CSV reporting for operations teams.

## Learning Objectives

- Combine rule-based FAQ routing and sentiment scoring with SQLite persistence.
- Build two-column interactive chat + ticket management workflows in Streamlit.

## Project Characteristics

- **Storage:** SQLite (`support_tickets.db`) + CSV export
- **Domain:** Customer Support Automation and NLP

This project is structured for reproducible exploration and clean deployment on Streamlit Community Cloud.

## Live App

[https://anand0295-customer-support-chatbot-app-a03xhp.streamlit.app/](https://anand0295-customer-support-chatbot-app-a03xhp.streamlit.app/)
