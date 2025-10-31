import re

FOOD_LIST = [
    "spicy",
    "salty",
    "sweet",
    "meat",
    "sea",
    "diet",
]


def parse_user_input(string: str):
    pattern = r"I am (\d+) years old, I like (.+) food, I have (\d+) rub$"
    match = re.search(pattern, string, re.IGNORECASE)

    if match:
        age_str, food_str, budget_str = match.groups()
        food = [f.strip().lower() for f in food_str.split(",")]
        if not all(x in FOOD_LIST for x in food):
            return None, [], None
        return int(age_str), food, int(budget_str)

    return None, [], None
