import re

food_list = {
    "острое": "spicy",
    "соленое": "salty",
    "сладкое": "sweet",
    "мясное": "meet",
    "морское": "sea",
    "диетическое": "diet",
}


def parse_user_input(string: str):
    pattern = r"мне (\d+) лет, мне нравится: (.+), у меня (\d+) (р|руб)$"
    match = re.search(pattern, string, re.IGNORECASE)

    if match:
        age_str, food_str, budget_str = match.groups()
        food = [f.strip().lower() for f in food_str.split(",")]
        if not all(x in food_list for x in food):
            return None, [], None
        return int(age_str), food_list, int(budget_str)

    return None, [], None
