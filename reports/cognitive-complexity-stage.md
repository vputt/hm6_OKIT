# Этап 3. Cognitive Complexity

Проверка исходной версии нашла четыре метода выше порога 7. После упрощения превышений нет.

## До исправлений

Команда: `python -m flake8 --max-cognitive-complexity=7 --select=CCR001 src`

Код возврата: **1**

```text
src\ru\hse\Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src\ru\hse\Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src\ru\hse\Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src\ru\hse\OperationResponse.py:53:5: CCR001 Cognitive complexity is too high (8 > 7)
```

## После исправлений

Та же команда завершилась с кодом **0**; вывод пустой.

Flake8 с параметром из предыдущего этапа (`--extend-ignore=CCR001`) завершился с кодом **0**. Black также завершился с кодом **0**: `16 files would be left unchanged`.
