import random

class DietPlanner:

    def __init__(self):
        # Lacto-Vegetarian proteins (Indian realistic)
        self.proteins = [
            ("paneer", 265, 18, 6, 21, "Veg"),
            ("tofu", 76, 8, 2, 4, "Veg"),
            ("soy chunks", 345, 52, 33, 0.5, "Veg"),
            ("dal", 180, 12, 26, 1, "Veg"),
            ("rajma", 337, 24, 60, 1.2, "Veg"),
            ("chole", 364, 19, 61, 6, "Veg"),
            ("curd", 98, 11, 4.7, 5.3, "Veg")
        ]

        # Indian staple carbs + oats for fitness
        self.carbs = [
            ("roti", 110, 3, 18, 3, "Veg"),
            ("rice", 200, 4, 45, 1, "Veg"),
            ("poha", 180, 4, 27, 4, "Veg"),
            ("upma", 180, 5, 30, 7, "Veg"),
            ("oats", 389, 17, 66, 7, "Veg"),
            ("bread", 265, 9, 49, 3, "Veg")
        ]

        # clean snacks for weight goals
        self.snacks = [
            ("banana", 105, 1.3, 27, 0.3, "Veg"),
            ("apple", 95, 0.5, 25, 0.3, "Veg"),
            ("almonds", 80, 3, 3, 7, "Veg"),
            ("curd", 98, 11, 4.7, 5.3, "Veg")
        ]

    def scale(self, food, multiplier):
        (n, cal, p, c, f, d) = food
        return (n, cal*multiplier, p*multiplier, c*multiplier, f*multiplier, d)

    def generate_daily(self, profile, macros):
        goal = profile.get("goal", "Maintenance")

        # shuffle = anti repetition
        random.shuffle(self.proteins)
        random.shuffle(self.carbs)
        random.shuffle(self.snacks)

        # Portion tuning by goal
        if goal == "Muscle Gain":
            portion = dict(p=1.6, c=1.4, s=1.0)
        elif goal == "Weight Loss":
            portion = dict(p=1.3, c=0.8, s=0.7)
        else:
            portion = dict(p=1.0, c=1.0, s=1.0)

        breakfast = [
            self.scale(self.carbs[0], portion["c"]),
            self.scale(self.snacks[0], portion["s"])
        ]

        lunch = [
            self.scale(self.carbs[1], portion["c"]),
            self.scale(self.proteins[0], portion["p"])
        ]

        snack = [
            self.scale(self.snacks[1], portion["s"])
        ]

        dinner = [
            self.scale(self.proteins[1], portion["p"]),
            self.scale(self.carbs[2], portion["c"])
        ]

        plan = {
            "Breakfast": breakfast,
            "Lunch": lunch,
            "Snack": snack,
            "Dinner": dinner
        }

        return dict(plan=plan, macros=macros, goal=goal)
