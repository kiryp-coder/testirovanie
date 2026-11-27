from api.dog_api import get, is_image_url


def test_random_image_returns_one_image():
    response = get("breeds/image/random")

    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert is_image_url(response.json()["message"])


def test_random_images_returns_3_images():
    images = get("breeds/image/random/3").json()["message"]

    assert len(images) == 3
    for image in images:
        assert is_image_url(image)


def test_random_images_maximum_50_works():
    images = get("breeds/image/random/50").json()["message"]

    assert len(images) == 50


def test_random_images_over_50_is_limited_to_50():
    images = get("breeds/image/random/51").json()["message"]

    assert len(images) <= 50


def test_random_images_with_letters_is_rejected():
    response = get("breeds/image/random/abc")

    assert response.status_code == 400
