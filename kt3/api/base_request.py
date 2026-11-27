import time

import requests


class BaseRequest:
    def __init__(self, base_url):
        self.base_url = base_url

    def send(self, method, endpoint, body=None):
        url = self.base_url + "/" + endpoint
        response = requests.request(method, url, json=body, timeout=15)
        print(method, url, "->", response.status_code)
        print(response.text)
        return response

    def get(self, endpoint):
        return self.send("GET", endpoint)

    def post(self, endpoint, body):
        return self.send("POST", endpoint, body)

    def put(self, endpoint, body):
        return self.send("PUT", endpoint, body)

    def delete(self, endpoint):
        return self.send("DELETE", endpoint)

    def get_until_status(self, endpoint, expected_status):
        for attempt in range(10):
            response = self.get(endpoint)
            if response.status_code == expected_status:
                return response
            time.sleep(1)
        return response
