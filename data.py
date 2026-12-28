YANDEX_SAMOKAT_URL = "https://qa-scooter.praktikum-services.ru"

ORDER_BASE_DATA = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "Москва, Тверская, 23",
    "metroStation": "Тверская",
    "phone": "+79161234567",
    "rentTime": 1,
    "deliveryDate": "2026-09-25",
    "comment": "Позвонить за 15 минут"
}

ORDER_BLACK = {**ORDER_BASE_DATA, "color": ["BLACK"]}
ORDER_GREY = {**ORDER_BASE_DATA, "color": ["GREY"]}
ORDER_BLACK_AND_GREY = {**ORDER_BASE_DATA, "color": ["BLACK", "GREY"]}
ORDER_WITHOUT_COLOR = {**ORDER_BASE_DATA}