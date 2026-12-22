class BankAccount:
    __total_accounts = 0
    __all_accounts = []
    def __init__(self, holder):
        BankAccount._total_accounts += 1
        self.__holder = holder
        self.__balance = 0.0

        self.__account_code = f'BA-{BankAccount.__total_accounts:03d}'
        BankAccount.__all_accounts.append(self)

    @property
    def holder(self):
        return self.__holder

    @property
    def balance(self):
        return self.__balance

    @property
    def account_code(self):
        return self.__account_code

    def deposit(self, amount):
        if amount < 0:
            raise ValueError('Negative amount')
        else:
            self.__balance += amount

    def withdraw(self, amount):
        if amount < 0:
            raise ValueError('Negative amount')
        if amount > self.__balance:
            raise ValueError('Not enough money')
        else:
            self.__balance -= amount

    @classmethod
    def get_total_accounts(cls):
        return BankAccount._total_accounts

    @classmethod
    def total_balance_of(cls, holder):
        total_balance = 0.0
        for account in cls.__all_accounts:
            if account.holder == holder:
                total_balance += account.balance
        return total_balance
