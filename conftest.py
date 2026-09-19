import pytest

from helpers import register_new_courier_and_return_login_password

@pytest.fixture
def courier_data():
    login, password = register_new_courier_and_return_login_password()

    return {"login": login, "password": password}