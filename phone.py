from item import Item

class Phone(Item):

    def __init__(self, name: str, price: float, quantity: int, broken_phones: int = 0):

        super().__init__(
            name, price, quantity
        )

        assert broken_phones>=0, "Broken phones must be an integer"
        # assigning values to the object
        self.broken_phones = broken_phones