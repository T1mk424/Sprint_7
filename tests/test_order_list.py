import pytest
import allure
from api.order_api import OrderAPI


@pytest.fixture(scope='function')
def order_list_response():
    return OrderAPI.get_orders()


@allure.feature('Заказ')
@allure.story('Список заказов')
class TestOrderList:
    
    @allure.title('Запрос списка заказов возвращает статус-код 200')
    def test_order_list_status_code(self, order_list_response):
        assert order_list_response.status_code == 200

    @allure.title('Ответ на запрос списка заказов является словарем (JSON-объектом)')
    def test_order_list_response_is_dict(self, order_list_response):
        assert isinstance(order_list_response.json(), dict)

    @allure.title('В теле ответа присутствует ключ "orders"')
    def test_order_list_has_orders_key(self, order_list_response):
        assert 'orders' in order_list_response.json()

    @allure.title('Поле "orders" в ответе является списком')
    def test_order_list_orders_field_is_list(self, order_list_response):
        assert isinstance(order_list_response.json().get('orders'), list)
