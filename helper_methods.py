import requests

from curl import Url
from data import KeyWords

class HelperMethods:

    # Отправляем запрос на создание пользователя через API
    @staticmethod
    def register_new_user(user_data):
        return requests.post(f'{Url.BASE_URL+Url.REGISTER_USER}', data=user_data)

    # Отправляем запрос на удаление существующего пользователя через API
    @staticmethod
    def delete_user(access_token):
        return requests.delete(f'{Url.BASE_URL+Url.DELETE_USER}', headers={KeyWords.AUTH_FIELD: access_token})
