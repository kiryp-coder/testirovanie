from api.dog_api import get, is_image_url


def test_sub_breed_images_returns_afghan_photos():
    response = get("breed/hound/afghan/images")

    assert response.status_code == 200
    images = response.json()["message"]
    assert len(images) > 0
    for image in images:
        assert is_image_url(image)
        assert "/breeds/hound-afghan/" in image


def test_sub_breed_random_image_is_afghan():
    image = get("breed/hound/afghan/images/random").json()["message"]

    assert is_image_url(image)
    assert "/breeds/hound-afghan/" in image


def test_sub_breed_random_images_returns_3_images():
    images = get("breed/hound/afghan/images/random/3").json()["message"]

    assert len(images) == 3
    for image in images:
        assert "/breeds/hound-afghan/" in image


def test_unknown_sub_breed_returns_404():
    response = get("breed/hound/unknownsub/images")

    assert response.status_code == 404
    assert response.json()["message"] == "Breed not found (sub breed does not exist)"


def test_sub_breed_of_unknown_breed_returns_404():
    response = get("breed/unknownbreed/afghan/images")

    assert response.status_code == 404
    assert response.json()["status"] == "error"
