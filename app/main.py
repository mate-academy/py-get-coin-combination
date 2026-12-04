def get_coin_combination(cents: int) -> list[int]:
    quarters, cents = divmod(cents, 25)
    dimes, cents = divmod(cents, 10)
    nickels, pennies = divmod(cents, 5)
    return [pennies, nickels, dimes, quarters]
