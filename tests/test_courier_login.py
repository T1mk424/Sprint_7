import pytest
import allure
from helpers import generate_random_string
from api.courier_api import CourierAPI
from data import ERROR_MESSAGES



@pytest.fixture(scope='function')
def login_success_response(create_courier):
    login, password, _ = create_courier
    payload = {
        "login": login,
        "password": password
    }
    return CourierAPI.login_courier(payload)


@pytest.fixture(scope='function')
def login_invalid_credentials_response(create_courier):
    login, _, _ = create_courier
    payload = {
        "login": login,
        "password": generate_random_string(10)
    }
    return CourierAPI.login_courier(payload)


@pytest.fixture(scope='function')
def login_nonexistent_response():
    payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10)
    }
    return CourierAPI.login_courier(payload)


@allure.feature('Курьер')
@allure.story('Логин курьера')
class TestCourierLogin:


    @allure.title('Успешная авторизация возвращает статус 200')
    def test_courier_login_success_status_code(self, login_success_response):
        assert login_success_response.status_code == 200

    @allure.title('Успешная авторизация возвращает ID курьера в теле ответа')
    def test_courier_login_success_body_contains_id(self, login_success_response):
        assert 'id' in login_success_response.json()



    @allure.title('Авторизация с неверным паролем возвращает статус 404')
    def test_courier_login_invalid_credentials_status_code(self, login_invalid_credentials_response):
        assert login_invalid_credentials_response.status_code == 404

    @allure.title('Авторизация с неверным паролем возвращает текст ошибки')
    def test_courier_login_invalid_credentials_error_message(self, login_invalid_credentials_response):
        assert login_invalid_credentials_response.json().get('message') == ERROR_MESSAGES['COURIER_LOGIN_INVALID']


    @allure.title('Авторизация несуществующего пользователя возвращает статус 404')
    def test_courier_login_nonexistent_status_code(self, login_nonexistent_response):
        assert login_nonexistent_response.status_code == 404

    @allure.title('Авторизация несуществующего пользователя возвращает текст ошибки')
    def test_courier_login_nonexistent_error_message(self, login_nonexistent_response):
        assert login_nonexistent_response.json().get('message') == ERROR_MESSAGES['COURIER_LOGIN_INVALID']


    @allure.title('Пропущенное поле {missing_field} при авторизации возвращает статус 400')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_courier_login_missing_field_status_code(self, missing_field):
        payload = {"login": generate_random_string(10), "password": generate_random_string(10)}
        payload.pop(missing_field)
        
        response = CourierAPI.login_courier(payload)
        assert response.status_code == 400

    @allure.title('Пропущенное поле {missing_field} при авторизации возвращает ошибку валидации')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_courier_login_missing_field_error_message(self, missing_field):
        payload = {"login": generate_random_string(10), "password": generate_random_string(10)}
        payload.pop(missing_field)
        
        response = CourierAPI.login_courier(payload)
        assert response.json().get('message') == ERROR_MESSAGES['COURIER_LOGIN_MISSING_FIELD']
