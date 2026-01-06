import streamlit as st
st.title("Hello, Streamlit!")
st.write("Welcome to your first Streamlit app.")
st.button("Click me!")

name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}!")
    
age = st.slider("Select your age:", 0, 100)
st.write(f"You are {age} years old.")

if st.button("Submit"):
    st.balloons()
    st.write("Thank you for submitting your information!")
    