# Этап 5. Vulture

## До исправлений

Команда: `..\.venv\Scripts\python.exe -m vulture src`

Код возврата в присланном выводе не был указан.

```text
src\ru\hse\client\ApiClient.py:77: unused method 'ping_server' (60% confidence)
src\ru\hse\client\ApiClient.py:80: unused method 'ping' (60% confidence)
src\ru\hse\client\ApiClient.py:80: unused variable 'retry_count' (100% confidence)
src\ru\hse\client\Client.py:7: unused class 'Client' (60% confidence)
src\ru\hse\client\Client.py:16: unused method 'get_account_manager' (60% confidence)
src\ru\hse\IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src\ru\hse\IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src\ru\hse\OperationResponse.py:25: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:26: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:27: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:30: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:31: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:32: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:33: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:34: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src\ru\hse\OperationResponse.py:111: unused method 'helper_function' (60% confidence)
src\ru\hse\OperationResponse.py:115: unreachable code after 'return' (100% confidence)
src\ru\hse\OperationResponse.py:129: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:132: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:135: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:144: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:145: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:148: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:151: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:154: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

Исходный запуск Vulture до исправления отступа сохранён в [baseline.md](baseline.md).

## Что изменено

Я удалила `ping_server`, `ping` и параметр `retry_count`, потому что вызовов этих методов в `src` и `tests` нет. Удалила также неиспользуемый метод `get_account_manager`, `helper_function` с недостижимым `print` и заранее созданные ответы, на которые проект не ссылался.

После этих правок Vulture сообщил только о классе `Client`. Он используется в тестах, но команда `vulture src` проверяет только каталог `src`, поэтому анализатор не видит его использование. Я добавила `vulture_whitelist.py`, чтобы явно указать Vulture на это обращение.

## Повторный запуск до whitelist

Команда: `..\.venv\Scripts\python.exe -m vulture src`

Код возврата: **3**

```text
src\ru\hse\client\Client.py:7: unused class 'Client' (60% confidence)
```

Для итоговой проверки в CI нужно запустить Vulture вместе с `vulture_whitelist.py`. Этот файл учитывает использование `Client` в тестах, которых нет в сканируемом каталоге `src`.

## Итоговая проверка с whitelist

Команда: `..\.venv\Scripts\python.exe -m vulture src vulture_whitelist.py`

Код возврата: **0**

Вывода нет. Vulture не нашёл неучтённых замечаний в `src`.

## Дополнительный анализ tests

Первый запуск `vulture tests` дал 117 сообщений. Полный вывод сохранен в [baseline.md](baseline.md). Из них 32 касались переменных, которые не использовались после присваивания, и одно касалось ошибочного имени атрибута `activeSession`. Эти строки исправлены в тестах.

После правок команда `..\.venv\Scripts\python.exe -m vulture tests` завершилась с кодом **3** и показала 84 сообщения. Из них 78 относятся к `return_value` и пять к `side_effect` у объектов `unittest.mock`. Эти атрибуты задают поведение моков во время тестов. Еще одно сообщение относится к `server_for_tests`, который pytest вызывает как fixture. Все оставшиеся сообщения связаны с таким использованием тестовых библиотек.
