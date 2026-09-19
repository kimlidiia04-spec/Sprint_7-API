import allure
import requests

from helpers import YANDEX_SAMOKAT_URL, generate_random_string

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

@allure.feature("Создание курьера")
@allure.story("Успешное создание курьера")
@allure.title("Можно создать нового курьера")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_courier():
    payload = get_courier_payload()
    response = create_courier(payload)

    assert response.status_code == 201

@allure.feature("Создание курьера")
@allure.story("Успешное создание курьера")
@allure.title("После создания курьера возвращается ok true")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_courier_returns_ok_true():
    payload = get_courier_payload()
    response = create_courier(payload)

    assert response.json() == {"ok": True}

@allure.feature("Создание курьера")
@allure.story("Создание курьера без логина")
@allure.title("Нельзя создать курьера без логина")
@allure.severity(allure.severity_level.NORMAL)
def test_create_courier_without_login():
    payload = get_courier_payload()
    del payload["login"]
    response = create_courier(payload)

    assert response.status_code == 400

@allure.feature("Создание курьера")
@allure.story("Создание курьера без пароля")
@allure.title("Нельзя создать курьера без пароля")
@allure.severity(allure.severity_level.NORMAL)
def test_create_courier_without_password():
    payload = get_courier_payload()
    del payload["password"]
    response = create_courier(payload)

    assert response.status_code == 400

@allure.feature("Создание курьера")
@allure.story("Создание дубликата курьера")
@allure.title("Нельзя создать курьера с уже существующим логином")
@allure.severity(allure.severity_level.NORMAL)
def test_create_duplicate_courier():
    payload = get_courier_payload()

    create_courier(payload)
    response = create_courier(payload)

    assert response.status_code == 409