import allure
from helpers.user_helper import UserHelper
from data.user_data import generate_user_data


@allure.suite('Изменение данных пользователя')
class TestUpdateUser:

    @allure.title('Авторизованный пользователь может изменить email')
    def test_authorized_user_can_change_email(self, create_and_delete_user):
        _, _, access_token = create_and_delete_user
        new_data = {'email': generate_user_data()['email']}

        response = UserHelper.update_user(new_data, access_token)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['user']['email'] == new_data['email']

    @allure.title('Авторизованный пользователь может изменить name')
    def test_authorized_user_can_change_name(self, create_and_delete_user):
        _, _, access_token = create_and_delete_user
        new_data = {'name': 'New_Test_Name'}

        response = UserHelper.update_user(new_data, access_token)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['user']['name'] == new_data['name']

    @allure.title('Авторизованный пользователь может изменить password')
    def test_authorized_user_can_change_password(self, create_and_delete_user):
        _, _, access_token = create_and_delete_user
        new_data = {'password': 'NewStrongPassword123'}

        response = UserHelper.update_user(new_data, access_token)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True

    @allure.title('Неавторизованный пользователь не может изменить email')
    def test_unauthorized_user_cannot_change_email(self):
        new_data = {'email': generate_user_data()['email']}

        response = UserHelper.update_user(new_data)
        response_body = response.json()

        assert response.status_code == 401
        assert response_body['success'] is False
        assert response_body['message'] == 'You should be authorised'

    @allure.title('Неавторизованный пользователь не может изменить name')
    def test_unauthorized_user_cannot_change_name(self):
        new_data = {'name': 'Unauthorized_Name'}

        response = UserHelper.update_user(new_data)
        response_body = response.json()

        assert response.status_code == 401
        assert response_body['success'] is False
        assert response_body['message'] == 'You should be authorised'

    @allure.title('Неавторизованный пользователь не может изменить password')
    def test_unauthorized_user_cannot_change_password(self):
        new_data = {'password': 'UnauthorizedPassword123'}

        response = UserHelper.update_user(new_data)
        response_body = response.json()

        assert response.status_code == 401
        assert response_body['success'] is False
        assert response_body['message'] == 'You should be authorised'