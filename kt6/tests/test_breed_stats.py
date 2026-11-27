from src.breed_stats import count_breeds_with_sub_breeds, find_breed_with_most_sub_breeds, get_images_for_breeds
from src.dog_client import get_all_breeds


async def test_some_breeds_have_sub_breeds():
    count = await count_breeds_with_sub_breeds()
    all_breeds = await get_all_breeds()

    assert count > 0
    assert count < len(all_breeds)


async def test_breed_with_most_sub_breeds_is_found():
    best_breed = await find_breed_with_most_sub_breeds()
    all_breeds = await get_all_breeds()

    assert best_breed in all_breeds
    for breed in all_breeds:
        assert len(all_breeds[breed]) <= len(all_breeds[best_breed])


async def test_images_for_three_breeds():
    images = await get_images_for_breeds(["pug", "akita", "beagle"])

    assert len(images) == 3
    assert "/breeds/pug/" in images[0]
    assert "/breeds/akita/" in images[1]
    assert "/breeds/beagle/" in images[2]
