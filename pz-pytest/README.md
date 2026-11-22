# ПЗ. Unit-тестування програм (pytest, pytest-cov)

## Завдання

Написати unit-тести для програми з ООП-завдання:

- файл з тестами має назву `test_<назва програми>.py`;
- програма має щонайменше 3 функції/методи;
- кожна функція/метод має щонайменше 2 тести;
- покриття тестами — не менше 85% (`pytest --cov=<назва програми>`);
- сформувати html-звіт про покриття (`--cov-report html`).

## Програма

`bank_account.py` — клас `BankAccount` (банківський рахунок):

| Метод | Що робить |
|-------|-----------|
| `__init__(owner, balance=0)` | створює рахунок, від'ємний баланс — помилка |
| `deposit(amount)` | поповнення, повертає новий баланс |
| `withdraw(amount)` | зняття, перевіряє чи вистачає коштів |
| `transfer(other, amount)` | переказ на інший рахунок |
| `apply_interest(percent)` | нарахування відсотків на залишок |
| `__str__()` | рядок виду `Danylo: 1000.00 грн` |

Тести — у `test_bank_account.py` (18 тестів). Для кожного методу є позитивні тести
та тести на помилки (`pytest.raises`), спільний рахунок створюється фікстурою `account`.

| Метод | Кількість тестів |
|-------|------------------|
| `__init__` | 3 |
| `deposit` | 4 (з них 2 — параметризований тест) |
| `withdraw` | 4 |
| `transfer` | 3 |
| `apply_interest` | 3 |
| `__str__` | 1 |

## Запуск

```
pip install pytest pytest-cov
cd pz-pytest
pytest -v --cov=bank_account
```

Результат:

```
collected 18 items

test_bank_account.py::test_create_account_with_balance PASSED            [  5%]
test_bank_account.py::test_create_account_default_balance PASSED         [ 11%]
test_bank_account.py::test_create_account_negative_balance PASSED        [ 16%]
test_bank_account.py::test_deposit_increases_balance PASSED              [ 22%]
test_bank_account.py::test_deposit_saved_in_history PASSED               [ 27%]
test_bank_account.py::test_deposit_wrong_amount[0] PASSED                [ 33%]
test_bank_account.py::test_deposit_wrong_amount[-50] PASSED              [ 38%]
test_bank_account.py::test_withdraw_decreases_balance PASSED             [ 44%]
test_bank_account.py::test_withdraw_all_money PASSED                     [ 50%]
test_bank_account.py::test_withdraw_more_than_balance PASSED             [ 55%]
test_bank_account.py::test_withdraw_wrong_amount PASSED                  [ 61%]
test_bank_account.py::test_transfer_moves_money PASSED                   [ 66%]
test_bank_account.py::test_transfer_not_enough_money PASSED              [ 72%]
test_bank_account.py::test_transfer_to_same_account PASSED               [ 77%]
test_bank_account.py::test_apply_interest PASSED                         [ 83%]
test_bank_account.py::test_apply_interest_zero_balance PASSED            [ 88%]
test_bank_account.py::test_apply_interest_negative_percent PASSED        [ 94%]
test_bank_account.py::test_str PASSED                                    [100%]

=============================== tests coverage ================================
Name              Stmts   Miss  Cover
-------------------------------------
bank_account.py      35      0   100%
-------------------------------------
TOTAL                35      0   100%
============================= 18 passed in 0.10s ==============================
```

Покриття — **100%** (вимога — не менше 85%).

## HTML-звіт про покриття

```
pytest --cov=bank_account --cov-report html
```

```
Coverage HTML written to dir htmlcov
18 passed in 0.14s
```

Звіт відкривається з `htmlcov/index.html`. Папка `htmlcov/` генерується командою вище,
тому в репозиторій не додається (див. `.gitignore`).
