import random

# ===========================
# EXERCISE DATABASE
# ===========================

EXERCISES = {
    "push": {
        "gym": [
            "Bench Press — 4×8 (RPE 7)",
            "Incline Dumbbell Press — 3×10",
            "Chest Fly Machine — 3×12",
            "Shoulder Press — 3×10",
            "Lateral Raises — 3×15",
            "Tricep Rope Pushdown — 3×12"
        ],
        "home": [
            "Push Ups — 4×12",
            "Incline Push Ups — 3×12",
            "Pike Push Ups — 3×10",
            "Dips (Chair) — 3×12",
            "Tricep Extensions (Bottle) — 3×15"
        ],
        "minimal": [
            "Dumbbell Bench Press — 4×10",
            "Dumbbell Shoulder Press — 3×10",
            "Dumbbell Fly — 3×12",
            "Lateral Raises (DB/Band) — 3×15",
            "Tricep Kickbacks — 3×12"
        ]
    },

    "pull": {
        "gym": [
            "Lat Pulldown — 4×10",
            "Barbell Row — 4×8",
            "Seated Cable Row — 3×12",
            "Face Pulls — 3×15",
            "Bicep Curls — 3×12"
        ],
        "home": [
            "Inverted Rows (Table) — 3×10",
            "Back Widows — 3×12",
            "Towel Curls — 3×12",
            "Rear Delt Raises — 3×15"
        ],
        "minimal": [
            "Dumbbell Row — 4×10",
            "Band Row — 3×12",
            "Hammer Curls — 3×12",
            "Reverse Fly — 3×15"
        ]
    },

    "legs": {
        "gym": [
            "Barbell Squat — 5×5",
            "Leg Press — 4×10",
            "Lunges — 3×12",
            "Leg Curl — 3×12",
            "Calf Raises — 3×15"
        ],
        "home": [
            "Bodyweight Squat — 4×15",
            "Reverse Lunges — 3×12",
            "Glute Bridges — 3×15",
            "Wall Sit — 60s",
            "Calf Raises — 3×20"
        ],
        "minimal": [
            "Goblet Squat (DB) — 4×10",
            "Dumbbell Lunge — 3×12",
            "Step Ups — 3×12",
            "DB RDL — 3×10"
        ]
    },

    "core": {
        "any": [
            "Plank — 60s",
            "Leg Raises — 3×15",
            "Russian Twists — 3×20",
            "Bicycle Crunches — 3×20"
        ]
    }
}

# ===========================
# SPLIT LOGIC
# ===========================

def select_pool(location: str) -> str:
    """
    Chooses exercise pool based on workout location.
    """
    if location == "Gym":
        return "gym"
    return "minimal"  # hybrid default (dumbbells, bands, etc)


def generate_split(days: int):
    """
    Returns workout split for number of days.
    """
    if days == 3:
        return ["Full Body", "Full Body", "Full Body"]
    if days == 4:
        return ["Upper", "Lower", "Upper", "Lower"]
    if days == 5:
        return ["Push", "Pull", "Legs", "Upper", "Lower"]
    if days == 6:
        return ["Push", "Pull", "Legs", "Push", "Pull", "Legs"]

    # fallback for unexpected values
    return ["Full Body"] * days


# ===========================
# WORKOUT GENERATOR
# ===========================

def build_workout(day_type: str, pool: str):
    """
    Generates daily workout list based on split and equipment.
    """
    if day_type == "Push":
        return EXERCISES["push"][pool]

    if day_type == "Pull":
        return EXERCISES["pull"][pool]

    if day_type == "Legs":
        return EXERCISES["legs"][pool]

    if day_type in ["Upper", "Full Body"]:
        return (
            random.sample(EXERCISES["push"][pool], 2) +
            random.sample(EXERCISES["pull"][pool], 2) +
            random.sample(EXERCISES["legs"][pool], 1)
        )

    if day_type == "Lower":
        return EXERCISES["legs"][pool] + random.sample(EXERCISES["core"]["any"], 1)

    # default
    return random.sample(EXERCISES["core"]["any"], 2)


# ===========================
# MAIN PLANNER FUNCTION
# ===========================

def workout_plan(profile: dict):
    """
    Generates full weekly workout plan.
    
    Expected profile format:
    {
      "workout_days": int,
      "workout_location": "Gym" | "Home"
    }
    """
    days = profile["workout_days"]
    location = profile["workout_location"]

    pool = select_pool(location)
    split = generate_split(days)

    plan = {}
    for i, day_type in enumerate(split, 1):
        plan[f"Day {i} — {day_type}"] = build_workout(day_type, pool)

    return plan
