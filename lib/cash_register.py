
#!/usr/bin/env python3

class CashRegister:
    def __init__(self):
        self.discount = 0
        self.total = 0
        self.items = []
        self.previous_transactions = []

    def add_item(self, item, price, quantity=1):
        self.items.append(item)
        self.total += price * quantity

        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }

        self.previous_transactions.append(transaction)

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if type(value) is int and 0 <= value <= 100:
            self._discount = value
        else:
            raise ValueError(
                "Discount must be an integer between 0 and 100"
            )

    def apply_discount(self):
        discount_amount = self.total * (self.discount / 100)
        self.total -= discount_amount

        
    def void_last_transaction(self):
        if self.previous_transactions:
            transaction = self.previous_transactions.pop()

            self.total -= transaction["price"] * transaction["quantity"]

            self.items.remove(transaction["item"])
