import streamlit as st

with st.form("my_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    submitted = st.form_submit_button("Submit")
    if submitted:
        st.write(f"Name: {name}, Email: {email}")