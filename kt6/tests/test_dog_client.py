import pytest

from src.dog_client import get_all_breeds, get_breed_image, get_random_images, get_sub_breeds


async def test_all_breeds_contains_hound():
    breeds = await get_all_breeds()

    assert "hound" in breeds


async def test_hound_has_afghan_sub_breed():
    sub_breeds = await get_sub_breeds("hound")

    assert "afghan" in sub_breeds


async def test_breed_image_is_pug_photo():
    image = await get_breed_image("pug")

    assert image.startswith("https://images.dog.ceo/breeds/pug/")


async def test_random_images_returns_3_images():
    images = await get_random_images(3)

    assert len(images) == 3


async def test_zero_images_is_not_allowed():
    with pytest.raises(ValueError):
        await get_random_images(0)


async def test_51_images_is_not_allowed():
    with pytest.raises(ValueError):
        await get_random_images(51)


async def test_unknown_breed_gives_error():
    with pytest.raises(ValueError):
        await get_breed_image("unknownbreed")
