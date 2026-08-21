BASE_URL = "https://qa-scooter.education-services.ru"

# Эндпоинты
COURIER_ENDPOINT = '/api/v1/courier'
COURIER_LOGIN_ENDPOINT = '/api/v1/courier/login'
COURIER_DELETE_ENDPOINT = '/api/v1/courier/{}'
ORDER_ENDPOINT = '/api/v1/orders'
ORDER_TRACK_ENDPOINT = '/api/v1/orders/track'
ORDER_ACCEPT_ENDPOINT = '/api/v1/orders/accept/{}'

COLORS = {
    'BLACK': 'BLACK',
    'GREY': 'GREY'
}

ORDER_DATA = {
    "firstName": "Test",
    "lastName": "User",
    "address": "Test Address 67",
    "metroStation": 3,
    "phone": "+79876543210",
    "rentTime": 6,
    "deliveryDate": "2026-09-01",
    "comment": "Test comment"
}

ERROR_MESSAGES = {
    'COURIER_CREATE_MISSING_FIELD': 'Недостаточно данных для создания учетной записи',
    'COURIER_CREATE_EXIST': 'Этот логин уже используется. Попробуйте другой.',
    'COURIER_LOGIN_MISSING_FIELD': 'Недостаточно данных для входа',
    'COURIER_LOGIN_INVALID': 'Учетная запись не найдена',
    'COURIER_DELETE_NOT_FOUND': 'Курьера с таким id нет.',
    'ORDER_ACCEPT_INVALID_COURIER': 'Курьера с таким id не существует',
    'ORDER_TRACK_MISSING_NUMBER': 'Недостаточно данных для поиска',
    'ORDER_TRACK_NOT_FOUND': 'Заказ не найден'
}
