import allure

from helpers import generate_random_string, login_courier


@allure.feature("Авторизация курьера")
class TestLoginCourier:

    @allure.story("Успешная авторизация")
    @allure.title("Курьер может авторизоваться")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_courier(self, courier_data):
        payload = {"login": courier_data["login"], "password": courier_data["password"]}
        response = login_courier(payload)
        assert response.status_code == 200

    @allure.story("Успешная авторизация")
    @allure.title("При успешной авторизации возвращается id курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_courier_returns_id(self, courier_data):
        payload = {"login": courier_data["login"], "password": courier_data["password"]}
        response = login_courier(payload)
        assert "id" in response.json()

    @allure.story("Неверный пароль")
    @allure.title("Нельзя авторизоваться с неверным паролем")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_courier_with_wrong_password(self, courier_data):
        payload = {"login": courier_data["login"], "password": generate_random_string()}
        response = login_courier(payload)
        assert response.status_code == 404

    @allure.story("Несуществующий логин")
    @allure.title("Нельзя авторизоваться с несуществующим логином")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_courier_with_wrong_login(self):
        payload = {"login": generate_random_string(), "password": generate_random_string()}
        response = login_courier(payload)
        assert response.status_code == 404

    @allure.story("Отсутствует обязательное поле")
    @allure.title("Нельзя авторизоваться без логина")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_courier_without_login(self, courier_data):
        payload = {"password": courier_data["password"]}
        response = login_courier(payload)
        assert response.status_code == 400

    @allure.story("Отсутствует обязательное поле")
    @allure.title("Нельзя авторизоваться без пароля")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_courier_without_password(self, courier_data):
        payload = {"login": courier_data["login"]}
        response = login_courier(payload)
        assert response.status_code == 400