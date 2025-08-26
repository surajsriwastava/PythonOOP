import csv

class Item:
    pay_rate = 0.8 # 20% discount
    all = []
    def __init__(self, name:str, price:float, quantity:int):
        #Run validation checks before
        assert price >= 0, "Price cannot be negative"
        assert quantity >= 0, "Quantity cannot be negative"

        # assigning values to the object
        self.__name = name
        self.price = price
        self.quantity = quantity

        Item.all.append(self)




    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    def calculate_total_price(self):
        return self.price * self.quantity

    def apply_discount(self):
        self.price = self.price * self.pay_rate

    def __repr__(self):
        return f"{self.__class__.__name__}('{self.name}', {self.price}, {self.quantity})"

    @staticmethod
    def is_integer(num ):
        if isinstance(num, float):
            return num.is_integer()
        elif isinstance(num, int):
            return True
        else:
            return False



    @classmethod
    def import_data_from_csv(cls):
        with open("items.csv", "r") as f:
            reader = csv.DictReader(f)
            items = list(reader)
        for item in items:
            Item(
                name=item.get("name"),
                price=float(item.get("price")),
                quantity=int(item.get("quantity"))
            )

