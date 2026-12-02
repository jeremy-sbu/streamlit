import streamlit as st

st.title("My First Web App")

x = st.slider("Select a number", 0, 100)

st.write("Squared:", x ** 2)
