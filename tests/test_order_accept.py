import pytest
import allure
from api.courier_api import CourierAPI
from api.order_api import OrderAPI


@pytest.fixture(scope='function')
def accept_order_success_factory(create_courier_and_order):

    def _execute_accept():
        courier_id, order_id, _, _, _ = create_courier_and_order
        return OrderAPI.accept_order(order_id, courier_id)
        
    return _execute_accept


@pytest.fixture(scope='function')
def accept_order_invalid_courier_response(create_order):
    _, order_id = create_order
    return OrderAPI.accept_order(order_id, 999999)


@pytest.fixture(scope='function')
def accept_order_invalid_order_response(create_courier):
    login, password, _ = create_courier
    courier_id = CourierAPI.get_courier_id(login, password)
    return OrderAPI.accept_order(999999, courier_id)


@allure.feature('Заказ')
@allure.story('Принятие заказа')
class TestOrderAccept:
    

    @allure.title('Успешное принятие заказа возвращает статус-код 200')
    def test_accept_order_success_status_code(self, accept_order_success_factory):
        response = accept_order_success_factory()
        assert response.status_code == 200

    @allure.title('Успешное принятие заказа возвращает тело {"ok": True}')
    def test_accept_order_success_body(self, accept_order_success_factory):
        response = accept_order_success_factory()
        assert response.json() == {"ok": True}
    

    @allure.title('Принятие заказа с неверным ID курьера возвращает статус-код 404')
    def test_accept_order_invalid_courier_status_code(self, accept_order_invalid_courier_response):
        assert accept_order_invalid_courier_response.status_code == 404

    @allure.title('Принятие заказа с неверным ID курьера возвращает ошибку о несуществующем курьере')
    def test_accept_order_invalid_courier_error_message(self, accept_order_invalid_courier_response):
        message = accept_order_invalid_courier_response.json().get('message', '')
        assert 'Курьера с таким id не существует' in message


    @allure.title('Принятие заказа с неверным ID заказа возвращает статус-код 404')
    def test_accept_order_invalid_order_status_code(self, accept_order_invalid_order_response):
        assert accept_order_invalid_order_response.status_code == 404

    @allure.title('Принятие заказа с неверным ID заказа возвращает ошибку о несуществующем заказе')
    def test_accept_order_invalid_order_error_message(self, accept_order_invalid_order_response):
        message = accept_order_invalid_order_response.json().get('message', '')
        assert 'Заказа с таким id не существует' in message
