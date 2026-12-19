# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 3 - Object-Oriented Programming in Python
# Question    : 3.1 - Multi-Account Banking Application

"""BankAccount class with private balance, protected account number, class
variables, classmethod, staticmethod and an interactive CLI menu."""

from datetime import datetime


class BankAccount:
    total_accounts = 0            # class variable
    interest_rate = 4.0           # class variable (percent per annum)
    MIN_BALANCE = 500.0           # overdraft protection: balance may not fall below this

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number     # protected
        self.holder = holder
        self.__balance = float(opening_balance)   # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- read-only access to protected / private data ----
    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    def _log(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.history.append((stamp, kind, amount, round(self.__balance, 2), note))

    # ---- operations ----
    def deposit(self, amount):
        if amount <= 0:
            return False, "Deposit amount must be positive."
        self.__balance += amount
        self._log("DEPOSIT", amount)
        return True, f"Deposited Rs.{amount:.2f}. New balance: Rs.{self.__balance:.2f}"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Withdrawal amount must be positive."
        if self.__balance - amount < BankAccount.MIN_BALANCE:      # overdraft protection
            return False, (f"Denied: balance cannot fall below minimum Rs.{BankAccount.MIN_BALANCE:.2f}. "
                           f"Available to withdraw: Rs.{max(self.__balance - BankAccount.MIN_BALANCE, 0):.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)
        return True, f"Withdrew Rs.{amount:.2f}. New balance: Rs.{self.__balance:.2f}"

    def transfer(self, other, amount):
        if other is self:
            return False, "Cannot transfer to the same account."
        ok, msg = self.withdraw(amount)
        if not ok:
            return False, "Transfer failed. " + msg
        other.deposit(amount)
        self.history[-1] = self.history[-1][:1] + ("TRANSFER-OUT", amount, self.history[-1][3], f"to {other.account_number}")
        other.history[-1] = other.history[-1][:1] + ("TRANSFER-IN", amount, other.history[-1][3], f"from {self.account_number}")
        return True, f"Transferred Rs.{amount:.2f} to {other.account_number}."

    def apply_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12   # one month of interest
        self.__balance += interest
        self._log("INTEREST", interest)
        return interest

    def show_history(self):
        print(f"\nStatement for {self.holder} ({self.account_number})")
        print(f"{'Date/Time':<21}{'Type':<14}{'Amount':>11}{'Balance':>12}  Note")
        print("-" * 68)
        for stamp, kind, amount, bal, note in self.history:
            print(f"{stamp:<21}{kind:<14}{amount:>11.2f}{bal:>12.2f}  {note}")

    def __str__(self):
        return f"{self.account_number} | {self.holder:<15} | Rs.{self.__balance:>10.2f}"

    # ---- class & static methods ----
    @classmethod
    def set_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    @staticmethod
    def is_valid_account_number(number):
        """Valid format: exactly 10 digits not starting with 0."""
        return number.isdigit() and len(number) == 10 and number[0] != "0"


# ---------------- CLI ----------------
def read_float(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("  Invalid amount.")
        return None


def pick_account(accounts, prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        print("  Account not found.")
        return None
    return accounts[number]


def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1. Create account      2. Deposit        3. Withdraw")
        print("4. Transfer            5. Check balance  6. Transaction history")
        print("7. Change interest rate 8. Apply monthly interest")
        print("9. List all accounts   0. Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            number = input("New 10-digit account number: ").strip()
            if not BankAccount.is_valid_account_number(number):
                print("  Invalid account number (must be 10 digits, not starting with 0).")
            elif number in accounts:
                print("  Account number already exists.")
            else:
                holder = input("Account holder name: ").strip() or "Unknown"
                amt = read_float(f"Opening deposit (min Rs.{BankAccount.MIN_BALANCE:.0f}): ")
                if amt is not None and amt >= BankAccount.MIN_BALANCE:
                    accounts[number] = BankAccount(number, holder, amt)
                    print(f"  Account created. Total accounts: {BankAccount.total_accounts}")
                elif amt is not None:
                    print("  Opening deposit too low.")
        elif choice in ("2", "3", "5", "6", "8") and not accounts:
            print("  No accounts yet. Create one first.")
        elif choice == "2":
            acc = pick_account(accounts)
            amt = read_float("Amount: ") if acc else None
            if amt is not None:
                print("  " + acc.deposit(amt)[1])
        elif choice == "3":
            acc = pick_account(accounts)
            amt = read_float("Amount: ") if acc else None
            if amt is not None:
                print("  " + acc.withdraw(amt)[1])
        elif choice == "4":
            if len(accounts) < 2:
                print("  Need at least two accounts to transfer.")
                continue
            src = pick_account(accounts, "From account: ")
            dst = pick_account(accounts, "To account  : ") if src else None
            amt = read_float("Amount: ") if dst else None
            if amt is not None:
                print("  " + src.transfer(dst, amt)[1])
        elif choice == "5":
            acc = pick_account(accounts)
            if acc:
                print(f"  Balance: Rs.{acc.get_balance():.2f}")
        elif choice == "6":
            acc = pick_account(accounts)
            if acc:
                acc.show_history()
        elif choice == "7":
            rate = read_float(f"New interest rate % (current {BankAccount.interest_rate}): ")
            if rate is not None and rate >= 0:
                BankAccount.set_interest_rate(rate)
                print(f"  Interest rate updated to {BankAccount.interest_rate}%")
        elif choice == "8":
            acc = pick_account(accounts)
            if acc:
                print(f"  Interest credited: Rs.{acc.apply_interest():.2f}")
        elif choice == "9":
            print(f"\nTotal accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            for acc in accounts.values():
                print("  " + str(acc))
        elif choice == "0":
            print("Thank you for banking with us!")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
