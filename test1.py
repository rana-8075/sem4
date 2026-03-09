import streamlit as st
st.title("Welcome to Streamlit")
st.header("hello")
st.write("python")
st.subheader("hello")
n=st.text_input("enter your name")
st.write(n)
if st.button("click me"):
    st.subheader("you cilicked")
