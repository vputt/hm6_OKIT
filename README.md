# Домашнее задание №6. Статический анализ и CI

В проекте проверяется Python-клиент для работы со счетами, проверки описаны в [workflow](.github/workflows/static-analysis.yml) и запускаются при отправке изменений в репозиторий

## Где смотреть отчёты

[Общий отчёт](reports/analysis.md) объясняет найденные ошибки и сделанные исправления, исходный вывод всех проверок собран в [baseline.md](reports/baseline.md).

Результаты каждого этапа записаны отдельно:

| Проверка | Отчёт |
| --- | --- |
| Black | [black-stage.md](reports/black-stage.md) |
| Flake8 | [flake8-stage.md](reports/flake8-stage.md) |
| Cognitive Complexity | [cognitive-complexity-stage.md](reports/cognitive-complexity-stage.md) |
| Pyrefly | [pyrefly-stage.md](reports/pyrefly-stage.md) |
| Vulture | [vulture-stage.md](reports/vulture-stage.md) |
| Bandit | [bandit-stage.md](reports/bandit-stage.md) |
| pytest | [pytest-stage.md](reports/pytest-stage.md) |

Вывод проверки открывается в [списке запусков GitHub Actions](https://github.com/vputt/hm6_OKIT/actions). В сводке запуска также можно скачать файл `static-analysis-report` из раздела Artifacts
