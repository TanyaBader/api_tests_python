# Автотесты API на Python — Restful Booker (`pytest` + `httpx`)

🌐 [Read in English](README.md)

Набор автоматизированных API-тестов на Python с использованием `pytest` и `httpx` для учебного стенда **Restful Booker**: клиент API, переиспользуемые фикстуры с автоматической очисткой тестовых данных, позитивные и негативные проверки, а также запуск в GitHub Actions.

## Структура репозитория

| Путь | Описание |
| :--- | :--- |
| [`.github/workflows/api-tests.yml`](.github/workflows/api-tests.yml) | Workflow GitHub Actions для запуска `pytest -v` при `push` / `pull_request` в `main` или вручную (`workflow_dispatch`) |
| [`clients/booking_client.py`](clients/booking_client.py) | Клиент `BookingClient` поверх `httpx.Client` для работы с `/auth` и `/booking` |
| [`conftest.py`](conftest.py) | Фикстуры `pytest` (`api_client`, `auth_token`, `booking_payload`, `created_booking` с удалением записи после теста) |
| [`tests/test_bookings.py`](tests/test_bookings.py) | Позитивные CRUD-сценарии и негативные проверки (`404`, невалидный токен) |
| [`requirements.txt`](requirements.txt) | Зависимости проекта (`pytest`, `httpx`) |

## Покрытые сценарии
- **Создание и чтение брони:** создание записи, проверка статуса `200` и полей ответа (`firstname`, `lastname`, `totalprice`, `depositpaid`, `bookingdates`).
- **Частичное обновление (`PATCH`):** изменение `totalprice` и `additionalneeds` с токеном авторизации и проверка статуса `200` и новых значений.
- **Удаление и проверка `404`:** удаление записи (`201 Created`) и проверка, что повторный `GET` возвращает `404 Not Found`.
- **Негативные проверки:** запрос несуществующего ID (`404 Not Found`) и попытка `PATCH` с некорректным токеном (`401` / `403`).

## Как запустить локально

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```