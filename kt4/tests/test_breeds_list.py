from api.dog_api import get


def test_list_all_returns_success():
    response = get("breeds/list/all")

    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_list_all_has_more_than_50_breeds():
    breeds = get("breeds/list/all").json()["message"]

    assert len(breeds) > 50


def test_known_breeds_are_in_list():
    breeds = get("breeds/list/all").json()["message"]

    assert "hound" in breeds
    assert "bulldog" in breeds
    assert "retriever" in breeds
    assert "terrier" in breeds
    assert "pug" in breeds


def test_sub_breeds_are_lists():
    breeds = get("breeds/list/all").json()["message"]

    for breed in breeds:
        assert type(breeds[breed]) == list


def test_breed_names_are_lowercase():
    breeds = get("breeds/list/all").json()["message"]

    for breed in breeds:
        assert breed == breed.lower()
