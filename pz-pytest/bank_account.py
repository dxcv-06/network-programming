"""Програма для тестування: простий банківський рахунок (ООП)."""


class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Початковий баланс не може бути від'ємним")
        self.owner = owner
        self.balance = balance
        self.history = []  # список операцій: ("deposit", 100), ...

    def deposit(self, amount):
        """Поповнення рахунку. Повертає новий баланс."""
        if amount <= 0:
            raise ValueError("Сума поповнення має бути більшою за нуль")
        self.balance += amount
        self.history.append(("deposit", amount))
        return self.balance

    def withdraw(self, amount):
        """Зняття коштів. Повертає новий баланс."""
        if amount <= 0:
            raise ValueError("Сума зняття має бути більшою за нуль")
        if amount > self.balance:
            raise ValueError("Недостатньо коштів на рахунку")
        self.balance -= amount
        self.history.append(("withdraw", amount))
        return self.balance

    def transfer(self, other, amount):
        """Переказ коштів на інший рахунок."""
        if other is self:
            raise ValueError("Не можна переказати кошти на той самий рахунок")
        self.withdraw(amount)
        other.deposit(amount)

    def apply_interest(self, percent):
        """Нараховує відсотки на залишок. Повертає суму нарахування."""
        if percent < 0:
            raise ValueError("Відсоток не може бути від'ємним")
        interest = round(self.balance * percent / 100, 2)
        if interest > 0:
            self.deposit(interest)
        return interest

    def __str__(self):
        return f"{self.owner}: {self.balance:.2f} грн"
