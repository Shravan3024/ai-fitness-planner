import streamlit as st
from database.user_crud import update_user, get_user_by_email

st.title("👤 User Profile")

user = st.session_state.get("user")

if not user:
    st.warning("Please login to continue")
    st.stop()

if user.get("profile"):
    st.success("Profile already completed! You can update anytime.")
else:
    st.warning("Please complete your profile to generate customized plans.")

st.subheader("Personal Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=10, max_value=90, value=20)
    height = st.number_input("Height (cm)", min_value=100, max_value=250, value=170)
    weight = st.number_input("Weight (kg)", min_value=20, max_value=200, value=65)

with col2:
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    activity = st.selectbox("Activity Level", ["Low", "Moderate", "High"])
    location = st.selectbox("Workout Preference", ["Gym", "Home"])


goal = st.selectbox("Goal", ["Weight Loss", "Muscle Gain", "Maintenance"])
diet_pref = st.selectbox("Diet Preference", ["Veg", "Non-Veg", "Vegan"])

# Auto workout days logic
auto_days = 3
if goal == "Weight Loss":
    auto_days = 5 if activity != "Low" else 4
elif goal == "Muscle Gain":
    auto_days = 6 if activity == "High" else 5
elif goal == "Maintenance":
    auto_days = 4 if activity == "Moderate" else 3

st.info(f"Recommended workout days per week: **{auto_days} days**")

if st.button("Save Profile"):
    profile_data = {
        "age": age,
        "gender": gender,
        "height_cm": height,
        "weight_kg": weight,
        "goal": goal,
        "diet_preference": diet_pref,
        "workout_days": auto_days,
        "workout_location": location,
        "activity_level": activity
    }

    update_user(user["email"], {"profile": profile_data})
    st.success("Profile saved successfully!")

    st.session_state.user = get_user_by_email(user["email"])
