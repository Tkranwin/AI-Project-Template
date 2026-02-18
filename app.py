import streamlit as st
from anthropic import Anthropic

st.title("AI Project")

client = Anthropic()

question = st.text_input("Ask a question:")

if question:
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": question}
        ]
    )
    st.write(response.content[0].text)