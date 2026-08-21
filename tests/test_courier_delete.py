import pytest
import allure
from helpers import generate_random_string
from api.courier_api import CourierAPI
from data import ERROR_MESSAGES


@pytest.fixture(scope='function')
def delete_success_response_factory():
    created_ids = []

    def _execute_delete():
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        CourierAPI.create_courier(payload)
        courier_id = CourierAPI.get_courier_id(payload["login"], payload["password"])
        created_ids.append(courier_id)
        
        return CourierAPI.delete_courier(courier_id)

    yield _execute_delete

    for c_id in created_ids:
        try:
            CourierAPI.delete_courier(c_id)
        except Exception:
            pass


@pytest.fixture(scope='function')
def delete_invalid_id_response():
    return CourierAPI.delete_courier(999999)


@allure.feature('Курьер')
@allure.story('Удаление курьера')
class TestCourierDelete:
    

    @allure.title('Успешное удаление курьера возвращает статус-код 200')
    def test_delete_courier_success_status_code(self, delete_success_response_factory):
        response = delete_success_response_factory()
        assert response.status_code == 200

    @allure.title('Успешное удаление курьера возвращает тело {"ok": True}')
    def test_delete_courier_success_body(self, delete_success_response_factory):
        response = delete_success_response_factory()
        assert response.json() == {"ok": True}


    @allure.title('Удаление курьера с несуществующим ID возвращает статус-код 404')
    def test_delete_courier_invalid_id_status_code(self, delete_invalid_id_response):
        assert delete_invalid_id_response.status_code == 404

    @allure.title('Удаление курьера с несуществующим ID возвращает текст ошибки')
    def test_delete_courier_invalid_id_error_message(self, delete_invalid_id_response):
        assert delete_invalid_id_response.json().get('message') == ERROR_MESSAGES['COURIER_DELETE_NOT_FOUND']
