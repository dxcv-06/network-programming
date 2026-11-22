"""Unit-тести для bank_account.py (pytest)."""
import pytest

from bank_account import BankAccount


@pytest.fixture
def account():
    """Рахунок з балансом 1000 для кожного тесту."""
    return BankAccount("Danylo", 1000)


# ---------- __init__ ----------

def test_create_account_with_balance():
    acc = BankAccount("Olena", 500)
    assert acc.owner == "Olena"
    assert acc.balance == 500
    assert acc.history == []


def test_create_account_default_balance():
    assert BankAccount("Ivan").balance == 0


def test_create_account_negative_balance():
    with pytest.raises(ValueError):
        BankAccount("Ivan", -10)


# ---------- deposit ----------

def test_deposit_increases_balance(account):
    assert account.deposit(250) == 1250
    assert account.balance == 1250


def test_deposit_saved_in_history(account):
    account.deposit(100)
    assert account.history == [("deposit", 100)]


@pytest.mark.parametrize("amount", [0, -50])
def test_deposit_wrong_amount(account, amount):
    with pytest.raises(ValueError):
        account.deposit(amount)


# ---------- withdraw ----------

def test_withdraw_decreases_balance(account):
    assert account.withdraw(300) == 700


def test_withdraw_all_money(account):
    assert account.withdraw(1000) == 0


def test_withdraw_more_than_balance(account):
    with pytest.raises(ValueError, match="Недостатньо коштів"):
        account.withdraw(5000)
    assert account.balance == 1000  # баланс не змінився


def test_withdraw_wrong_amount(account):
    with pytest.raises(ValueError):
        account.withdraw(-1)


# ---------- transfer ----------

def test_transfer_moves_money(account):
    other = BankAccount("Olena", 100)
    account.transfer(other, 400)
    assert account.balance == 600
    assert other.balance == 500


def test_transfer_not_enough_money(account):
    other = BankAccount("Olena")
    with pytest.raises(ValueError):
        account.transfer(other, 2000)
    assert other.balance == 0


def test_transfer_to_same_account(account):
    with pytest.raises(ValueError):
        account.transfer(account, 10)


# ---------- apply_interest ----------

def test_apply_interest(account):
    assert account.apply_interest(5) == 50
    assert account.balance == 1050


def test_apply_interest_zero_balance():
    acc = BankAccount("Ivan")
    assert acc.apply_interest(10) == 0
    assert acc.history == []


def test_apply_interest_negative_percent(account):
    with pytest.raises(ValueError):
        account.apply_interest(-1)


# ---------- __str__ ----------

def test_str(account):
    assert str(account) == "Danylo: 1000.00 грн"
