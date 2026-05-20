import allure
from helpers.order_helper import OrderHelper


@allure.suite('Получение заказов пользователя')
class TestGetUserOrders:

    @allure.title('Авторизованный пользователь может получить свои заказы')
    def test_authorized_user_can_get_orders(self, create_and_delete_user, valid_ingredients):
        _, _, access_token = create_and_delete_user

        # Сначала создаём заказ, чтобы у пользователя точно была история заказов.
        OrderHelper.create_order(valid_ingredients, access_token)

        response = OrderHelper.get_user_orders(access_token)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert 'orders' in response_body

    @allure.title('Неавторизованный пользователь не может получить свои заказы')
    def test_unauthorized_user_cannot_get_orders(self):
        response = OrderHelper.get_user_orders()
        response_body = response.json()

        assert response.status_code == 401
        assert response_body['success'] is False
        assert response_body['message'] == 'You should be authorised'