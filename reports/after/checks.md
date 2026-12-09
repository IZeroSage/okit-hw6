# Результаты проверок

Локальный запуск. Python 3.12.12, Darwin.

black 26.12.0, flake8 7.5.0, flake8-cognitive-complexity 0.1.0, pyrefly 1.5.3, vulture 2.16, bandit 1.9.4, pytest 8.1.1.

## 1. Форматирование

`black --check --diff .`

Код возврата **0**.


~~~~text
All done! ✨ 🍰 ✨
20 files would be left unchanged.
~~~~

## 2. Стиль и ошибки

`flake8 --extend-ignore=CCR001 src`

Код возврата **0**.

Команда завершилась без сообщений.

## 3. Когнитивная сложность

`flake8 --select=CCR001 --max-cognitive-complexity=7 src`

Код возврата **0**.

Команда завершилась без сообщений.

## 4. Типизация

`pyrefly check --config pyrefly.toml`

Код возврата **0**.


~~~~text
 INFO Checking project configured at `pyrefly.toml`
 INFO 0 errors
~~~~

## 5. Мёртвый код

`vulture src vulture_whitelist.py`

Код возврата **0**.

Команда завершилась без сообщений.

## 6. Безопасность

`bandit -r src`

Код возврата **0**.


~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.12
Run started:2026-12-09 22:59:00.579982+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 534
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
~~~~

## 7. Тесты Python и интеграция с Java

`pytest -q -rA`

Код возврата **0**.


~~~~text
........................................................................ [ 93%]
.....                                                                    [100%]
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/ru/hse/client/TestOperationResponse.py::TestOperationResponse::test_java_numeric_wire_format
PASSED tests/ru/hse/client/TestOperationResponse.py::TestOperationResponse::test_malformed_data
PASSED tests/ru/hse/client/TestOperationResponse.py::TestOperationResponse::test_nested_text_with_separator
PASSED tests/ru/hse/client/TestOperationResponse.py::TestApiTransport::test_timeout_and_http_error_remain_distinct
PASSED tests/ru/hse/client/TestOperationResponse.py::TestApiTransport::test_withdraw_returns_server_response
PASSED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
PASSED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
PASSED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_balance_after_deposit_and_withdraw
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_success
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_invalid_credentials
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_remote
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_local
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_success
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_remote
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_local
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_first
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_second
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_both
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_null_argument_first
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_null_argument_second
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_null_account
PASSED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_incorrect_session
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_no_source
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_success
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[2]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[11]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[5]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_source
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_money
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_success
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[2]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[11]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[5]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_no_source
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_success
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[2]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[11]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[5]
PASSED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_account_get_login
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_correct_success
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[11]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[3]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[1]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_login_correct_success
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_login_already_logged
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_remote
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_local
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_logged_success
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[11]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[5]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_double_logout_logged_success
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_correct_success
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_local_not_logged_exceptions
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[2]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[11]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[5]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_success
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_get_balance_test_success
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_local_not_logged_exception
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_not_logged_exception_get_balance
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[2]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[11]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[5]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[2]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[11]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[5]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_no_money
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_successful
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_correct_balance_success
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_exception
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_get_balance
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[2]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[11]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[5]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[2]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11]
PASSED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5]
77 passed in 6.27s
~~~~

## 8. Дополнительный поиск мёртвого кода в тестах

`vulture tests tests_whitelist.py`

Код возврата **0**.

Команда завершилась без сообщений.

## 9. Дополнительная проверка безопасности тестов

`bandit -r tests -b reports/bandit-tests-reviewed.json`

Код возврата **0**.


~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.12
Run started:2026-12-09 22:59:07.584888+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 1344
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 183
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 32
		High: 151
Files skipped (0):
~~~~

Успешно завершены все 9 проверок.
