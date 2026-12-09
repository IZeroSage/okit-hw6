# ДЗ 6. Статический анализ и CI

Клиент учебного банковского сервера и проверки его реализации. Для воспроизведения нужны Python 3.12 и JDK 21 с командой java в PATH. Сервер и библиотеки включены в server/.

## Запуск

Из корня проекта в macOS или Linux:

~~~sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/checks.py
~~~

Скрипт последовательно запускает Black, Flake8, проверку когнитивной сложности, Pyrefly, Vulture, Bandit и pytest. Затем отдельно проверяет каталог tests инструментами Vulture и Bandit. Системные тесты самостоятельно запускают Java-процесс с временной базой и завершают его после прогона.

## Материалы для проверки

- [Аналитический отчёт](reports/analysis.md) — диагностика исходников, исправления, обоснование настроек и разбор предупреждений в тестах.
- [Фактический отчёт](reports/after/checks.md) — команды, результаты и коды возврата локального запуска.
- [Исходные логи](reports/before/original/) — результаты до внесения изменений.
- [GitHub Actions](.github/workflows/static-analysis.yml) — последовательная проверка для push и pull_request. Ссылка на публичный репозиторий указана в GitHubURL.txt.
