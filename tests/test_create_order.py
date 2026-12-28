import allure

from data import ORDER_BLACK, ORDER_GREY, ORDER_BLACK_AND_GREY, ORDER_WITHOUT_COLOR
from helpers import create_order

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Cоздать заказ с чёрным цветом")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_with_black_color(self):
        response = create_order(ORDER_BLACK)
        assert "track" in response.json()

    @allure.title("Cоздать заказ с серым цветом")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_with_grey_color(self):
        response = create_order(ORDER_GREY)
        assert "track" in response.json()

    @allure.title("Cоздать заказ с чёрным и серым цветами")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_with_black_and_grey_colors(self):
        response = create_order(ORDER_BLACK_AND_GREY)
        assert "track" in response.json()

    @allure.title("Cоздать заказ без указания цвета")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_without_color(self):
        response = create_order(ORDER_WITHOUT_COLOR)
        assert "track" in response.json()