import streamlit as st
from planner.diet import DietPlanner
from planner.calorie import calories_summary
from planner.macros import macro_summary

st.title("🥗 Diet Planner")

user = st.session_state.get("user")
if not user:
    st.warning("Please login"); st.stop()

profile = user.get("profile")
if not profile:
    st.warning("Complete profile first"); st.stop()

cal = calories_summary(profile)
mac = macro_summary(profile, cal["calories"])

planner = DietPlanner()
diet = planner.generate_daily(profile, mac)

st.subheader(f"Goal: {diet['goal']}")
st.subheader(f"Daily Calories Target: {mac['calories']}")
st.write(f"P: {mac['protein_g']}g • C: {mac['carbs_g']}g • F: {mac['fat_g']}g")

for meal, foods in diet["plan"].items():
    st.markdown(f"### {meal}")

    meal_kcal = 0
    for (name, cal, p, c, f, diet_type) in foods:
        meal_kcal += cal
        st.write(f"• **{name.title()}** — {int(cal)} kcal "
                 f"— {round(p,1)}p/{round(c,1)}c/{round(f,1)}f")

    st.write(f"➡ **Meal Calories: {int(meal_kcal)} kcal**")
