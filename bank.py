"""bank.py - Mini bank-account system demonstrating OOP."""
from datetime import datetime

# ---------- Custom exceptions ----------
class BankError(Exception):
    """Base class for all bank errors."""

class InvalidAmountError(BankError):
    pass

class InsufficientFundsError(BankError):
    pass

class AccountNotFoundError(BankError):
    pass
# ---------- Base class ----------
class Account:
    _next_number = 1001                  # class attribute: shared counter

    def __init__(self, owner, opening_balance=0):
        if opening_balance < 0:
            raise InvalidAmountError("Opening balance cannot be negative.")
        self.account_number = Account._next_number
        Account._next_number += 1
        self.owner = owner
        self._balance = 0                # encapsulated: change only via methods
        self.transactions = []
        if opening_balance:
            self.deposit(opening_balance, note="Opening balance")

    @property
    def balance(self):
        return self._balance             # read-only from outside

    def _validate(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero.")

    def _log(self, kind, amount, note=""):
        self.transactions.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": kind,
            "amount": amount,
            "balance_after": self._balance,
            "note": note,
        })

    def deposit(self, amount, note="Deposit"):
        self._validate(amount)
        self._balance += amount
        self._log("DEPOSIT", amount, note)

    def available_to_withdraw(self):
        """Child classes override this to change withdrawal rules."""
        return self._balance

    def withdraw(self, amount, note="Withdrawal"):
        self._validate(amount)
        if amount > self.available_to_withdraw():
            raise InsufficientFundsError(
                f"Cannot withdraw {amount:,.2f}. "
                f"Available: {self.available_to_withdraw():,.2f}"
            )
        self._balance -= amount
        self._log("WITHDRAW", amount, note)

    def statement(self):
        print(f"\nStatement for {self}")
        print(f"{'Time':<21}{'Type':<10}{'Amount':>12}{'Balance':>14}  Note")
        for t in self.transactions:
            print(f"{t['time']:<21}{t['type']:<10}{t['amount']:>12,.2f}"
                  f"{t['balance_after']:>14,.2f}  {t['note']}")

    def __str__(self):
        kind = type(self).__name__
        return f"{kind} #{self.account_number} | {self.owner} | Balance: {self._balance:,.2f}"
# ---------- Child classes (inheritance + polymorphism) ----------
class SavingsAccount(Account):
    MIN_BALANCE = 500

    def __init__(self, owner, opening_balance=0, interest_rate=0.04):
        super().__init__(owner, opening_balance)
        self.interest_rate = interest_rate

    def available_to_withdraw(self):
        return max(0, self._balance - self.MIN_BALANCE)   # must keep a minimum

    def add_interest(self):
        interest = round(self._balance * self.interest_rate / 12, 2)
        if interest > 0:
            self.deposit(interest, note="Monthly interest")
        return interest


class CurrentAccount(Account):
    def __init__(self, owner, opening_balance=0, overdraft_limit=5000):
        super().__init__(owner, opening_balance)
        self.overdraft_limit = overdraft_limit

    def available_to_withdraw(self):
        return self._balance + self.overdraft_limit        # may go negative
# ---------- Bank: holds many accounts ----------
class Bank:
    def __init__(self, name):
        self.name = name
        self._accounts = {}

    def open_account(self, kind, owner, opening_balance=0):
        types = {"savings": SavingsAccount, "current": CurrentAccount}
        if kind not in types:
            raise BankError("Account type must be 'savings' or 'current'.")
        account = types[kind](owner, opening_balance)
        self._accounts[account.account_number] = account
        return account

    def get_account(self, number):
        try:
            return self._accounts[number]
        except KeyError:
            raise AccountNotFoundError(f"No account with number {number}.") from None

    def transfer(self, from_no, to_no, amount):
        source, target = self.get_account(from_no), self.get_account(to_no)
        source.withdraw(amount, note=f"Transfer to {to_no}")
        target.deposit(amount, note=f"Transfer from {from_no}")

    def list_accounts(self):
        for account in self._accounts.values():
            print(account)
# ---------- Interactive menu ----------
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Enter a whole number.")

def read_money(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Enter a valid amount.")

def main():
    bank = Bank("PyBank")
    menu = ("\n1 Open account  2 Deposit  3 Withdraw  4 Transfer\n"
            "5 Statement     6 List accounts  7 Add interest  0 Exit")
    while True:
        print(menu)
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                kind = input("Type (savings/current): ").strip().lower()
                owner = input("Owner name: ").strip().title()
                opening = read_money("Opening balance: ")
                acc = bank.open_account(kind, owner, opening)
                print(f"  Created: {acc}")
            elif choice == "2":
                acc = bank.get_account(read_int("Account no: "))
                acc.deposit(read_money("Amount: "))
                print(f"  {acc}")
            elif choice == "3":
                acc = bank.get_account(read_int("Account no: "))
                acc.withdraw(read_money("Amount: "))
                print(f"  {acc}")
            elif choice == "4":
                bank.transfer(read_int("From account: "), read_int("To account: "),
                              read_money("Amount: "))
                print("  Transfer complete.")
            elif choice == "5":
                bank.get_account(read_int("Account no: ")).statement()
            elif choice == "6":
                bank.list_accounts()
            elif choice == "7":
                acc = bank.get_account(read_int("Savings account no: "))
                if isinstance(acc, SavingsAccount):
                    print(f"  Interest added: {acc.add_interest():,.2f}")
                else:
                    print("  Only savings accounts earn interest.")
            elif choice == "0":
                break
            else:
                print("  Invalid choice.")
        except BankError as err:        # one place handles all bank errors
            print(f"  Error: {err}")

if __name__ == "__main__":
    main()