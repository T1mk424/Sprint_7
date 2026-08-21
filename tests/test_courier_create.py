import pytest
import allure
from helpers import generate_random_string
from api.courier_api import CourierAPI
from data import ERROR_MESSAGES


@pytest.fixture(scope='function')
def registration_response():

    payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }
    response = CourierAPI.create_courier(payload)
    
    yield response
    
    if response.status_code == 201:
        courier_id = CourierAPI.get_courier_id(payload["login"], payload["password"])
        if courier_id:
            CourierAPI.delete_courier(courier_id)


@pytest.fixture(scope='function')
def no_firstname_registration_response():
    payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10)
    }
    response = CourierAPI.create_courier(payload)
    
    yield response
    
    if response.status_code == 201:
        courier_id = CourierAPI.get_courier_id(payload["login"], payload["password"])
        if courier_id:
            CourierAPI.delete_courier(courier_id)


@pytest.fixture(scope='function')
def duplicate_registration_response(create_courier):
    login, password, _ = create_courier
    payload = {
        "login": login,
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }
    return CourierAPI.create_courier(payload)


@allure.feature('Курьер')
@allure.story('Создание курьера')
class TestCourierCreate:

    @allure.title('Успешное создание курьера возвращает статус 201')
    def test_create_courier_success_status_code(self, registration_response):
        assert registration_response.status_code == 201

    @allure.title('Успешное создание курьера возвращает корректное тело ответа')
    def test_create_courier_success_body(self, registration_response):
        assert registration_response.json() == {"ok": True}


    @allure.title('Создание курьера без firstName возвращает статус 201')
    def test_create_courier_without_firstname_status_code(self, no_firstname_registration_response):
        assert no_firstname_registration_response.status_code == 201

    @allure.title('Создание курьера без firstName возвращает корректное тело ответа')
    def test_create_courier_without_firstname_body(self, no_firstname_registration_response):
        assert no_firstname_registration_response.json() == {"ok": True}

    @allure.title('Создание дубликата курьера возвращает статус 409')
    def test_create_duplicate_courier_status_code(self, duplicate_registration_response):
        assert duplicate_registration_response.status_code == 409

    @allure.title('Создание дубликата курьера возвращает текст ошибки о существовании логина')
    def test_create_duplicate_courier_error_message(self, duplicate_registration_response):
        assert duplicate_registration_response.json().get('message') == ERROR_MESSAGES['COURIER_CREATE_EXIST']


    @allure.title('Пропущенное поле {missing_field} возвращает статус 400')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_missing_field_status_code(self, missing_field):
        payload = {"login": generate_random_string(10), "password": generate_random_string(10)}
        payload.pop(missing_field)
        
        response = CourierAPI.create_courier(payload)
        assert response.status_code == 400

    @allure.title('Пропущенное поле {missing_field} возвращает ошибку валидации')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_missing_field_error_message(self, missing_field):
        payload = {"login": generate_random_string(10), "password": generate_random_string(10)}
        payload.pop(missing_field)
        
        response = CourierAPI.create_courier(payload)
        assert response.json().get('message') == ERROR_MESSAGES['COURIER_CREATE_MISSING_FIELD']
