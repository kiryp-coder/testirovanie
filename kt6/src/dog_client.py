import httpx

BASE_URL = "https://dog.ceo/api"


async def get_message(path):
    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL + "/" + path, timeout=15)
    data = response.json()
    if data["status"] != "success":
        raise ValueError(data["message"])
    return data["message"]


async def get_all_breeds():
    return await get_message("breeds/list/all")


async def get_sub_breeds(breed):
    return await get_message("breed/" + breed + "/list")


async def get_breed_image(breed):
    return await get_message("breed/" + breed + "/images/random")


async def get_random_images(count):
    if count < 1 or count > 50:
        raise ValueError("Количество картинок должно быть от 1 до 50")
    return await get_message("breeds/image/random/" + str(count))
