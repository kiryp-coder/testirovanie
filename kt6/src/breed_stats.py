import asyncio

from src.dog_client import get_all_breeds, get_breed_image


async def count_breeds_with_sub_breeds():
    breeds = await get_all_breeds()
    count = 0
    for breed in breeds:
        if len(breeds[breed]) > 0:
            count = count + 1
    return count


async def find_breed_with_most_sub_breeds():
    breeds = await get_all_breeds()
    best_breed = ""
    best_count = 0
    for breed in breeds:
        if len(breeds[breed]) > best_count:
            best_breed = breed
            best_count = len(breeds[breed])
    return best_breed


async def get_images_for_breeds(breeds):
    tasks = []
    for breed in breeds:
        tasks.append(get_breed_image(breed))
    images = await asyncio.gather(*tasks)
    return images
