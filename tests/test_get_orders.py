import allure

from helpers import get_orders

@allure.feature("Получение списка заказов")
class TestGetOrders:

    @allure.story("Успешное получение списка заказов")
    @allure.title("Можно получить список заказов")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_orders(self):
        response = get_orders()
        assert "orders" in response.json()