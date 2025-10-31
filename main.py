from util import FOOD_LIST, parse_user_input
from pyswip import Prolog

FILENAME = "food_rec.pl"

PREDICATES = {
    "child": "isChildish(Food)",
    "bigger_child": "isBiggerChildish(Food)",
    "young_man": "isForYoungMen(Food)",
    "man": "isForMen(Food)",
}

try:
    prolog = Prolog()
    prolog.consult(FILENAME)
except Exception as e:
    print(f"No such file: {e}")
    exit(1)


def get_user_preferences():
    while True:
        print("Tell me about yourself in this format please:")
        print(" - I am 21 years old, I like salty, sea food, I have 500 rub")
        print(" - I am 35 years old, I like diet food, I have 500 rub")

        user_input = input()
        age, food_list, money = parse_user_input(user_input)
        if age is None or money is None:
            print("parse error")
        elif not food_list:
            print(f"please enter type of food u like ({FOOD_LIST})")
        elif age <= 0 or money <= 0:
            print("age and money should be positive numbers")
        else:
            break
    return age, food_list, money


def execute_prolog_query(query_str):
    try:
        results = list(prolog.query(query_str))
        return results
    except Exception as e:
        print(f"query execution error: {e}")
        return []


while True:
    age, foods, money = get_user_preferences()
    budget = "low" if money <= 400 else "middle" if money <= 1500 else "high"

    age_str = (
        "child"
        if age <= 14
        else "bigger_child"
        if age <= 18
        else "young_man"
        if age <= 30
        else "man"
    )
    query_parts = []
    query_parts_best = []
    query_parts.append(PREDICATES[age_str])
    query_parts.append(",(")
    query_parts_best.append("(")
    for food_t in foods:
        query_parts.append(f"food(Food,{food_t},{budget}, _)")
        query_parts.append(";")
        query_parts_best.append(f"food(Food,{food_t},{budget},{age_str})")
        query_parts_best.append(";")
    query_parts[-1] = ")."
    query_parts_best[-1] = ")."

    query = "".join(query_parts)
    query_best = "".join(query_parts_best)

    results = execute_prolog_query(query)
    best_results = execute_prolog_query(query_best)

    if results:
        print("My recommendations for you are:")
        found_food = set(result["Food"] for result in results)
        for dish in sorted(list(found_food)):
            print(f"\t* {dish}")
        if best_results:
            print("Best of them are:")
            found_food = set(result["Food"] for result in best_results)
            for dish in sorted(found_food):
                print(f"\t* {dish}")
    else:
        print("Sorry, for now I have nothing to suggest...")

    restart = input("Again? [Y/n] ")
    if restart == "n":
        break
