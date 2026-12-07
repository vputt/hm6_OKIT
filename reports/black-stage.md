# Этап 1. Black

Исходный вывод сохранён в [baseline.md](baseline.md). Перед форматированием восстановлены четыре пробела перед `def call_register` в `src/ru/hse/client/AccountManager.py:97`. Без этого файл не разбирался Python и Black. Тело метода и остальные операции вручную не менялись.

## `python -m black --workers 1 src tests`

Код возврата: **0**

```text
reformatted D:\study\hm6_OKIT\Task 6\src\ru\hse\Account.py
reformatted D:\study\hm6_OKIT\Task 6\src\ru\hse\client\AccountManager.py
reformatted D:\study\hm6_OKIT\Task 6\src\ru\hse\client\ApiClient.py
reformatted D:\study\hm6_OKIT\Task 6\src\ru\hse\client\Client.py
reformatted D:\study\hm6_OKIT\Task 6\src\ru\hse\IAccountDataSource.py
reformatted D:\study\hm6_OKIT\Task 6\src\ru\hse\IAuthorizationSource.py
reformatted D:\study\hm6_OKIT\Task 6\src\ru\hse\OperationException.py
reformatted D:\study\hm6_OKIT\Task 6\src\ru\hse\OperationResponse.py
reformatted D:\study\hm6_OKIT\Task 6\tests\ru\hse\client\TestServerClientSystem.py
reformatted D:\study\hm6_OKIT\Task 6\tests\ru\hse\client\TestServerlessAccountManagerAuth.py
reformatted D:\study\hm6_OKIT\Task 6\tests\ru\hse\client\TestServerlessAccountModuleData.py
reformatted D:\study\hm6_OKIT\Task 6\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py
reformatted D:\study\hm6_OKIT\Task 6\tests\ru\hse\client\TestServerlessClientIntegrationData.py

All done! ✨ 🍰 ✨
13 files reformatted, 4 files left unchanged.

```

## `python -m black --check --diff --workers 1 src tests`

Код возврата: **0**

```text
All done! ✨ 🍰 ✨
17 files would be left unchanged.

```

## Проверка сохранения логики

AST всех 17 Python-файлов до и после Black совпадает (сравнение выполнено после отдельного исправления отступа). Проверки и ожидаемые результаты тестов сохранены. Pytest после форматирования не запускался: ошибки следующих этапов пока не исправлены.

## Изменённые файлы

- `src/ru/hse/Account.py`
- `src/ru/hse/client/AccountManager.py`
- `src/ru/hse/client/ApiClient.py`
- `src/ru/hse/client/Client.py`
- `src/ru/hse/IAccountDataSource.py`
- `src/ru/hse/IAuthorizationSource.py`
- `src/ru/hse/OperationException.py`
- `src/ru/hse/OperationResponse.py`
- `tests/ru/hse/client/TestServerClientSystem.py`
- `tests/ru/hse/client/TestServerlessAccountManagerAuth.py`
- `tests/ru/hse/client/TestServerlessAccountModuleData.py`
- `tests/ru/hse/client/TestServerlessClientIntegrationAuth.py`
- `tests/ru/hse/client/TestServerlessClientIntegrationData.py`
