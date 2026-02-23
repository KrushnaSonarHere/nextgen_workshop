import streamlit as st

st.title("simple chatbot")

question = st.text_input("ASk me anything")

if st.button("send"):
    st.write("You asked", question)
    st.write("chatbot is on the process i will reply soon", question)