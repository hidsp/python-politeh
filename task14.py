def total(cart, prices):
    return sum(prices[item] * quantity for item, quantity in cart.items())


# Пример
prices = {"хлеб": 20, "сыр": 10}
cart = {"хлеб": 2, "сыр": 1}

print(total(cart, prices))  # 50