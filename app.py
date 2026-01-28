import streamlit as st
from auth.auth import login, signup

st.set_page_config(page_title="Fitness App", page_icon="💪", layout="wide")

if "user" not in st.session_state:
    st.session_state.user = None

st.sidebar.title("app")

# Authentication Menu only if not logged in
if not st.session_state.user:
    menu = ["Login", "Signup"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Login":
        user = login()
        if user:
            st.session_state.user = user

    elif choice == "Signup":
        signup()

else:
    st.sidebar.success("Logged in!")

    # Navigation pages
    pages = ["Dashboard", "Profile", "Workout", "Diet", "Chatbot", "Progress"]
    page = st.sidebar.radio("Navigate", pages)

    st.sidebar.markdown("---")
    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.experimental_rerun()

    st.write(f"Welcome {st.session_state.user['name']} ✨")

    # Page rendering
    if page == "Dashboard":
        st.write("📊 Dashboard page content here...")

    elif page == "Profile":
        st.write("👤 Profile page content here...")

    elif page == "Workout":
        st.write("🏋️ Workout planner page here...")

    elif page == "Diet":
        st.write("🍽️ Diet planner page here...")

    elif page == "Chatbot":
        st.write("🤖 Chatbot customization here...")

    elif page == "Progress":
        st.write("📈 Progress tracking here...")
