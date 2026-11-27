from api.dog_api import get, is_image_url


def test_breed_images_returns_hound_photos():
    response = get("breed/hound/images")

    assert response.status_code == 200
    images = response.json()["message"]
    assert len(images) > 0
    for image in images:
        assert is_image_url(image)
        assert "/breeds/hound" in image


def test_breed_random_image_is_hound():
    image = get("breed/hound/images/random").json()["message"]

    assert is_image_url(image)
    assert "/breeds/hound" in image


def test_breed_random_images_returns_3_images():
    images = get("breed/hound/images/random/3").json()["message"]

    assert len(images) == 3
    for image in images:
        assert "/breeds/hound" in image


def test_unknown_breed_returns_404():
    response = get("breed/unknownbreed/images")

    assert response.status_code == 404
    assert response.json()["status"] == "error"
    assert response.json()["message"] == "Breed not found (main breed does not exist)"


def test_breed_name_in_capital_letters_works():
    response = get("breed/HOUND/images/random")

    assert response.status_code == 200
    assert "/breeds/hound" in response.json()["message"]
