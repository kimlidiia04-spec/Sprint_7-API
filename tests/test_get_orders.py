import allure

from helpers import get_orders

@allure.feature("Получение списка заказов")
class TestGetOrders:

    @allure.title("Получить список заказов")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_orders(self):
        response = get_orders()
        assert "orders" in response.json()