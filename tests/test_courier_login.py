import pytest
import allure
from helpers import generate_random_string
from api.courier_api import CourierAPI
from data import ERROR_MESSAGES


@allure.feature('Курьер')
@allure.story('Логин курьера')
class TestCourierLogin:

    @allure.title('Успешная авторизация возвращает статус 200 и ID курьера в теле ответа')
    def test_courier_login_success(self, create_courier):
        login, password, _ = create_courier
        payload = {"login": login, "password": password}

        response = CourierAPI.login_courier(payload)

        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title('Авторизация с неверным паролем возвращает статус 404 и текст ошибки')
    def test_courier_login_invalid_credentials(self, create_courier):
        login, _, _ = create_courier
        payload = {"login": login, "password": generate_random_string(10)}

        response = CourierAPI.login_courier(payload)

        assert response.status_code == 404
        assert response.json().get('message') == ERROR_MESSAGES['COURIER_LOGIN_INVALID']

    @allure.title('Авторизация несуществующего пользователя возвращает статус 404 и текст ошибки')
    def test_courier_login_nonexistent(self):
        payload = {"login": generate_random_string(10), "password": generate_random_string(10)}

        response = CourierAPI.login_courier(payload)

        assert response.status_code == 404
        assert response.json().get('message') == ERROR_MESSAGES['COURIER_LOGIN_INVALID']

    @allure.title('Пропущенное поле {missing_field} при авторизации возвращает статус 400 и ошибку валидации')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_courier_login_missing_field(self, missing_field):
        payload = {"login": generate_random_string(10), "password": generate_random_string(10)}
        payload.pop(missing_field)

        response = CourierAPI.login_courier(payload)

        assert response.status_code == 400
        assert response.json().get('message') == ERROR_MESSAGES['COURIER_LOGIN_MISSING_FIELD']
