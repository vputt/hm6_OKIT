# Этап 2. Flake8

После Black я запустила Flake8 на сохраненной версии исходников до правок этого этапа. Команда ниже использует `--isolated`, чтобы не читать `.flake8`, которую добавили для согласования Flake8 с Black. Пути в выводе сокращены до `src` для удобства чтения. Линтер нашел неиспользуемые импорты, неопределенные имена, длинные строки и пробелы в срезах.

Команда: `python -m flake8 --isolated --extend-ignore=CCR001 src`

Код возврата: **1**

```text
src\ru\hse\Account.py:1:1: F401 'string' imported but unused
src\ru\hse\Account.py:15:13: F821 undefined name 'random'
src\ru\hse\Account.py:31:80: E501 line too long (81 > 79 characters)
src\ru\hse\Account.py:40:80: E501 line too long (83 > 79 characters)
src\ru\hse\Account.py:45:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:47:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:55:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:65:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:67:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:86:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:88:80: E501 line too long (80 > 79 characters)
src\ru\hse\IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src\ru\hse\IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src\ru\hse\OperationResponse.py:5:1: F401 'javaobj' imported but unused
src\ru\hse\OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src\ru\hse\OperationResponse.py:61:40: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:65:66: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:68:71: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:71:80: E501 line too long (86 > 79 characters)
src\ru\hse\OperationResponse.py:71:82: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:89:80: E501 line too long (81 > 79 characters)
src\ru\hse\OperationResponse.py:148:80: E501 line too long (87 > 79 characters)
src\ru\hse\client\AccountManager.py:1:1: F401 'atexit' imported but unused
src\ru\hse\client\AccountManager.py:2:1: F401 'threading' imported but unused
src\ru\hse\client\AccountManager.py:4:1: F401 'collections' imported but unused
src\ru\hse\client\AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src\ru\hse\client\AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src\ru\hse\client\AccountManager.py:20:80: E501 line too long (82 > 79 characters)
src\ru\hse\client\AccountManager.py:34:80: E501 line too long (87 > 79 characters)
src\ru\hse\client\AccountManager.py:60:80: E501 line too long (83 > 79 characters)
src\ru\hse\client\AccountManager.py:139:80: E501 line too long (82 > 79 characters)
src\ru\hse\client\AccountManager.py:143:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:154:80: E501 line too long (80 > 79 characters)
src\ru\hse\client\AccountManager.py:169:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:181:80: E501 line too long (80 > 79 characters)
src\ru\hse\client\AccountManager.py:219:80: E501 line too long (88 > 79 characters)
src\ru\hse\client\AccountManager.py:239:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\AccountManager.py:250:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src\ru\hse\client\ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src\ru\hse\client\ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:27:16: F821 undefined name 'timeout'
src\ru\hse\client\ApiClient.py:33:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:50:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:66:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:80:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:103:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:112:80: E501 line too long (88 > 79 characters)
src\ru\hse\client\ApiClient.py:118:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\Client.py:11:80: E501 line too long (83 > 79 characters)

```

## После исправлений

В `.flake8` длина строки установлена в 88 символов, как у Black. E203 добавлен в список игнорируемых правил из-за пробелов в срезах, которые ставит Black; W503 оставлен среди стандартных исключений Flake8, потому что Black переносит длинные условия перед оператором. Проверка командой из задания `python -m flake8 --extend-ignore=CCR001 src` завершилась с кодом **0**. Black также завершился с кодом **0**: `16 files would be left unchanged`.

