# Customer_Support_Chatbot

faq support bot + sentiment detector + sqlite ticket queue with csv export on streamlit.

## what it does
matches support faqs, detects sentiment, persists tickets to sqlite (support_tickets.db), and exports the queue as csv.

## what's not working / current limits
uses local sqlite inside the container rather than an external ticketing crm webhook.

## live app
[https://anand0295-customer-support-chatbot-app-a03xhp.streamlit.app/](https://anand0295-customer-support-chatbot-app-a03xhp.streamlit.app/)
