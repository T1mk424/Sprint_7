import allure
from data import ORDER_DATA
from api.order_api import OrderAPI


@allure.feature('Заказ')
@allure.story('Создание заказа')
class TestOrderCreate:

    def test_order_create(self, order_color_data):
        color_update, color_name = order_color_data

        allure.dynamic.title(f'Создание заказа ({color_name}) возвращает статус 201 и поле track в ответе')

        order_data = ORDER_DATA.copy()
        order_data.update(color_update)

        response = OrderAPI.create_order(order_data)

        assert response.status_code == 201
        assert 'track' in response.json()
