#!/usr/bin/python3



class PersonAccount:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.incomes = []
        self.expenses = []

    def add_income(self, amount, description):
        self.incomes.append({'amount' : amount, 'description' : description})

    def add_expenses(self, amount, description):
        self.expenses.amount({'amount' : amount, 'description' : description})

    def total_income(self):
        return sum(item['amount'] for item in self.incomes)

    def total_expenses(self):
        return sum(item['amount'] for item in self.expenses)

    def account_balance(self):
        return self.total_income() - self.total_expense()

    def account_info(self):
    print("Name:", self.firstname, self.lastname)
    print("Total Income:", self.total_income())
    print("Total Expense:", self.total_expense())
    print("Balance:", self.account_balance())

    
person = PersonAccount("Azer", "Mammadov")

person.add_income(1000, "Salary")
person.add_income(200, "Bonus")

person.add_expense(300, "Food")
person.add_expense(150, "Transport")

person.account_info()
