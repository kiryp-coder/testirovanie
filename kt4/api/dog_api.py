import requests

BASE_URL = "https://dog.ceo/api"


def get(path):
    url = BASE_URL + "/" + path
    response = requests.get(url, timeout=15)
    return response


def is_image_url(url):
    if not url.startswith("https://images.dog.ceo/breeds/"):
        return False
    if url.endswith(".jpg") or url.endswith(".jpeg") or url.endswith(".png"):
        return True
    return False
