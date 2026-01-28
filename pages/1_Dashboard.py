import streamlit as st
from planner.calorie import calories_summary
from planner.macros import macro_summary

st.title("📊 Dashboard")

user = st.session_state.get("user")

if not user:
    st.warning("Please login to continue")
    st.stop()

profile = user.get("profile")

if not profile:
    st.warning("Please complete your profile first!")
    st.stop()

# =====================
# CALORIES SECTION
# =====================
cal = calories_summary(profile)

st.subheader("🔥 Metabolism & Calories")

col1, col2 = st.columns(2)
with col1:
    st.write(f"**Weight:** {cal['weight_kg']} kg ({cal['weight_lbs']} lbs)")
    st.write(f"**Goal:** {cal['goal']}")
with col2:
    st.write(f"**BMR:** {cal['bmr']} kcal/day")
    st.write(f"**TDEE:** {cal['tdee']} kcal/day")

st.success(f"🎯 **Target Daily Calories:** {cal['calories']} kcal/day")

# =====================
# MACROS SECTION
# =====================
st.subheader("🍽 Macro Breakdown")

macros = macro_summary(profile, cal["calories"])

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Protein", f"{macros['protein_g']} g", f"{macros['protein_oz']} oz")
with col2:
    st.metric("Carbs", f"{macros['carbs_g']} g")
with col3:
    st.metric("Fats", f"{macros['fat_g']} g")

# =====================
# MEAL COUNT SECTION
# =====================
st.subheader("🥗 Meal Distribution")

meal_count = st.selectbox("Select meals per day", [3, 4, 5, 6], index=1)

# store for diet planner
st.session_state.meal_count = meal_count

st.info(f"Your plan will distribute macros across **{meal_count} meals**.")
