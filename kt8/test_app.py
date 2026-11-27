import allure
import pytest

from app import get_json

WEATHER_URL = "https://api.open-meteo.com/v1/forecast?latitude=55.75&longitude=37.62&current_weather=true"
WRONG_WEATHER_URL = "https://api.open-meteo.com/v1/forecast?latitude=999&longitude=37.62&current_weather=true"
DOG_RANDOM_URL = "https://dog.ceo/api/breeds/image/random"
DOG_BREEDS_URL = "https://dog.ceo/api/breeds/list/all"
WRONG_DOG_URL = "https://dog.ceo/api/breed/unknownbreed/images"


@pytest.mark.asyncio
@allure.feature("JSON response")
@allure.story("Weather API")
@allure.title("Погода в Москве")
@allure.description("get_json возвращает JSON с координатами Москвы и текущей погодой.")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("json", "weather")
async def test_get_json_weather(event_loop):
    result = await get_json(WEATHER_URL)

    assert result is not None
    assert result["latitude"] > 55 and result["latitude"] < 56
    assert result["longitude"] > 37 and result["longitude"] < 38
    assert "temperature" in result["current_weather"]
    assert "windspeed" in result["current_weather"]


@pytest.mark.asyncio
@allure.feature("JSON response")
@allure.story("Dog API")
@allure.title("Случайная собака")
@allure.description("get_json возвращает статус success и ссылку на фото собаки.")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("json", "dogs")
async def test_get_json_random_dog(event_loop):
    result = await get_json(DOG_RANDOM_URL)

    assert result is not None
    assert result["status"] == "success"
    assert result["message"].startswith("https://images.dog.ceo/breeds/")


@pytest.mark.asyncio
@allure.feature("JSON response")
@allure.story("Dog API")
@allure.title("Список пород")
@allure.description("get_json возвращает список пород, в нём у hound есть подпорода afghan.")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("json", "dogs")
async def test_get_json_breeds_list(event_loop):
    result = await get_json(DOG_BREEDS_URL)

    assert result is not None
    assert "afghan" in result["message"]["hound"]


@pytest.mark.asyncio
@allure.feature("Обработка ошибок")
@allure.story("Ответ не 200")
@allure.title("Неизвестная порода (404) — функция возвращает None")
@allure.description("Сервер ответил 404, get_json не падает, а возвращает None.")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("errors")
async def test_get_json_returns_none_on_404(event_loop):
    result = await get_json(WRONG_DOG_URL)

    assert result is None


@pytest.mark.asyncio
@allure.feature("Обработка ошибок")
@allure.story("Ответ не 200")
@allure.title("Неправильные координаты (400) — функция возвращает None")
@allure.description("Сервер ответил 400, get_json не падает, а возвращает None.")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("errors")
async def test_get_json_returns_none_on_400(event_loop):
    result = await get_json(WRONG_WEATHER_URL)

    assert result is None
