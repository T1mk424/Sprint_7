import pytest
import allure
import requests
from helpers import generate_random_string
from api.courier_api import CourierAPI
from api.order_api import OrderAPI
from data import BASE_URL, ORDER_ENDPOINT, ORDER_DATA, COLORS

@pytest.fixture(
    params=[
        ({"color": [COLORS['BLACK']]}, "BLACK"),
        ({"color": [COLORS['GREY']]}, "GREY"),
        ({"color": [COLORS['BLACK'], COLORS['GREY']]}, "оба цвета"),
        ({}, "без цвета"),
    ],
    ids=["BLACK", "GREY", "BOTH", "WITHOUT_COLOR"]
)
def order_color_data(request):
    return request.param

@pytest.fixture(scope='function')
def create_courier():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    response = CourierAPI.create_courier(payload)
    
    if response.status_code == 201:
        yield login, password, first_name
    else:
        yield None, None, None
    
    if login and password:
        courier_id = CourierAPI.get_courier_id(login, password)
        if courier_id:
            CourierAPI.delete_courier(courier_id)

@pytest.fixture(scope='function')
def create_order():
    order_data = ORDER_DATA.copy()
    response = OrderAPI.create_order(order_data)
    
    if response.status_code == 201:
        track = response.json().get('track')
        order_response = OrderAPI.get_order_by_track(track)
        order_id = None
        if order_response.status_code == 200:
            order_id = order_response.json().get('order', {}).get('id')
        yield track, order_id
    else:
        yield None, None

@pytest.fixture(scope='function')
def create_courier_and_order(create_courier, create_order):
    login, password, first_name = create_courier
    
    track, order_id = create_order
    
    courier_id = None
    if login and password:
        courier_id = CourierAPI.get_courier_id(login, password)
    
    yield courier_id, order_id, login, password, track


@pytest.fixture(scope='function')
def courier_cleanup():
    created_couriers = []

    yield created_couriers

    for login, password in created_couriers:
        courier_id = CourierAPI.get_courier_id(login, password)
        if courier_id:
            CourierAPI.delete_courier(courier_id)
