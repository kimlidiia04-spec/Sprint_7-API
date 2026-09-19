import allure
import requests

from helpers import YANDEX_SAMOKAT_URL, generate_random_string

@allure.step("Отправить запрос на авторизацию курьера")
def login_courier(payload):
    return requests.post(f"{YANDEX_SAMOKAT_URL}/api/v1/courier/login", json=payload)

@allure.feature("Авторизация курьера")
@allure.story("Успешная авторизация")
@allure.title("Курьер может авторизоваться")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_courier(courier_data):
    payload = {"login": courier_data["login"], "password": courier_data["password"]}
    response = login_courier(payload)

    assert response.status_code == 200

@allure.feature("Авторизация курьера")
@allure.story("Успешная авторизация")
@allure.title("При успешной авторизации возвращается id курьера")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_courier_returns_id(courier_data):
    payload = {"login": courier_data["login"], "password": courier_data["password"]}
    response = login_courier(payload)

    assert "id" in response.json()

@allure.feature("Авторизация курьера")
@allure.story("Неверный пароль")
@allure.title("Нельзя авторизоваться с неверным паролем")
@allure.severity(allure.severity_level.NORMAL)
def test_login_courier_with_wrong_password(courier_data):
    payload = {"login": courier_data["login"], "password": generate_random_string()}
    response = login_courier(payload)

    assert response.status_code == 404

@allure.feature("Авторизация курьера")
@allure.story("Несуществующий логин")
@allure.title("Нельзя авторизоваться с несуществующим логином")
@allure.severity(allure.severity_level.NORMAL)
def test_login_courier_with_wrong_login():
    payload = {"login": generate_random_string(), "password": generate_random_string()}
    response = login_courier(payload)

    assert response.status_code == 404

@allure.feature("Авторизация курьера")
@allure.story("Отсутствует обязательное поле")
@allure.title("Нельзя авторизоваться без логина")
@allure.severity(allure.severity_level.NORMAL)
def test_login_courier_without_login(courier_data):
    payload = {"password": courier_data["password"]}
    response = login_courier(payload)

    assert response.status_code == 400

@allure.feature("Авторизация курьера")
@allure.story("Отсутствует обязательное поле")
@allure.title("Нельзя авторизоваться без пароля")
@allure.severity(allure.severity_level.NORMAL)
def test_login_courier_without_password(courier_data):
    payload = {"login": courier_data["login"]}
    response = login_courier(payload)

    assert response.status_code == 400