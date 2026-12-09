# Этап 7. pytest

## До исправлений

Исходный запуск `python -m pytest -q` завершился с кодом `2`. Из-за ошибки отступа в `AccountManager.py` pytest не смог собрать четыре тестовых файла. Полный вывод сохранён в [baseline.md](baseline.md).

```text
!!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!
4 errors in 2.80s
```

## После исправлений

Команда: `..\.venv\Scripts\python.exe -m pytest -q`

Код возврата: **0**

```text
....................................................................... [100%]
71 passed in 7.49s
```

Все 71 тест завершились успешно.

Тестовый сервер создаёт файлы базы `server/accounts.*`. Они добавлены в `.gitignore`, чтобы локальные данные не попали в репозиторий.

## Запуск в GitHub Actions

Первый запуск с работающим workflow дошёл до pytest и завершился с кодом `1`:

```text
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
2 failed, 69 passed in 7.25s
```

Оба теста получили ответ `404` на запрос `/register`. Java-сервер открывает порт до того, как добавляет маршруты. Тесты проверяли только открытый порт, поэтому запрос мог прийти слишком рано. Ожидание заменено на сообщение сервера о завершении запуска, которое появляется после добавления маршрутов.

Следующий запуск в GitHub Actions завершился с кодом `1`: 70 тестов прошли, а `test_client_register_success` получил успешный ответ сервера `SUCCEED[0]`, но клиент вернул `None`.

```text
INCORRECT RESPONCE[SUCCEED[0]]
1 failed, 70 passed in 8.63s
```

В новой базе первая сессия получает номер `0`. В `AccountManager.call_register` проверка `if answer` считала этот номер отсутствующим. Так же номер `0` отвергался при выходе из сессии, а системные тесты проверяли его как логическое значение. Эти проверки заменены на явную проверку `None` или типа `int`. После правки на отдельной чистой базе локально прошёл весь набор: 71 тест, код `0`.

В [итоговом запуске GitHub Actions](https://github.com/vputt/hm6_OKIT/actions/runs/48290574011) pytest завершился с кодом `0`:

```text
.......................................................................  [100%]
71 passed in 9.01s
```

Полный вывод есть в сводке этого запуска GitHub Actions.
