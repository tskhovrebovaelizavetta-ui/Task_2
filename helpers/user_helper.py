import requests
import allure
from urls import REGISTER_USER, LOGIN_USER, UPDATE_USER


class UserHelper:

    @staticmethod
    @allure.step('Создать пользователя')
    def create_user(payload):
        return requests.post(REGISTER_USER, json=payload)

    @staticmethod
    @allure.step('Логин пользователя')
    def login_user(payload):
        return requests.post(LOGIN_USER, json=payload)

    @staticmethod
    @allure.step('Изменить данные пользователя')
    def update_user(payload, access_token=None):
        headers = {}
        if access_token:
            headers['Authorization'] = access_token
        return requests.patch(UPDATE_USER, json=payload, headers=headers)

    @staticmethod
    @allure.step('Удалить пользователя через API')
    def delete_user(access_token):
        headers = {'Authorization': access_token}
        return requests.delete(UPDATE_USER, headers=headers)