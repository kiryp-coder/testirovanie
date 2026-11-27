from api.dog_api import get


def test_sub_breeds_list_returns_success():
    response = get("breed/hound/list")

    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_hound_has_known_sub_breeds():
    sub_breeds = get("breed/hound/list").json()["message"]

    assert "afghan" in sub_breeds
    assert "basset" in sub_breeds
    assert "english" in sub_breeds


def test_pug_has_no_sub_breeds():
    sub_breeds = get("breed/pug/list").json()["message"]

    assert sub_breeds == []


def test_sub_breeds_match_full_list():
    sub_breeds = get("breed/hound/list").json()["message"]
    all_breeds = get("breeds/list/all").json()["message"]

    assert sorted(sub_breeds) == sorted(all_breeds["hound"])


def test_unknown_breed_sub_breeds_returns_404():
    response = get("breed/unknownbreed/list")

    assert response.status_code == 404
    assert response.json()["status"] == "error"
