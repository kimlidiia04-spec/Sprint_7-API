import random
import string

import allure
import requests

YANDEX_SAMOKAT_URL = "https://qa-scooter.praktikum-services.ru"

def generate_random_string(length=8):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

@allure.step("Создать нового курьера и получить логин и пароль")
def register_new_courier_and_return_login_password():
    login = generate_random_string()
    password = generate_random_string()
    first_name = "Test"

    payload = {"login": login, "password": password, "firstName": first_name}

    response = requests.post(f"{YANDEX_SAMOKAT_URL}/api/v1/courier", json=payload)

    assert response.status_code == 201, f"Не удалось создать курьера для теста: {response.status_code}, {response.text}"

    return login, password
