import pytest
import requests

from data import YANDEX_SAMOKAT_URL
from helpers import create_courier, get_courier_payload, register_new_courier_and_return_login_password


@pytest.fixture
def delete_courier():
    courier_data = {}

    def set_courier_data(login, password):
        courier_data["login"] = login
        courier_data["password"] = password

    yield set_courier_data

    if courier_data:
        response = requests.post(f"{YANDEX_SAMOKAT_URL}/api/v1/courier/login", json=courier_data)
        if response.status_code == 200:
            courier_id = response.json()["id"]
            requests.delete(f"{YANDEX_SAMOKAT_URL}/api/v1/courier/{courier_id}")


@pytest.fixture
def courier_data(delete_courier):
    login, password = register_new_courier_and_return_login_password()
    delete_courier(login, password)
    return {"login": login, "password": password}

@pytest.fixture
def registered_courier(delete_courier):
    payload = get_courier_payload()
    create_courier(payload)
    delete_courier(payload["login"], payload["password"])
    return payload