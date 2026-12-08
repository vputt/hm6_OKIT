# Этап 4. Pyrefly

Исходный запуск нашел 15 ошибок типизации и одно предупреждение о типах для `requests`. Полный вывод до исправлений приведен ниже.

Команда: `python -m pyrefly check`

Код возврата до исправлений: **1**

```text
 INFO Checking project configured at `D:\study\hm6_OKIT\Task 6\pyrefly.toml`
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:17:13
   |
17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:100:20
    |
100 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:111:9
    |
111 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:59:50
   |
59 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:76:71
   |
76 | ...                   OperationResponse.INCORRECT_RESPONSE, response
   |                                                             ^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:104:47
    |
104 |             response = self.call_login(login, hashed)
    |                                               ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
   --> src\ru\hse\client\AccountManager.py:122:71
    |
122 | ...                   OperationResponse.INCORRECT_RESPONSE, response
    |                                                             ^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:185:34
    |
185 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src\ru\hse\client\AccountManager.py:231:43
    |
231 |                           OperationException(
    |  ___________________________________________^
232 | |                             code=OperationResponse.INCORRECT_RESPONSE, body=response
233 | |                         )
    | |_________________________^
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:232:29
    |
232 | ...                   code=OperationResponse.INCORRECT_RESPONSE, body=response
    |                       ^^^^
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:232:72
    |
232 | ...                   code=OperationResponse.INCORRECT_RESPONSE, body=response
    |                                                                  ^^^^
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:23:19
   |
23 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:40:19
   |
40 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:58:19
   |
58 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
 INFO 15 errors (1 warning)
```

## После исправлений

Команда: `..\.venv\Scripts\python.exe -m pyrefly check`

Код возврата: **0**

```text
 INFO Checking project configured at `D:\study\hm6_OKIT\Task 6\pyrefly.toml`
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
 INFO 0 errors (1 warning)
```

Flake8 с `--extend-ignore=CCR001`, Cognitive Complexity и Black после этих изменений также завершились с кодом **0**. Black сообщил: `16 files would be left unchanged`.
