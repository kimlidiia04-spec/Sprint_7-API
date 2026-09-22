import allure

from helpers import create_courier, get_courier_payload


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.story("Успешное создание курьера")
    @allure.title("Можно создать нового курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_courier(self, delete_courier):
        payload = get_courier_payload()

        response = create_courier(payload)
        delete_courier(payload["login"], payload["password"])

        assert response.status_code == 201

    @allure.story("Успешное создание курьера")
    @allure.title("После создания курьера возвращается ok true")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_courier_returns_ok_true(self, delete_courier):
        payload = get_courier_payload()

        response = create_courier(payload)
        delete_courier(payload["login"], payload["password"])

        assert response.json() == {"ok": True}

    @allure.story("Создание курьера без логина")
    @allure.title("Нельзя создать курьера без логина")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_courier_without_login(self):
        payload = get_courier_payload()
        del payload["login"]

        response = create_courier(payload)

        assert response.status_code == 400

    @allure.story("Создание курьера без пароля")
    @allure.title("Нельзя создать курьера без пароля")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_courier_without_password(self):
        payload = get_courier_payload()
        del payload["password"]

        response = create_courier(payload)

        assert response.status_code == 400

    @allure.story("Создание дубликата курьера")
    @allure.title("Нельзя создать курьера с уже существующим логином")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_duplicate_courier(self, registered_courier):
        response = create_courier(registered_courier)

        assert response.status_code == 409
