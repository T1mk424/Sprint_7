import pytest
import allure
from data import ORDER_DATA
from api.order_api import OrderAPI

@allure.feature('Заказ')
@allure.story('Создание заказа')
class TestOrderCreate:

    def test_order_create_status_code(self, order_color_data):
        color_update, color_name = order_color_data
        
        allure.dynamic.title(f'Проверка статус-кода 201 при создании заказа: {color_name}')
        
        order_data = ORDER_DATA.copy()
        order_data.update(color_update)
        
        response = OrderAPI.create_order(order_data)
        assert response.status_code == 201

    def test_order_create_status_code(self, order_color_data):
        color_update, color_name = order_color_data
        
        allure.dynamic.title(f'Проверка наличия поля track в ответе при создании заказа: {color_name}')
        
        order_data = ORDER_DATA.copy()
        order_data.update(color_update)
        
        response = OrderAPI.create_order(order_data)

        assert 'track' in response.json()
