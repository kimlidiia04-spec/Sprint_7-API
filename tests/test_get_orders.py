import allure
import requests

from helpers import YANDEX_SAMOKAT_URL

@allure.step("Отправить запрос на получение списка заказов")
def get_orders():
    return requests.get(f"{YANDEX_SAMOKAT_URL}/api/v1/orders")

@allure.feature("Получение списка заказов")
@allure.story("Успешное получение списка заказов")
@allure.title("Можно получить список заказов")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_orders():
    response = get_orders()

    assert "orders" in response.json()