import pytest
from bank import (
    Account,
    AccountNotFoundError,
    Bank,
    BankError,
    CurrentAccount,
    InsufficientFundsError,
    InvalidAmountError,
    SavingsAccount,
)


@pytest.fixture
def account():
    return Account("Asha", 1000)


@pytest.fixture
def bank():
    b = Bank("Test Bank")
    b.savings = b.open_account("savings", "Asha", 10000)
    b.current = b.open_account("current", "Ravi", 2000)
    return b


def test_opening_balance(account):
    assert account.balance == 1000


def test_deposit_increases_balance(account):
    account.deposit(500)
    assert account.balance == 1500


def test_withdraw_decreases_balance(account):
    account.withdraw(400)
    assert account.balance == 600


def test_cannot_overdraw_basic_account(account):
    with pytest.raises(InsufficientFundsError):
        account.withdraw(1001)
    assert account.balance == 1000


@pytest.mark.parametrize("bad", [0, -5])
def test_invalid_amounts_rejected(account, bad):
    with pytest.raises(InvalidAmountError):
        account.deposit(bad)
    with pytest.raises(InvalidAmountError):
        account.withdraw(bad)


def test_negative_opening_balance_rejected():
    with pytest.raises(InvalidAmountError):
        Account("Asha", -1)


def test_balance_is_read_only(account):
    with pytest.raises(AttributeError):
        account.balance = 1_000_000


def test_transactions_recorded(account):
    account.deposit(10)
    assert len(account.transactions) == 2  # opening deposit + this deposit


def test_account_numbers_are_unique():
    assert Account("A").account_number != Account("B").account_number


def test_savings_minimum_balance():
    s = SavingsAccount("Asha", 1000)
    s.withdraw(500)  # leaves 500: allowed
    with pytest.raises(InsufficientFundsError):
        s.withdraw(1)


def test_savings_interest():
    s = SavingsAccount("Asha", 12000, interest_rate=0.12)
    assert s.add_interest() == 120.0
    assert s.balance == 12120.0


def test_current_overdraft_limit():
    c = CurrentAccount("Ravi", 1000, overdraft_limit=2000)
    c.withdraw(3000)  # balance -2000: allowed
    assert c.balance == -2000
    with pytest.raises(InsufficientFundsError):
        c.withdraw(1)


def test_transfer_moves_money(bank):
    bank.transfer(bank.savings.account_number, bank.current.account_number, 4000)
    assert bank.savings.balance == 6000
    assert bank.current.balance == 6000


def test_failed_transfer_leaves_source_unchanged(bank):
    with pytest.raises(InsufficientFundsError):
        bank.transfer(bank.savings.account_number, bank.current.account_number, 99999)
    assert bank.savings.balance == 10000


def test_unknown_account_and_type(bank):
    with pytest.raises(AccountNotFoundError):
        bank.get_account(99999)
    with pytest.raises(BankError):
        bank.open_account("gold", "X")


def test_bank_accounts_count(bank):
    assert len(bank._accounts) == 2
    assert sum(a.balance for a in bank._accounts.values()) == 12000