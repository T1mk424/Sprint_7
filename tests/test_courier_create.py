import pytest
import allure
from helpers import generate_random_string
from api.courier_api import CourierAPI
from data import ERROR_MESSAGES


@allure.feature('Курьер')
@allure.story('Создание курьера')
class TestCourierCreate:

    @allure.title('Успешное создание курьера возвращает статус 201 и корректное тело ответа')
    def test_create_courier_success(self, courier_cleanup):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }

        response = CourierAPI.create_courier(payload)
        courier_cleanup.append((payload["login"], payload["password"]))

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title('Создание курьера без firstName возвращает статус 201 и корректное тело ответа')
    def test_create_courier_without_firstname(self, courier_cleanup):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10)
        }

        response = CourierAPI.create_courier(payload)
        courier_cleanup.append((payload["login"], payload["password"]))

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title('Создание дубликата курьера возвращает статус 409 и текст ошибки о существовании логина')
    def test_create_duplicate_courier(self, create_courier):
        login, _, _ = create_courier
        payload = {
            "login": login,
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }

        response = CourierAPI.create_courier(payload)

        assert response.status_code == 409
        assert response.json().get('message') == ERROR_MESSAGES['COURIER_CREATE_EXIST']

    @allure.title('Пропущенное поле {missing_field} возвращает статус 400 и ошибку валидации')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_missing_field(self, missing_field):
        payload = {"login": generate_random_string(10), "password": generate_random_string(10)}
        payload.pop(missing_field)

        response = CourierAPI.create_courier(payload)

        assert response.status_code == 400
        assert response.json().get('message') == ERROR_MESSAGES['COURIER_CREATE_MISSING_FIELD']
