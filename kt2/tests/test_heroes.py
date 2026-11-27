from heroes import NEW_HEROES, RESULT_FILE, SOURCE_FILE, add_heroes, load_squad, main, sort_heroes_by_age


def test_source_file_has_3_heroes():
    squad = load_squad(SOURCE_FILE)
    assert len(squad["members"]) == 3


def test_new_heroes_are_added():
    squad = load_squad(SOURCE_FILE)
    add_heroes(squad, NEW_HEROES)
    assert len(squad["members"]) == 6


def test_heroes_are_sorted_by_age():
    squad = load_squad(SOURCE_FILE)
    add_heroes(squad, NEW_HEROES)
    sort_heroes_by_age(squad)

    heroes = squad["members"]
    for position in range(len(heroes) - 1):
        assert heroes[position]["age"] <= heroes[position + 1]["age"]


def test_result_file_is_correct():
    main()
    squad = load_squad(RESULT_FILE)

    assert len(squad["members"]) == 6
    assert squad["members"][0]["name"] == "Quick Byte"
    assert squad["members"][-1]["name"] == "Eternal Flame"
