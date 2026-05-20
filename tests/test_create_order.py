import allure
from helpers.order_helper import OrderHelper


@allure.suite('Создание заказа')
class TestCreateOrder:

    @allure.title('Авторизованный пользователь может создать заказ')
    def test_authorized_user_can_create_order(self, create_and_delete_user, valid_ingredients):
        _, _, access_token = create_and_delete_user
        response = OrderHelper.create_order(valid_ingredients, access_token)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert 'name' in response_body
        assert 'order' in response_body

    @allure.title('Неавторизованный пользователь может создать заказ')
    def test_unauthorized_user_can_create_order(self, valid_ingredients):
        response = OrderHelper.create_order(valid_ingredients)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert 'name' in response_body
        assert 'order' in response_body

    @allure.title('Можно создать заказ с ингредиентами')
    def test_create_order_with_ingredients_success(self, valid_ingredients):
        response = OrderHelper.create_order(valid_ingredients)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert 'order' in response_body

    @allure.title('Нельзя создать заказ без ингредиентов')
    def test_create_order_without_ingredients_returns_error(self):
        response = OrderHelper.create_order([])
        response_body = response.json()

        assert response.status_code == 400
        assert response_body['success'] is False

    @allure.title('Нельзя создать заказ с неверным хешем ингредиентов')
    def test_create_order_with_invalid_ingredients_hash_returns_error(self):
        response = OrderHelper.create_order(['invalid_hash_12345'])

        assert response.status_code in [400, 500]