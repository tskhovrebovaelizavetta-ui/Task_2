import pytest
from data.user_data import generate_user_data
from helpers.user_helper import UserHelper
from helpers.order_helper import OrderHelper


@pytest.fixture
def create_and_delete_user():
    user_data = generate_user_data()
    response = UserHelper.create_user(user_data)

    access_token = None
    if response.status_code == 200:
        access_token = response.json().get('accessToken')

    yield user_data, response, access_token

    if access_token:
        UserHelper.delete_user(access_token)


@pytest.fixture
def valid_ingredients():
    response = OrderHelper.get_ingredients()
    ingredients_data = response.json()['data']
    return [ingredients_data[0]['_id'], ingredients_data[1]['_id']]