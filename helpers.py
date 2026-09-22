import random
import string

import allure
import requests

from data import YANDEX_SAMOKAT_URL

def generate_random_string(length=8):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

@allure.step("Подготовить данные для создания курьера")
def get_courier_payload(login=None, password=None, first_name="Test"):
    return {
        "login": login or generate_random_string(),
        "password": password or generate_random_string(),
        "firstName": first_name,
    }

@allure.step("Отправить запрос на создание курьера")
def create_courier(payload):
    return requests.post(f"{YANDEX_SAMOKAT_URL}/api/v1/courier", json=payload)

@allure.step("Создать нового курьера и получить логин и пароль")
def register_new_courier_and_return_login_password():
    login = generate_random_string()
    password = generate_random_string()
    first_name = "Test"
    payload = {"login": login, "password": password, "firstName": first_name}
    requests.post(f"{YANDEX_SAMOKAT_URL}/api/v1/courier", json=payload)
    return login, password

@allure.step("Отправить запрос на создание заказа")
def create_order(payload):
    return requests.post(f"{YANDEX_SAMOKAT_URL}/api/v1/orders", json=payload)

@allure.step("Отправить запрос на получение списка заказов")
def get_orders():
    return requests.get(f"{YANDEX_SAMOKAT_URL}/api/v1/orders")

@allure.step("Отправить запрос на авторизацию курьера")
def login_courier(payload):
    return requests.post(f"{YANDEX_SAMOKAT_URL}/api/v1/courier/login", json=payload)