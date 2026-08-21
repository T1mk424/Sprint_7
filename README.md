# Sprint_7

API-автотесты на **Pytest + Requests + Allure** для учебного сервиса объявлений «Яндекс.Самокат»: https://qa-scooter.education-services.ru/

## Структура проекта

```
.
├── api/                             
│   ├── courier_api.py               # Методы API для работы с курьерами (создание, логин, удаление)
│   └── order_api.py                 # Методы API для работы с заказами (создание, списки, принятие)
├── tests/                           
│   ├── test_courier_create.py       # Тесты функционала регистрации курьеров
│   ├── test_courier_delete.py       # Тесты удаления курьеров из системы
│   ├── test_courier_login.py        # Тесты аутентификации курьеров
│   ├── test_order_accept.py         # Тесты назначения курьера на заказ
│   ├── test_order_create.py         # Тесты создания новых заказов
│   └── test_order_list.py           # Тесты получения списков заказов
├── target/                          
│   └── allure-report/               # Сгенерированный статический отчет Allure
├── conftest.py                      # Общие фикстуры Pytest (напр. генерация/удаление данных)
├── data.py                          # Статические тестовые данные, словари, ручки API
├── helpers.py                       # Вспомогательные функции - генератор случайных строк
├── requirements.txt                 # Список внешних зависимостей Python
└── README.md                        # Документация проекта

```

## Запуск тестов
Запуск всех тестов с Allure:

```bash
pytest tests/ --alluredir=allure-results
```

Генерация Allure отчета:

```bash
allure generate allure-results -o allure-report --clean
```

Открытие Allure отчета:

```bash
allure open allure-report
```

Запуск конкретного тестового класса:

```bash
pytest tests/test_order_create.py -v
```