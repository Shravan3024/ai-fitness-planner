def macro_summary(profile, calories):
    weight_kg = profile["weight_kg"]
    goal = profile.get("goal", "Maintenance")

    if goal == "Muscle Gain":
        protein = round(weight_kg * 2.0, 1)
    elif goal == "Weight Loss":
        protein = round(weight_kg * 2.2, 1)
    else:
        protein = round(weight_kg * 1.8, 1)

    # kcal
    protein_kcal = protein * 4

    if goal == "Muscle Gain":
        fat_percent = 0.25
        carb_percent = 0.50
    elif goal == "Weight Loss":
        fat_percent = 0.25
        carb_percent = 0.40
    else:
        fat_percent = 0.25
        carb_percent = 0.45

    fat_kcal = calories * fat_percent
    carb_kcal = calories * carb_percent

    fat = round(fat_kcal / 9, 1)
    carbs = round(carb_kcal / 4, 1)

    return {
        "protein_g": protein,
        "carbs_g": carbs,
        "fat_g": fat,
        "calories": calories,
        "goal": goal
    }
