import streamlit as st
from planner.workout import workout_plan

st.title("🏋️ Workout Plan")

user = st.session_state.get("user")
if not user or not user.get("profile"):
    st.warning("Please complete your profile first!")
    st.stop()

plan = workout_plan(user["profile"])

for day, exercises in plan.items():
    st.subheader(day)
    for e in exercises:
        st.write(f"- {e}")
