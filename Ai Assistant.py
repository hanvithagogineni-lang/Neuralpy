import streamlit as st
from langchain_ollama import OllamaLLM

# Load local Ollama model
llm = OllamaLLM(model="llama3.2")

faq = """
Company FAQs:

1. Working Hours:
Monday to Friday, 9 AM to 6 PM.

2. Password Reset:
Click "Forgot Password" on the login page.

3. Order Tracking:
Use the tracking ID sent to your email.

4. Payment Methods:
UPI, Debit Card, Credit Card, Net Banking.

5. Customer Support:
Email: support@company.com
Phone: +91-9876543210
"""

st.title("🤖 AI Customer Support Assistant")

question = st.text_input("Ask your question")

if st.button("Submit"):
    prompt = f"""
You are a professional customer support assistant.

Use the FAQ below to answer customer questions.

{faq}

Customer Question:
{question}
"""

    answer = llm.invoke(prompt)
    st.write("### Answer")
    st.write(answer)