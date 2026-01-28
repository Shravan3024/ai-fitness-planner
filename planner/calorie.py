def calories_summary(profile):
    weight = profile["weight_kg"]
    height = profile["height_cm"]
    age = profile["age"]
    gender = profile["gender"]
    activity = profile["activity_level"]
    goal = profile.get("goal", "Maintenance")

    # BMR — Mifflin-St Jeor
    if gender == "Male":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    # Activity multiplier
    if activity == "Low":
        tdee = bmr * 1.2
    elif activity == "Moderate":
        tdee = bmr * 1.45
    else:
        tdee = bmr * 1.7

    # Goal adjustment
    if goal == "Weight Loss":
        calories = int(tdee * 0.8)  # 20% deficit
    elif goal == "Muscle Gain":
        calories = int(tdee * 1.15) # 15% surplus
    else:
        calories = int(tdee)

    return {
        "bmr": int(bmr),
        "tdee": int(tdee),
        "calories": calories,
        "weight_kg": weight,
        "weight_lbs": round(weight * 2.20462, 1),
        "goal": goal
    }
