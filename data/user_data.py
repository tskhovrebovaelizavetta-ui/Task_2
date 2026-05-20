import random
import string


def generate_random_string(length=8):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


def generate_user_data():
    random_part = generate_random_string()
    return {
        'email': f'test_{random_part}@yandex.ru',
        'password': f'Password_{random_part}',
        'name': f'User_{random_part}'
    }


VALID_LOGIN_DATA = {
    'email': 'заменяется_в_тесте',
    'password': 'заменяется_в_тесте'
}

INVALID_LOGIN_DATA = {
    'email': 'wrong_user@yandex.ru',
    'password': 'wrong_password'
}

MISSING_FIELD_DATA = [
    {'email': '', 'password': '123456', 'name': 'TestUser'},
    {'email': 'test_missing@yandex.ru', 'password': '', 'name': 'TestUser'},
    {'email': 'test_missing@yandex.ru', 'password': '123456', 'name': ''}
]