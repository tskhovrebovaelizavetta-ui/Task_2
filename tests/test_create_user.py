import allure
from data.user_data import generate_user_data, MISSING_FIELD_DATA
from helpers.user_helper import UserHelper


@allure.suite('Создание пользователя')
class TestCreateUser:

    @allure.title('Успешное создание уникального пользователя')
    def test_create_unique_user_success(self):
        user_data = generate_user_data()
        response = UserHelper.create_user(user_data)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['user']['email'] == user_data['email']
        assert response_body['user']['name'] == user_data['name']

        access_token = response_body.get('accessToken')
        if access_token:
            UserHelper.delete_user(access_token)

    @allure.title('Нельзя создать уже существующего пользователя')
    def test_create_existing_user_returns_error(self, create_and_delete_user):
        user_data, _, _ = create_and_delete_user
        response = UserHelper.create_user(user_data)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body['success'] is False
        assert response_body['message'] == 'User already exists'

    @allure.title('Нельзя создать пользователя без обязательного поля')
    def test_create_user_without_required_field_returns_error(self):
        for invalid_user_data in MISSING_FIELD_DATA:
            response = UserHelper.create_user(invalid_user_data)
            response_body = response.json()

            assert response.status_code == 403
            assert response_body['success'] is False
            assert response_body['message'] == 'Email, password and name are required fields'