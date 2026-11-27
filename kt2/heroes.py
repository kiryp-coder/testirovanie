import json

SOURCE_FILE = "data/SuperHero.json"
RESULT_FILE = "superhero_new.json"

NEW_HEROES = [
    {
        "name": "Night Owl",
        "age": 24,
        "secretIdentity": "Kira Volkova",
        "powers": ["Night vision", "Silent flight"],
    },
    {
        "name": "Iron Wall",
        "age": 45,
        "secretIdentity": "Boris Stone",
        "powers": ["Super strength", "Bulletproof skin"],
    },
    {
        "name": "Quick Byte",
        "age": 19,
        "secretIdentity": "Ivan Petrov",
        "powers": ["Super speed", "Hacking"],
    },
]


def load_squad(file_name):
    with open(file_name, encoding="utf-8") as file:
        squad = json.load(file)
    return squad


def add_heroes(squad, new_heroes):
    for hero in new_heroes:
        squad["members"].append(hero)


def get_age(hero):
    return hero["age"]


def sort_heroes_by_age(squad):
    squad["members"].sort(key=get_age)


def save_squad(squad, file_name):
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(squad, file, ensure_ascii=False, indent=2)


def main():
    squad = load_squad(SOURCE_FILE)
    add_heroes(squad, NEW_HEROES)
    sort_heroes_by_age(squad)
    save_squad(squad, RESULT_FILE)

    print("Результат сохранён в", RESULT_FILE)
    for hero in squad["members"]:
        print(hero["age"], "-", hero["name"])


if __name__ == "__main__":
    main()
