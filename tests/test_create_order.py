import allure
import pytest
import requests

from helpers import YANDEX_SAMOKAT_URL

@allure.step("Отправить запрос на создание заказа")
def create_order(payload):
    return requests.post(f"{YANDEX_SAMOKAT_URL}/api/v1/orders", json=payload)

@allure.feature("Создание заказа")
@allure.story("Создание заказа с разными цветами")
@allure.title("Можно создать заказ с разными вариантами цвета")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("color",[["BLACK"], ["GREY"], ["BLACK", "GREY"], None], ids=["black", "grey", "black_and_grey", "no_color"])
def test_create_order_with_different_colors(color):
    payload = {
        "firstName": "Иван",
        "lastName": "Петров",
        "address": "Москва, Тверская, 23",
        "metroStation": "Тверская",
        "phone": "+79161234567",
        "rentTime": 1,
        "deliveryDate": "2026-09-25",
        "comment": "Позвонить за 15 минут"
    }

    if color is not None:
        payload["color"] = color

    response = create_order(payload)

    assert "track" in response.json()