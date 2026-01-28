import streamlit as st
from auth.password_utils import hash_password, verify_password
from database.user_crud import create_user, get_user_by_email

def signup():
    st.subheader("Create Account")
    email = st.text_input("Email")
    name = st.text_input("Name")
    password = st.text_input("Password", type="password")

    if st.button("Sign Up"):
        if get_user_by_email(email):
            st.error("User already exists!")
            return
        
        hashed_pw = hash_password(password)
        create_user({
            "email": email,
            "name": name,
            "password": hashed_pw,
            "profile": None,
            "plans": None,
            "progress": []
        })
        st.success("Account created! Please login.")

def login():
    st.subheader("Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = get_user_by_email(email)
        if not user:
            st.error("User not found")
            return None

        if verify_password(password, user['password']):
            st.success("Login successful!")
            return user
        else:
            st.error("Incorrect password")
            return None
