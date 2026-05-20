import allure
from helpers.user_helper import UserHelper
from data.user_data import INVALID_LOGIN_DATA


@allure.suite('Логин пользователя')
class TestLoginUser:

    @allure.title('Логин под существующим пользователем')
    def test_login_existing_user_success(self, create_and_delete_user):
        user_data, _, _ = create_and_delete_user
        login_data = {
            'email': user_data['email'],
            'password': user_data['password']
        }

        response = UserHelper.login_user(login_data)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['user']['email'] == user_data['email']
        assert response_body['user']['name'] == user_data['name']

    @allure.title('Логин с неверными логином и паролем')
    def test_login_with_invalid_credentials_returns_error(self):
        response = UserHelper.login_user(INVALID_LOGIN_DATA)
        response_body = response.json()

        assert response.status_code == 401
        assert response_body['success'] is False
        assert response_body['message'] == 'email or password are incorrect'