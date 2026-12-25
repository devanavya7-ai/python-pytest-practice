# Python Practice & pytest Suite (Project 16)

Automated unit, CLI, and OOP tests with coverage reporting for a command-line calculator (`calculator.py`) and mini bank-account system (`bank.py`).

## What’s Tested
* **Calculator (`tests/test_calculator.py`):** Arithmetic operations (`add`, `subtract`, `multiply`, `divide`, `power`, `modulus`), parameterized division cases, zero-division/modulus exceptions, floating-point precision (`pytest.approx`)
* **Calculator CLI (`tests/test_calculator_cli.py`):** Input retry behavior (`read_number`) and full menu session flow using `monkeypatch` and `capsys`
* **Bank System (`tests/test_bank.py`):** Opening balances, deposits, withdrawals, overdraft/minimum-balance rules, interest calculation, custom exceptions (`InvalidAmountError`, `InsufficientFundsError`, `AccountNotFoundError`, `BankError`), transfers, and account totals using fixtures and `@pytest.mark.parametrize`

## Project Structure
```text
python-practice/
├── bank.py
├── calculator.py
├── requirements.txt
├── .gitignore
└── tests/
    ├── conftest.py
    ├── test_bank.py
    ├── test_calculator.py
    └── test_calculator_cli.py
