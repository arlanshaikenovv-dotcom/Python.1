print("Hello World")
def count():
    budget = int(input("Enter budget: "))
    spendings = int(input("Enter spendings: "))
    result = budget - spendings
    print(f"Ваш баланс: {result}")
    return budget, spendings, result
def taxes(budget, spendings, result):
    if budget >= 1_000_000:
        budget_after = budget - budget * 0.2



count()