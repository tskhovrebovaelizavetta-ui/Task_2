import requests
import allure
from urls import CREATE_ORDER, GET_USER_ORDERS, INGREDIENTS


class OrderHelper:

    @staticmethod
    @allure.step('Получить список ингредиентов')
    def get_ingredients():
        return requests.get(INGREDIENTS)

    @staticmethod
    @allure.step('Создать заказ')
    def create_order(ingredients, access_token=None):
        headers = {}
        if access_token:
            headers['Authorization'] = access_token
        return requests.post(CREATE_ORDER, json={'ingredients': ingredients}, headers=headers)

    @staticmethod
    @allure.step('Получить заказы пользователя')
    def get_user_orders(access_token=None):
        headers = {}
        if access_token:
            headers['Authorization'] = access_token
        return requests.get(GET_USER_ORDERS, headers=headers)